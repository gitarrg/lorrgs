"""Bandalar, Summit Guardian.

Channels Force of Nature about every 60s; roots and Heaven's Wrath follow it.

Drafted from the casts in the three top kills, e.g. https://www.warcraftlogs.com/reports/qckp28KxvbjN3FRr?fight=2
"""

from lorgs.models.raid_boss import RaidBoss


BANDALAR_SUMMIT_GUARDIAN = RaidBoss(
    id=3337,
    name="Bandalar, Summit Guardian",
    nick="Bandalar",
    icon="achievement_zone_mount-hyjal.jpg",
)
boss = BANDALAR_SUMMIT_GUARDIAN

################################################################################
# Spells

# channeled, about every 60s
boss.add_cast(
    spell_id=1250316,
    name="Force of Nature",
    duration=10,
    color="rgb(90, 190, 90)",
    icon="spell_nature_naturesblessing.jpg",
)

# roots players
boss.add_cast(
    spell_id=1250381,
    name="Entangling Roots",
    duration=3,
    color="rgb(90, 190, 90)",
    icon="spell_nature_stranglevines.jpg",
)

# primes the target to explode on nearby allies after 5s
boss.add_cast(
    spell_id=1250387,
    name="Heaven's Wrath",
    duration=5,
    color="rgb(186, 120, 245)",
    icon="ability_vehicle_electrocharge.jpg",
)

# nature cone on the tank
boss.add_cast(
    spell_id=1250494,
    name="Wild Slash",
    duration=1,
    color="rgb(232, 143, 42)",
    icon="inv_sword_1h_nature_d_01.jpg",
    show=False,
)
