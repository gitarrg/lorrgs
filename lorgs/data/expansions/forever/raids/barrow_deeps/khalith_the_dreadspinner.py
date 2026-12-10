"""Khalith the Dreadspinner.

With Broodweaver Arrax.

Drafted from the casts in the three top kills, e.g. https://www.warcraftlogs.com/reports/zG96CmBr2fPY3KNv?fight=4
"""

from lorgs.models.raid_boss import RaidBoss


KHALITH_THE_DREADSPINNER = RaidBoss(
    id=3489,
    name="Khalith the Dreadspinner",
    nick="Khalith",
    icon="achievement_dungeon_vaultofthewardens.jpg",
)
boss = KHALITH_THE_DREADSPINNER

################################################################################
# Spells

# Khalith fixates a player for 20s
boss.add_cast(
    spell_id=1308207,
    name="Fixate",
    duration=20,
    color="rgb(200, 160, 110)",
    icon="ability_fixated_state_red.jpg",
)

# Arrax: raid damage plus a dot
boss.add_cast(
    spell_id=1292328,
    name="Ruinous Blight",
    duration=3,
    color="rgb(90, 190, 90)",
    icon="inv_ability_poison_orb.jpg",
)

boss.add_cast(
    spell_id=1308194,
    name="Coiled Gallows",
    duration=4,
    color="rgb(200, 160, 110)",
    icon="inv_misc_web_01.jpg",
)

# Arrax: tank hit
boss.add_cast(
    spell_id=1292327,
    name="Dreadful Pierce",
    duration=2,
    color="rgb(232, 143, 42)",
    icon="inv_minespider2_blood.jpg",
    show=False,
)
