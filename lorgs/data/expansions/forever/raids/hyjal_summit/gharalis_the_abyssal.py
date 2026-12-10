"""Gharalis the Abyssal.

Kathris joins near the end and stuns the raid with Piercing Wail.

Drafted from the casts in the three top kills, e.g. https://www.warcraftlogs.com/reports/GxCpwQB94D8jnatZ?fight=24
"""

from lorgs.models.raid_boss import RaidBoss


GHARALIS_THE_ABYSSAL = RaidBoss(
    id=3345,
    name="Gharalis the Abyssal",
    nick="Gharalis",
    icon="achievement_zone_mount-hyjal.jpg",
)
boss = GHARALIS_THE_ABYSSAL

################################################################################
# Spells

# raid damage plus a physical dot
boss.add_cast(
    spell_id=1263086,
    name="Boiling Scream",
    duration=2,
    color="rgb(220, 60, 60)",
    icon="ability_ironmaidens_corruptedblood.jpg",
)

# acid bolt, damage to players within 50 yds of the impact
boss.add_cast(
    spell_id=1263726,
    name="Rotting Spit",
    duration=3,
    color="rgb(140, 70, 200)",
    icon="spell_shadow_demonicempathy.jpg",
)

# slow and nature damage to nearby players
boss.add_cast(
    spell_id=1298627,
    name="Reeking Miasma",
    duration=3,
    color="rgb(90, 190, 90)",
    icon="ability_creature_poison_01.jpg",
)

# Kathris: stuns all players for 8s
boss.add_cast(
    spell_id=1287735,
    name="Piercing Wail",
    duration=8,
    color="rgb(140, 70, 200)",
    icon="spell_shadow_psychicscream.jpg",
)

# tank bite, 20s bleed
boss.add_cast(
    spell_id=1263129,
    name="Vicious Bite",
    duration=1,
    color="rgb(232, 143, 42)",
    icon="ability_racial_cannibalize.jpg",
    show=False,
)
