"""Ancient of Decay.

Putrefaction channel every ~52s; Fungus adds explode.

Drafted from the casts in the three top kills, e.g. https://www.warcraftlogs.com/reports/C39RrabHdDgzt84F?fight=22
"""

from lorgs.models.raid_boss import RaidBoss


ANCIENT_OF_DECAY = RaidBoss(
    id=3344,
    name="Ancient of Decay",
    nick="Ancient",
    icon="achievement_zone_mount-hyjal.jpg",
)
boss = ANCIENT_OF_DECAY

################################################################################
# Spells

# 8s channel
boss.add_buff(
    spell_id=1258974,
    name="Putrefaction",
    duration=8,
    color="rgb(90, 190, 90)",
    icon="ability_creature_poison_06.jpg",
)

# breath
boss.add_cast(
    spell_id=1258572,
    name="Rotting Breath",
    duration=2,
    color="rgb(90, 190, 90)",
    icon="spell_deathknight_necroticplague.jpg",
)

boss.add_cast(
    spell_id=1258747,
    name="Mycosis",
    duration=1,
    color="rgb(90, 190, 90)",
    icon="inv_mushroom_09.jpg",
    show=False,
)

# tank strike
boss.add_cast(
    spell_id=1258277,
    name="Putrid Strike",
    duration=1,
    color="rgb(232, 143, 42)",
    icon="ability_smash.jpg",
    show=False,
)

# Fungus explodes
boss.add_cast(
    spell_id=1315458,
    name="Spore Explosion",
    duration=5,
    color="rgb(150, 150, 150)",
    icon="inv_helm_armor_fungarian_d_01_red.jpg",
    show=False,
)
