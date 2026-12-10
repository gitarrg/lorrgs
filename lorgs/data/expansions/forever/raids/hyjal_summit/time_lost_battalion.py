"""Time-Lost Battalion.

Waves: Vaelorian (demon hunter), Basaltus (~40s), Astraea (~95s).

Drafted from the casts in the three top kills, e.g. https://www.warcraftlogs.com/reports/C39RrabHdDgzt84F?fight=32
"""

from lorgs.models.raid_boss import RaidBoss


TIME_LOST_BATTALION = RaidBoss(
    id=3339,
    name="Time-Lost Battalion",
    nick="Battalion",
    icon="achievement_zone_mount-hyjal.jpg",
)
boss = TIME_LOST_BATTALION

################################################################################
# Spells

# Vaelorian: demon form
boss.add_cast(
    spell_id=1291019,
    name="Metamorphosis",
    duration=3,
    color="rgb(120, 220, 50)",
    icon="spell_shadow_shadowform.jpg",
)

# Vaelorian: fire on random players
boss.add_cast(
    spell_id=1290729,
    name="Fel Kindling",
    duration=1.5,
    color="rgb(120, 220, 50)",
    icon="spell_fire_felimmolation.jpg",
)

# Vaelorian: fel fire trail
boss.add_cast(
    spell_id=1290793,
    name="Chaos Brand",
    duration=8,
    color="rgb(120, 220, 50)",
    icon="ability_demonhunter_fierybrand.jpg",
)

# Basaltus: raid damage and knock-up
boss.add_cast(
    spell_id=1291107,
    name="Avalanche Wave",
    duration=4,
    color="rgb(200, 160, 110)",
    icon="spell_shaman_earthquake.jpg",
    variations=[
        1291138,  # Avalanche Wave
    ],
)

# Basaltus
boss.add_cast(
    spell_id=1313152,
    name="Curse of the Mountain",
    duration=3,
    color="rgb(90, 190, 90)",
    icon="spell_nature_stranglevines.jpg",
)

# Basaltus
boss.add_cast(
    spell_id=1291080,
    name="Boulder Toss",
    duration=2,
    color="rgb(200, 160, 110)",
    icon="inv_stone_14.jpg",
    show=False,
)

# Astraea: shield
boss.add_buff(
    spell_id=1291148,
    name="Prismatic Aegis",
    duration=10,
    color="rgb(186, 120, 245)",
    icon="spell_arcane_arcaneresilience.jpg",
)

# Astraea
boss.add_cast(
    spell_id=1313321,
    name="Arcane Bloom",
    duration=2,
    color="rgb(186, 120, 245)",
    icon="spell_mage_arcaneorb.jpg",
)

# Astraea: tank
boss.add_cast(
    spell_id=1291146,
    name="Phasic Rend",
    duration=1,
    color="rgb(232, 143, 42)",
    icon="inv_jewelcrafting_90_reagent_purple.jpg",
    show=False,
)
