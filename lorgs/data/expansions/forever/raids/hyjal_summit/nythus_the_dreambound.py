"""Nythus the Dreambound.

Unstable Dream (~50s) then Dreamless Waking (~82s): stunned, +100% damage taken for 10s.

Drafted from the casts in the three top kills, e.g. https://www.warcraftlogs.com/reports/GxCpwQB94D8jnatZ?fight=66
"""

from lorgs.models.raid_boss import RaidBoss


NYTHUS_THE_DREAMBOUND = RaidBoss(
    id=3348,
    name="Nythus the Dreambound",
    nick="Nythus",
    icon="achievement_zone_mount-hyjal.jpg",
)
boss = NYTHUS_THE_DREAMBOUND

################################################################################
# Spells

# Nythus: no mana regen; players gain haste and take more damage
boss.add_buff(
    spell_id=1270643,
    name="Unstable Dream",
    duration=30,
    color="rgb(90, 190, 90)",
    icon="spell_fire_burnoutgreen.jpg",
)

# Nythus stunned, +100% damage taken
boss.add_buff(
    spell_id=1270648,
    name="Dreamless Waking",
    duration=10,
    color="rgb(240, 220, 120)",
    icon="inv_legion_faction_dreamweavers.jpg",
)

# brambles on several players
boss.add_debuff(
    spell_id=1271000,
    name="Crushing Brambles",
    duration=5,
    color="rgb(90, 190, 90)",
    icon="spell_nature_stranglevines.jpg",
)

# raid damage, +60% nature damage taken
boss.add_cast(
    spell_id=1315237,
    name="Breath of Decay",
    duration=3,
    color="rgb(90, 190, 90)",
    icon="spell_deathknight_necroticplague.jpg",
    show=False,
)

boss.add_cast(
    spell_id=1296416,
    name="Emerald Lightning",
    duration=2,
    color="rgb(90, 190, 90)",
    icon="ability_deathwing_grasping_tendrilsgreen.jpg",
    show=False,
    variations=[
        1270262,  # Emerald Lightning
    ],
)
