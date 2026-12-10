"""Elder Minderel.

Huntress adds first; Minderel engages ~100s in. Crystallize freezes him (+fire damage taken).

Drafted from the casts in the three top kills, e.g. https://www.warcraftlogs.com/reports/GxCpwQB94D8jnatZ?fight=48
"""

from lorgs.models.raid_boss import RaidBoss


ELDER_MINDEREL = RaidBoss(
    id=3342,
    name="Elder Minderel",
    nick="Minderel",
    icon="achievement_zone_mount-hyjal.jpg",
)
boss = ELDER_MINDEREL

################################################################################
# Spells

# Huntress: arcane damage within 12 yds, 15s
boss.add_cast(
    spell_id=1306794,
    name="Lunar Rage",
    duration=5,
    color="rgb(186, 120, 245)",
    icon="inv_ability_eluneschosendruid_boundlessmoonlight.jpg",
)

# Huntress: beam with a dot
boss.add_cast(
    spell_id=1288490,
    name="Lucent Beam",
    duration=1,
    color="rgb(186, 120, 245)",
    icon="ability_druid_cresentburn.jpg",
)

# Minderel frozen and weak to fire
boss.add_buff(
    spell_id=1293889,
    name="Crystallize",
    duration=10,
    color="rgb(100, 180, 240)",
    icon="spell_frost_ice-shards.jpg",
)

# raid-wide dot
boss.add_cast(
    spell_id=1331079,
    name="Moonfire",
    duration=12,
    color="rgb(186, 120, 245)",
    icon="spell_nature_starfall.jpg",
)

# cyclone: stuns for 6s and reduces healing by 75%
boss.add_cast(
    spell_id=1289916,
    name="Cyclone",
    duration=2,
    color="rgb(90, 190, 90)",
    icon="ability_druid_cyclone.jpg",
)

# Enfeeble, Wither and Bloom on players
boss.add_cast(
    spell_id=1286043,
    name="Prismatic Affliction",
    duration=10,
    color="rgb(90, 190, 90)",
    icon="spell_nature_wispsplodegreen.jpg",
)

# tank armor debuff
boss.add_cast(
    spell_id=1288561,
    name="Faerie Fire",
    duration=1,
    color="rgb(232, 143, 42)",
    icon="spell_nature_faeriefire.jpg",
    show=False,
)
