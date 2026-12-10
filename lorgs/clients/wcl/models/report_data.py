from __future__ import annotations

# IMPORT STANDARD LIBRARIES
import datetime
import typing

# IMPORT THIRD PARTY LIBRARIES
from pydantic import BaseModel, field_validator

# IMPORT LOCAL LIBRARIES
from .guild import Guild
from .report_events import ReportEvent
from .report_fight import ReportFight
from .report_master_data import ReportMasterData
from .report_summary import ReportSummary
from .user import User
from .zone import Zone


class TalentTreeNode(BaseModel):
    """One node from CombatantInfo `talentTree`. `id` is the node entry id."""

    id: int
    rank: int = 1


class CombatantInfo(BaseModel):
    """One combatant in a fight. Spec Ranking reads `talentTree` for the ranked player."""

    sourceID: int = 0
    talentTree: list[TalentTreeNode] = []


class Report(BaseModel):
    """A single report uploaded by a player to a guild or personal logs."""

    code: str = ""
    """The report code, a unique value used to identify the report."""

    title: str = ""
    """A title for the report."""

    startTime: datetime.datetime = datetime.datetime.fromtimestamp(0, datetime.UTC)
    """The start time of the report. Representing the timestamp of the first event contained in the report.."""

    endTime: datetime.datetime = datetime.datetime.fromtimestamp(0, datetime.UTC)
    """The end time of the report. Representing the timestamp of the last event contained in the report."""

    visibility: typing.Literal["public", "private", "unlisted"] = "public"
    """The visibility level of the report."""

    summary: ReportSummary | None = None
    """Summary Overview (queried via `table(..., dataType: Summary)`."""

    events: list[ReportEvent] = []
    """A set of report events, filterable via arguments like type, source, target, ability, etc."""

    combatant: list[CombatantInfo] = []
    """CombatantInfo for the fight, when the query asks for it. Same `events { data }` wrapper."""

    masterData: ReportMasterData | None = None

    fights: list[ReportFight] = []

    zone: Zone = Zone(id=-1, name="unknown")

    owner: User = User(id=0, name="")
    """The user that uploaded the report."""

    guild: Guild | None = None
    """The guild that the report belongs to. If this is null, then the report was uploaded to the user's personal logs."""

    @field_validator("combatant", mode="before")
    @classmethod
    def unwrap_combatant_data(cls, v: typing.Any) -> typing.Any:
        """CombatantInfo comes back as `events { data }`, under whatever alias the query used."""
        if isinstance(v, dict):
            return v.get("data") or []
        return v

    @field_validator("events", mode="before")
    @classmethod
    def unwrap_event_data(cls, v):
        """Events come wrapped in a ReportEventPaginator (`events { data }`). Lets skip that step."""
        try:
            return v["data"]
        except (KeyError, TypeError) as e:
            raise ValueError("Missing `data`.") from e

    @field_validator("summary", mode="before")
    @classmethod
    def unwrap_summary_data(cls, v):
        """`table(...)` returns JSON wrapped in `data`. Lets skip that step."""
        if v is None:
            return v
        try:
            return v["data"]
        except (KeyError, TypeError) as e:
            raise ValueError("Missing `data`.") from e


class ReportData(BaseModel):
    """The ReportData object enables the retrieval of single reports or filtered collections of reports."""

    report: Report
