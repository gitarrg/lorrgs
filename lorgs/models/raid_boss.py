"""Defines an Encounter/RaidBoss in the Game.."""

from __future__ import annotations

# IMPORT STANDARD LIBRARIES
import typing
from enum import Enum
from typing import Any

# IMPORT THIRD PARTY LIBRARIES
import pydantic

# IMPORT LOCAL LIBRARIES
from lorgs import utils
from lorgs.models.wow_actor import WowActor
from lorgs.models.wow_trinket import WowTrinket


if typing.TYPE_CHECKING:
    from lorgs.clients import wcl
    from lorgs.models.raid_zone import RaidZone
    from lorgs.models.warcraftlogs_cast import Cast
    from lorgs.models.warcraftlogs_fight import Phase
    from lorgs.models.wow_spell import WowSpell


class RaidBoss(WowActor):
    """A raid boss in the Game."""

    id: int
    """The Encounter ID."""

    name: str = ""
    """Full Name of the Boss (eg.: "Halondrus the Reclaimer")."""

    nick: str = ""
    """Short commonly used Nickname. eg.: "Halondrus"."""

    icon: str = ""
    """Name of the Icon file. eg.: ``"inv_achievement_raid_progenitorraid_progenium_keeper.jpg"``"""

    trinkets: list[WowTrinket] = []
    """Trinkets which can drop from this Boss."""

    class PhaseType(Enum):
        """Type of phases for a boss."""

        STATIC = "static"
        DYNAMIC = "dynamic"

    phase_type: PhaseType = PhaseType.STATIC
    """Type of phases for this boss."""

    phase_spells: list[int] = []
    """Spell ids of the boss Casts `process_phases` needs. Loaded together with the phases."""

    _zone: RaidZone | None = pydantic.PrivateAttr(default=None)
    """Filled in by the Game Version's `GameData`."""

    @property
    def zone(self) -> RaidZone | None:
        """The Raid Zone this Boss belongs to."""
        return self._zone

    def __repr__(self):
        return f"<RaidBoss(id={self.id} name={self.name})>"

    # alias
    def add_cast(self, *args: Any, **kwargs: Any) -> WowSpell:
        return self.add_spell(*args, **kwargs)

    def add_trinket(self, **kwargs: Any) -> WowTrinket:
        trinket = WowTrinket(**kwargs)
        self.trinkets.append(trinket)
        return trinket

    def process_phases(self, phases: list[Phase], casts: list[Cast]) -> list[Phase]:  # ruff: ignore[unused-self, unused-method-parameter]
        """Return this boss's Phases. The default leaves them unchanged."""
        return phases

    def phase_from_transition(self, transition: wcl.PhaseTransition) -> Phase | None:  # ruff: ignore[unused-self]
        """Map a WCL phase transition into a fight Phase.

        Returns None if this transition should be skipped.
        """
        # inlined to avoid a cycle: Fight -> Boss -> RaidBoss
        from lorgs.models.warcraftlogs_fight import Phase  # ruff: ignore[import-outside-top-level]

        if transition.startTime <= 100:  # ruff: ignore[magic-value-comparison]  # skip pull as phase
            return None

        return Phase(ts=transition.startTime, phase_id=transition.id)

    @property
    def name_slug(self) -> str:
        """Complete Name slugified. eg.: `"halondrus-the-reclaimer"`."""
        return utils.slug(self.name, space="-")

    # Alias to maintain the Actor-Interface
    @property
    def full_name_slug(self) -> str:
        return self.name_slug

    def as_dict(self) -> dict[str, typing.Any]:
        return {
            "id": self.id,
            # renames to match the "Actor"-Interface
            "name": self.nick or self.name,
            "icon": self.icon,
            "full_name": self.name,
            "full_name_slug": self.name_slug,
            "phase_type": self.phase_type.value,
        }
