"""Sylvestris Dusksong.

Stormwraith starts immune (Elune's Grace), then Sylvestris becomes immune ~46s in.

Drafted from the casts in the three top kills, e.g. https://www.warcraftlogs.com/reports/73wQDtZ6y89cqRPY?fight=85
"""

from lorgs.models.raid_boss import RaidBoss


SYLVESTRIS_DUSKSONG = RaidBoss(
    id=3340,
    name="Sylvestris Dusksong",
    nick="Sylvestris",
    icon="achievement_zone_mount-hyjal.jpg",
)
boss = SYLVESTRIS_DUSKSONG

################################################################################
# Spells

# Stormwraith takes 99% less damage
boss.add_buff(
    spell_id=1272804,
    name="Elune's Grace",
    duration=55,
    color="rgb(240, 220, 120)",
    icon="spell_holy_elunesgrace.jpg",
)

# Sylvestris takes 99% less damage
boss.add_buff(
    spell_id=1272794,
    name="Elune's Grace",
    duration=49,
    color="rgb(240, 220, 120)",
    icon="spell_holy_elunesgrace.jpg",
)

# arrows rain at a random player
boss.add_cast(
    spell_id=1272606,
    name="Rain of Arrows",
    duration=5,
    color="rgb(200, 160, 110)",
    icon="inv_ammo_arrow_01.jpg",
)

# curse, big shadow damage after 10s
boss.add_cast(
    spell_id=1272973,
    name="Ruination",
    duration=10,
    color="rgb(140, 70, 200)",
    icon="ability_creature_cursed_03.jpg",
)

# Stormwraith leaps to a player, slows within 10 yds
boss.add_cast(
    spell_id=1272959,
    name="Storm Leap",
    duration=2,
    color="rgb(90, 190, 90)",
    icon="ability_thunderking_thunderstruck.jpg",
    variations=[
        1272962,  # Storm Leap
    ],
)

# Stormwraith: lightning at random nearby locations
boss.add_buff(
    spell_id=1307007,
    name="Lightning Aura",
    duration=120,
    color="rgb(90, 190, 90)",
    icon="spell_nature_lightning.jpg",
)

# bouncing arrow
boss.add_cast(
    spell_id=1272758,
    name="Ricochet",
    duration=2,
    color="rgb(200, 160, 110)",
    icon="inv_ability_darkrangerhunter_blackarrow.jpg",
    show=False,
)

# heavy shot on the current target
boss.add_cast(
    spell_id=1272771,
    name="Charged Shot",
    duration=4,
    color="rgb(232, 143, 42)",
    icon="ability_hunter_zenarchery.jpg",
    show=False,
)

# Stormwraith: bleed
boss.add_cast(
    spell_id=1272982,
    name="Rupture",
    duration=1,
    color="rgb(232, 143, 42)",
    icon="ability_druid_ravage.jpg",
    show=False,
)
