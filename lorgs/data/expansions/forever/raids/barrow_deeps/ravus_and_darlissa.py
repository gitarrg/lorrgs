"""Ravus and Darlissa.

Drafted from the casts in the three top kills, e.g. https://www.warcraftlogs.com/reports/NJMvmfcRKPgDTrjn?fight=37
"""

from lorgs.models.raid_boss import RaidBoss


RAVUS_AND_DARLISSA = RaidBoss(
    id=3485,
    name="Ravus and Darlissa",
    nick="Ravus & Darlissa",
    icon="achievement_dungeon_vaultofthewardens.jpg",
)
boss = RAVUS_AND_DARLISSA

################################################################################
# Spells

# every 30s, a 6s debuff on players
boss.add_cast(
    spell_id=1292397,
    name="Out With a Bang",
    duration=6,
    color="rgb(220, 60, 60)",
    icon="sha_spell_warlock_demonsoul_nightborne.jpg",
    variations=[
        1292407,  # Out With a Bang
    ],
)

# every 20s, cast twice
boss.add_cast(
    spell_id=1293180,
    name="Passion Nova",
    duration=2,
    color="rgb(230, 110, 180)",
    icon="inv_misc_greateressence.jpg",
)

# every 30s
boss.add_cast(
    spell_id=1292412,
    name="Wicked Discharge",
    duration=1,
    color="rgb(150, 90, 200)",
    icon="ability_hunter_harass.jpg",
)

# every 40s, links two players
boss.add_cast(
    spell_id=1292375,
    name="Primal Attraction",
    duration=10,
    color="rgb(240, 150, 200)",
    icon="inv_valentinescardtornleft.jpg",
    variations=[
        1292376,  # Primal Attraction
    ],
)

# tank hit
boss.add_cast(
    spell_id=1292465,
    name="Ravish",
    duration=1,
    color="rgb(200, 160, 110)",
    icon="inv_misc_crop_01.jpg",
    show=False,
)
