"""Chillhowl.

Drafted from the casts in the three top kills, e.g. https://www.warcraftlogs.com/reports/4RWythHmk7QaqNZn?fight=54
"""

from lorgs.models.raid_boss import RaidBoss


CHILLHOWL = RaidBoss(
    id=3491,
    name="Chillhowl",
    nick="Chillhowl",
    icon="achievement_dungeon_vaultofthewardens.jpg",
)
boss = CHILLHOWL

################################################################################
# Spells

# pulls players in for 10s, with Blizzard
boss.add_cast(
    spell_id=1302882,
    name="Frigid Squall",
    duration=10,
    color="rgb(100, 180, 240)",
    icon="spell_shadow_soulleech_2.jpg",
)

# frost damage within 20 yds
boss.add_cast(
    spell_id=1304936,
    name="Furious Smash",
    duration=1,
    color="rgb(100, 180, 240)",
    icon="ability_deathknight_pillaroffrost.jpg",
)

boss.add_cast(
    spell_id=1302770,
    name="Snowlder Toss",
    duration=1.5,
    color="rgb(100, 180, 240)",
    icon="inv_ammo_snowball.jpg",
    variations=[
        1302766,  # Snowlder Toss
    ],
)

boss.add_cast(
    spell_id=1302987,
    name="Stalagmite Upheaval",
    duration=1,
    color="rgb(100, 180, 240)",
    icon="spell_frost_iceshard.jpg",
    show=False,
)

boss.add_cast(
    spell_id=1302623,
    name="Rime Slam",
    duration=1,
    color="rgb(232, 143, 42)",
    icon="spell_frost_iceclaw.jpg",
    show=False,
)
