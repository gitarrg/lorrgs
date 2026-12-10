"""The Wild King.

Valdrus Blackthorne cycles Wild God forms (30s each), then Wild Form (~190s). Dreamfall, Convoke and Assimilation stay active once cast.

Drafted from the casts in the three top kills, e.g. https://www.warcraftlogs.com/reports/GxCpwQB94D8jnatZ?fight=72
"""

from lorgs.models.raid_boss import RaidBoss


THE_WILD_KING = RaidBoss(
    id=3349,
    name="The Wild King",
    nick="Wild King",
    icon="inv_tabard_raidhyjalc60_b_01_green.jpg",
)
boss = THE_WILD_KING

################################################################################
# Spells

# spider form, 30s
boss.add_cast(
    spell_id=1268815,
    name="Spider Form",
    duration=30,
    color="rgb(140, 70, 200)",
    icon="inv_minespider2_wetlands.jpg",
)

# thunder lizard form, 30s
boss.add_cast(
    spell_id=1268826,
    name="Thunder Lizard Form",
    duration=30,
    color="rgb(90, 190, 90)",
    icon="inv_minespider2_wetlands.jpg",
)

# raven form, 30s
boss.add_cast(
    spell_id=1268774,
    name="Dread Raven Form",
    duration=30,
    color="rgb(140, 70, 200)",
    icon="spell_nature_ravenform.jpg",
)

# 15s cast
boss.add_cast(
    spell_id=1269150,
    name="Wild Form",
    duration=15,
    color="rgb(220, 60, 60)",
    icon="achievement_dungeon_unboundabomination.jpg",
)

# raid damage every 2s for the rest of the fight
boss.add_cast(
    spell_id=1269045,
    name="Dreamfall",
    duration=3,
    color="rgb(90, 190, 90)",
    icon="spell_druid_sunfall.jpg",
)

# a Wild Spirit every 8s
boss.add_cast(
    spell_id=1269047,
    name="Convoke the Spirits",
    duration=3,
    color="rgb(150, 150, 150)",
    icon="spell_nature_wispsplode.jpg",
)

boss.add_buff(
    spell_id=1269048,
    name="Assimilation",
    duration=5,
    color="rgb(90, 190, 90)",
    icon="spell_fire_moltenbloodgreen.jpg",
)

# fears players for 5s
boss.add_cast(
    spell_id=1269585,
    name="Dreadful Screech",
    duration=5,
    color="rgb(140, 70, 200)",
    icon="spell_nzinsanity_fearofdeath.jpg",
)

# charges a player, 4s stun within 15 yds
boss.add_cast(
    spell_id=1269868,
    name="Savage Slam",
    duration=3,
    color="rgb(200, 160, 110)",
    icon="ability_warrior_charge.jpg",
)

boss.add_cast(
    spell_id=1269624,
    name="Malignancy",
    duration=1,
    color="rgb(90, 190, 90)",
    icon="ability_creature_poison_06.jpg",
    show=False,
)

# tank bleed, -50% healing received
boss.add_cast(
    spell_id=1269603,
    name="Dire Laceration",
    duration=1,
    color="rgb(232, 143, 42)",
    icon="ability_ironmaidens_corruptedblood.jpg",
    show=False,
)

boss.add_cast(
    spell_id=1269904,
    name="Chain Lightning",
    duration=1,
    color="rgb(90, 190, 90)",
    icon="spell_nature_chainlightning.jpg",
    show=False,
)
