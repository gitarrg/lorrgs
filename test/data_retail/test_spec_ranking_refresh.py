"""Spec Ranking Refresh skips reports Warcraft Logs will not show."""

import asyncio
import datetime
import logging

import pytest

import lorgs.data  # noqa: F401  # registers specs and bosses
from lorgs.clients.wcl.client import PrivateReportError, UnknownReportError, WarcraftlogsQueryError
from lorgs.data import RETAIL
from lorgs.data.expansions.midnight.raids.the_venomous_abyss.nekzali import RITUAL_OF_AWAKENING, SOUL_TRANSFER
from lorgs.loaders.spec_ranking import SpecRankingLoader
from lorgs.models.warcraftlogs_boss import Boss
from lorgs.models.warcraftlogs_cast import Cast
from lorgs.models.warcraftlogs_fight import Fight, Phase
from lorgs.models.warcraftlogs_player import Player
from lorgs.models.warcraftlogs_ranking import SpecRanking
from lorgs.models.warcraftlogs_report import Report

from ..helpers import aliased_slices


GOOD_REPORT = "goodreport000001"
PRIVATE_REPORT = "privatereport001"
# Fight start minus report start, from the ranking rows below.
FIGHT_OFFSET = 741412
AURA_MASTERY = 31821
BOSS_CAST = 1285681


def _ranking_row(*, name: str, amount: float, code: str, fight_id: int) -> dict[str, object]:
    return {
        "name": name,
        "class": "Paladin",
        "spec": "Holy",
        "amount": amount,
        "duration": 120000,
        "startTime": 1634544096374,
        "report": {
            "code": code,
            "fightID": fight_id,
            "startTime": 1634543354962,
        },
    }


RANKINGS = {
    "worldData": {
        "encounter": {
            "characterRankings": {
                "rankings": [
                    _ranking_row(name="Skipped", amount=200, code=PRIVATE_REPORT, fight_id=5),
                    _ranking_row(name="Kept", amount=100, code=GOOD_REPORT, fight_id=8),
                ],
            },
        },
    },
}


def _report_body(body: str) -> dict[str, object]:
    """The `report` object for one aliased slice, chosen from what that slice asks for."""
    if "CombatantInfo" in body:
        return {
            "events": {
                "data": [
                    {"type": "cast", "sourceID": 9, "timestamp": FIGHT_OFFSET + 10_000, "abilityGameID": AURA_MASTERY},
                ],
            },
            "combatant": {"data": [{"sourceID": 9, "talentTree": [{"id": 100, "rank": 2}, {"id": 101}]}]},
        }
    if "phaseTransitions" in body:
        return {
            "fights": [{"id": -1, "phaseTransitions": [{"id": 3, "startTime": FIGHT_OFFSET + 180_000}]}],
            "events": {
                "data": [
                    {
                        "type": "cast",
                        "timestamp": FIGHT_OFFSET + 90_000,
                        "abilityGameID": RITUAL_OF_AWAKENING,
                        "sourceID": 1,
                    },
                    {
                        "type": "cast",
                        "timestamp": FIGHT_OFFSET + 150_000,
                        "abilityGameID": SOUL_TRANSFER,
                        "sourceID": 1,
                    },
                ],
            },
        }
    return {
        "events": {
            "data": [{"type": "cast", "sourceID": 1, "timestamp": FIGHT_OFFSET + 20_000, "abilityGameID": BOSS_CAST}],
        },
    }


class FakeWarcraftlogsClient:
    """Warcraft Logs stand-in: one report is refused, everything else loads."""

    def __init__(self, refused: type[Exception]) -> None:
        self.refused = refused

    async def query(self, query: str) -> dict[str, object]:
        if "characterRankings" in query:
            return RANKINGS
        if PRIVATE_REPORT in query:
            raise self.refused("You do not have permission to view this report.")
        slices = aliased_slices(query)
        if slices is not None:
            return {alias: {"report": _report_body(body)} for alias, body in slices}
        return {"reportData": {"report": _report_body(query)}}


ONE_FIGHT_RANKINGS = {
    "worldData": {
        "encounter": {
            "characterRankings": {
                "rankings": [_ranking_row(name="Kept", amount=100, code=GOOD_REPORT, fight_id=8)],
            },
        },
    },
}


class OneFightClient(FakeWarcraftlogsClient):
    """Rankings page with a single fight, so that fight is the top one."""

    def __init__(self) -> None:
        super().__init__(PrivateReportError)
        self.queries: list[str] = []

    async def query(self, query: str) -> dict[str, object]:
        self.queries.append(query)
        if "characterRankings" in query:
            return ONE_FIGHT_RANKINGS
        return await super().query(query)


class RecordingWarcraftlogsClient(FakeWarcraftlogsClient):
    """Records every query string."""

    def __init__(self, refused: type[Exception]) -> None:
        super().__init__(refused)
        self.queries: list[str] = []

    async def query(self, query: str) -> dict[str, object]:
        self.queries.append(query)
        return await super().query(query)


def _refresh(caplog: pytest.LogCaptureFixture, refused: type[Exception]) -> SpecRanking:
    ranking = SpecRanking(
        game_version="retail",
        difficulty="mythic",
        spec_slug="paladin-holy",
        boss_slug="nekzali-the-soulcoiler",
        metric="hps",
    )
    with caplog.at_level(logging.WARNING, logger="Lorgs"):
        asyncio.run(SpecRankingLoader(ranking, RETAIL).load(client=FakeWarcraftlogsClient(refused), limit=10))
    return ranking


