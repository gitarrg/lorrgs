"""Well of Sorrow.

Drafted from the casts in the three top kills, e.g. https://www.warcraftlogs.com/reports/xYzbaTJMWNQHjChZ?fight=60
"""

from lorgs.models.raid_boss import RaidBoss


WELL_OF_SORROW = RaidBoss(
    id=3483,
    name="Well of Sorrow",
    nick="Well",
    icon="achievement_dungeon_vaultofthewardens.jpg",
)
boss = WELL_OF_SORROW

################################################################################
# Spells

# raid frost damage
boss.add_cast(
    spell_id=1293569,
    name="Merciless Flood",
    duration=2,
    color="rgb(220, 60, 60)",
    icon="shaman_pvp_ripplingwaters.jpg",
)

# Corrupted Tear adds
boss.add_cast(
    spell_id=1293400,
    name="Summon Tears",
    duration=2,
    color="rgb(150, 150, 150)",
    icon="inv_maldraxxusslime_green.jpg",
)

boss.add_cast(
    spell_id=1311134,
    name="Power Overwhelming",
    duration=3,
    color="rgb(240, 220, 120)",
    icon="inv_artifact_powerofthedarkside.jpg",
    show=False,
)

boss.add_cast(
    spell_id=1293599,
    name="Hydraulic Press",
    duration=1,
    color="rgb(232, 143, 42)",
    icon="shaman_pvp_ripplingwaters.jpg",
    show=False,
)
