"""API Routes to get and update Comp Rankings."""

from __future__ import annotations

# IMPORT STANDARD LIBRARIES
import typing

# IMPORT THIRD PARTY LIBRARIES
import fastapi

# IMPORT LOCAL LIBRARIES
from lorgs.clients import sqs
from lorgs.models.task_payloads import CompRankingPayload
from lorgs.models.warcraftlogs_comp_ranking import CompRanking, CompRankingFight, FilterExpression
from lorrgs_api.dependencies import GameVersionDep


router = fastapi.APIRouter(tags=["comp_ranking"])


@router.get("/comp_ranking/{boss_slug}", response_model_exclude_unset=True)
async def get_comp_ranking(  # ruff: ignore[complex-structure]
    game_version: GameVersionDep,
    response: fastapi.Response,
    boss_slug: str,
    # Query Params
    limit: int = 20,
    roles: typing.Annotated[list[str], fastapi.Query(alias="role")] = [],  # ruff: ignore[mutable-parameter-default]
    specs: typing.Annotated[list[str], fastapi.Query(alias="spec")] = [],  # ruff: ignore[mutable-parameter-default]
    killtime_min: int = 0,
    killtime_max: int = 0,
) -> CompRanking:
    """Fetch comp rankings for a given boss encounter.

    Args:
        game_version (GameVersionDep): The Game Version.
        response (fastapi.Response): to set the Cache-Control header
        boss_slug (str): name of the boss (full_name_slug)
        limit (int): max number of reports
        roles (list[str]): role filter expressions (query `role`)
        specs (list[str]): spec filter expressions (query `spec`)
        killtime_min (int): min fight duration in seconds
        killtime_max (int): max fight duration in seconds

    """
    # shorter cache timeout for the start of the tier (where frequent changes happen)
    response.headers["Cache-Control"] = "max-age=300"

    # fetch the data
    comp_ranking = CompRanking.get(game_version=game_version.name, boss_slug=boss_slug)
    if not comp_ranking:
        raise fastapi.HTTPException(status_code=404, detail="Not Found.")

    def fight_filter(fight: CompRankingFight):
        if killtime_min and fight.duration < (killtime_min * 1000):
            return False
        if killtime_max and fight.duration > (killtime_max * 1000):
            return False

        if not fight.composition:
            return False

        for spec_expr in specs:
            expr = FilterExpression.parse_str(spec_expr)
            if not expr.run(fight.composition["specs"]):
                return False

        for role_expr in roles:
            expr = FilterExpression.parse_str(role_expr)
            if not expr.run(fight.composition["roles"]):
                return False

        return True

    for report in comp_ranking.reports:
        report.fights = [fight for fight in report.fights if fight_filter(fight)]

    comp_ranking.reports = [r for r in comp_ranking.reports if r.fights]
    comp_ranking.reports = comp_ranking.reports[:limit]
    return comp_ranking


################################################################################
# Tasks
#
@router.get("/comp_ranking/load/{boss_slug}")
async def task_load_comp_rankings(
    game_version: GameVersionDep,
    response: fastapi.Response,
    boss_slug: str = "all",
    limit: int = 50,
    *,
    clear: bool = False,
):
    """Submit a scheduled task to update a single or all Comp Rankings."""
    response.headers["Cache-Control"] = "no-cache"

    payloads: list[CompRankingPayload] = []

    if clear:
        payloads.append(CompRankingPayload(game_version=game_version.name, boss_slug=boss_slug, clear=True))

    pages = limit // 50
    for page in range(pages):
        payloads.append(
            CompRankingPayload(
                game_version=game_version.name,
                boss_slug=boss_slug,
                page=page + 1,  # +1 because pages start at one.
            ),
        )

    if payloads:
        sqs.send_message_batch(payloads=payloads)

    return {
        "message": "task queued",
        "payloads": payloads,
    }
