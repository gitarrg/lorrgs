"""Tracker Stillwind.

Alternates Frosted and Fiery Armaments every ~46s; enrages ~175s in.

Drafted from the casts in the three top kills, e.g. https://www.warcraftlogs.com/reports/fRz1QaCHXFAZnV3r?fight=124
"""

from lorgs.models.raid_boss import RaidBoss


TRACKER_STILLWIND = RaidBoss(
    id=3343,
    name="Tracker Stillwind",
    nick="Stillwind",
    icon="achievement_zone_mount-hyjal.jpg",
)
boss = TRACKER_STILLWIND

################################################################################
# Spells

# frost weapon imbue
boss.add_buff(
    spell_id=1294274,
    name="Frosted Armaments",
    duration=46,
    color="rgb(100, 180, 240)",
    icon="spell_shaman_unleashweapon_frost.jpg",
)

# fire weapon imbue
boss.add_buff(
    spell_id=1294270,
    name="Fiery Armaments",
    duration=46,
    color="rgb(240, 120, 40)",
    icon="spell_shaman_unleashweapon_flame.jpg",
)

# channeled cone barrage
boss.add_cast(
    spell_id=1288961,
    name="Multi-Shot",
    duration=4,
    color="rgb(200, 160, 110)",
    icon="inv_111_hunter_ability_doubleknock.jpg",
    variations=[
        1293958,  # Multi-Shot
    ],
)

# traps arm after 3s, stun 6s
boss.add_cast(
    spell_id=1288850,
    name="Freezing Arrow",
    duration=4,
    color="rgb(100, 180, 240)",
    icon="spell_hunter_exoticmunitions_frozen.jpg",
)

boss.add_cast(
    spell_id=1285990,
    name="Howling Wind",
    duration=3,
    color="rgb(90, 190, 90)",
    icon="spell_nature_cyclone.jpg",
)

# arrow with a 15s bleed
boss.add_cast(
    spell_id=1287976,
    name="Serrated Barb",
    duration=1,
    color="rgb(200, 160, 110)",
    icon="ability_hunter_barbedshot.jpg",
)

boss.add_buff(
    spell_id=1288972,
    name="Enrage",
    duration=30,
    color="rgb(220, 60, 60)",
    icon="spell_shadow_unholyfrenzy.jpg",
)

# tank armor -75%
boss.add_cast(
    spell_id=1288908,
    name="Pierce Armor",
    duration=1,
    color="rgb(232, 143, 42)",
    icon="ability_warrior_riposte.jpg",
    show=False,
)