def test_refresh_drops_a_private_report_and_keeps_the_others(caplog: pytest.LogCaptureFixture) -> None:
    ranking = _refresh(caplog, PrivateReportError)

    assert [report.report_id for report in ranking.reports] == [GOOD_REPORT]
    assert ranking.players[0].talents == {100: 2, 101: 1}
    assert PRIVATE_REPORT in caplog.text


def test_refresh_drops_a_deleted_report_and_keeps_the_others(caplog: pytest.LogCaptureFixture) -> None:
    ranking = _refresh(caplog, UnknownReportError)

    assert [report.report_id for report in ranking.reports] == [GOOD_REPORT]
    assert PRIVATE_REPORT in caplog.text


def test_refresh_keeps_an_already_loaded_report_without_querying_it() -> None:
    ranking = SpecRanking(
        game_version="retail",
        difficulty="mythic",
        spec_slug="paladin-holy",
        boss_slug="nekzali-the-soulcoiler",
        metric="hps",
        reports=[
            _stored_report(GOOD_REPORT, fight_id=8, name="Kept", amount=200),
            _stored_report(PRIVATE_REPORT, fight_id=5, name="Skipped", amount=100),
        ],
    )
    client = RecordingWarcraftlogsClient(PrivateReportError)

    asyncio.run(SpecRankingLoader(ranking, RETAIL).load(client=client, limit=10))

    assert [report.report_id for report in ranking.reports] == [GOOD_REPORT, PRIVATE_REPORT]
    assert client.queries
    assert all("includeCombatantInfo: false" in query for query in client.queries)
    assert all(GOOD_REPORT not in query and PRIVATE_REPORT not in query for query in client.queries)


def _stored_report(code: str, *, fight_id: int, name: str, amount: float) -> Report:
    return Report(
        report_id=code,
        start_time=datetime.datetime(2026, 1, 1, tzinfo=datetime.UTC),
        fights=[
            Fight(
                fight_id=fight_id,
                start_time=datetime.datetime(2026, 1, 1, tzinfo=datetime.UTC),
                duration=120000,
                players=[
                    Player(
                        name=name,
                        total=amount,
                        spec_slug="paladin-holy",
                        casts=[Cast(spell_id=1, timestamp=1)],
                    ),
                ],
                boss=Boss(boss_slug="nekzali-the-soulcoiler", casts=[Cast(spell_id=1, timestamp=1)]),
                phases=[Phase(ts=1, phase_id=1)],
            ),
        ],
    )


def test_refresh_drops_a_report_that_fails_to_load(caplog: pytest.LogCaptureFixture) -> None:
    ranking = _refresh(caplog, WarcraftlogsQueryError)

    assert [report.report_id for report in ranking.reports] == [GOOD_REPORT]
    assert PRIVATE_REPORT in caplog.text


class AlwaysFailingWarcraftlogsClient(FakeWarcraftlogsClient):
    """Rankings load, every report fails."""

    async def query(self, query: str) -> dict[str, object]:
        if "characterRankings" in query:
            return RANKINGS
        raise WarcraftlogsQueryError(["Internal server error."])


def _one_report_ranking(boss_slug: str) -> SpecRanking:
    return SpecRanking(
        game_version="retail",
        difficulty="mythic",
        spec_slug="paladin-holy",
        boss_slug=boss_slug,
        metric="hps",
    )


def test_refresh_loads_a_new_nekzali_fight_in_one_request() -> None:
    """Phases, the ranked player's casts and talents, and the boss casts arrive on one query."""
    ranking = _one_report_ranking("nekzali-the-soulcoiler")
    client = OneFightClient()

    asyncio.run(SpecRankingLoader(ranking, RETAIL).load(client=client, limit=10))

    fight = ranking.get_top_fight()
    assert fight is not None
    assert len([query for query in client.queries if GOOD_REPORT in query]) == 1
    assert [(phase.phase_id, phase.timestamp) for phase in fight.phases] == [
        (1, 0),
        (1.5, 90_000),
        (1.75, 135_000),
        (2, 180_000),
    ]
    player = fight.players[0]
    assert player.talents == {100: 2, 101: 1}
    assert any(cast.spell_id == AURA_MASTERY and cast.timestamp == 10_000 for cast in player.casts)
    assert fight.boss is not None
    assert any(cast.spell_id == BOSS_CAST and cast.timestamp == 20_000 for cast in fight.boss.casts)


def test_refresh_loads_a_static_boss_fight_in_one_request() -> None:
    """A boss without phases still loads the player's casts and, on the top fight, the boss casts."""
    ranking = _one_report_ranking("sszorak")
    client = OneFightClient()

    asyncio.run(SpecRankingLoader(ranking, RETAIL).load(client=client, limit=10))

    fight = ranking.get_top_fight()
    assert fight is not None
    assert len([query for query in client.queries if GOOD_REPORT in query]) == 1
    assert fight.phases == []
    assert any(cast.spell_id == AURA_MASTERY and cast.timestamp == 10_000 for cast in fight.players[0].casts)
    assert fight.boss is not None
    assert any(cast.spell_id == BOSS_CAST and cast.timestamp == 20_000 for cast in fight.boss.casts)


def test_refresh_fails_when_every_report_fails() -> None:
    ranking = SpecRanking(
        game_version="retail",
        difficulty="mythic",
        spec_slug="paladin-holy",
        boss_slug="nekzali-the-soulcoiler",
        metric="hps",
    )

    with pytest.raises(WarcraftlogsQueryError):
        asyncio.run(
            SpecRankingLoader(ranking, RETAIL).load(client=AlwaysFailingWarcraftlogsClient(Exception), limit=10)
        )
