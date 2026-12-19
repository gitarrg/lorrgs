"""Entombed Sentinels (The Venomous Abyss)."""

from __future__ import annotations

# IMPORT STANDARD LIBRARIES
import typing

# IMPORT LOCAL LIBRARIES
from lorgs.data.retail.classes import *
from lorgs.models.raid_boss import RaidBoss


if typing.TYPE_CHECKING:
    from lorgs.clients import wcl
    from lorgs.models.warcraftlogs_fight import Phase


class EntombedSentinels(RaidBoss):
    id: int = 3445
    name: str = "Entombed Sentinels"
    nick: str = "Sentinels"
    icon: str = "inv_121_raid_achievement_golems.jpg"
    phase_type: RaidBoss.PhaseType = RaidBoss.PhaseType.DYNAMIC

    def phase_from_transition(self, transition: wcl.PhaseTransition) -> Phase | None:
        # Timeline Reminder only tracks the "Phase 1" phases
        if transition.id != 1:
            return None

        # auto enumerate phases
        transition.id = 0

        return super().phase_from_transition(transition)


ENTOMBED_SENTINELS = EntombedSentinels()
boss = ENTOMBED_SENTINELS


################################################################################
# Trinkets


################################################################################
# Spells


boss.add_cast(
    spell_id=1296878,
    name="Shifting Protovenom",
    duration=8,
    color="rgb(245, 158, 20)",
    icon="spell_deathvortex.jpg",
)


# Intermissions
boss.add_cast(
    spell_id=1284588,
    name="Vitriolic Stasis",
    variations=[
        1284606,  # the other Sentinel
    ],
    duration=30,
    color="rgb(230, 41, 120)",
    icon="inv_112_raidtrinkets_blobofswirlingvoid_dark.jpg",
)


########################
# Blood of Ula'tek

# Tank
boss.add_cast(
    spell_id=1284487,
    name="Bloodvenom Injection",
    duration=1.5,
    color="rgb(217, 189, 178)",
    icon="ability_warrior_bloodbath.jpg",
    show=False,
)
boss.add_cast(
    spell_id=1288232,
    name="Unstable Miasma",
    duration=8,
    color="rgb(242, 68, 24)",
    icon="ability_deathwing_bloodcorruption_death.jpg",
    show=False,
)
boss.add_cast(
    spell_id=1284483,
    name="Blighted Blood",
    duration=8,
    color="rgb(128, 26, 13)",
    icon="spell_shadow_lifedrain.jpg",
)


########################
# Breath of Ula'tek

# tank hit
boss.add_cast(
    spell_id=1284458,
    name="Empowering Slam",
    duration=1.5,
    color="rgb(194, 166, 105)",
    icon="inv_mace_1h_pvppandarias3_c_01.jpg",
    show=False,
)
boss.add_cast(
    spell_id=1284434,
    name="Toxic Droplets",
    duration=16,
    color="rgb(164, 217, 80)",
    icon="inv_ability_poison_orb.jpg",
    show=False,
)
boss.add_cast(
    spell_id=1284251,
    name="Venom Coagulation",
    duration=1.5,
    color="rgb(68, 133, 16)",
    icon="inv_ability_poison_nova.jpg",
)
