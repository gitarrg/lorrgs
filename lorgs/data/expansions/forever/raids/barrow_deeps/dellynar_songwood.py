"""Del'lynar Songwood.

Drafted from the casts in the three top kills, e.g. https://www.warcraftlogs.com/reports/nhFN14XbAqKz27HP?fight=10
"""

from lorgs.models.raid_boss import RaidBoss


DELLYNAR_SONGWOOD = RaidBoss(
    id=3487,
    name="Del'lynar Songwood",
    nick="Del'lynar",
    icon="achievement_dungeon_vaultofthewardens.jpg",
)
boss = DELLYNAR_SONGWOOD

################################################################################
# Spells

boss.add_cast(
    spell_id=1295752,
    name="Arcane Orb",
    duration=3.5,
    color="rgb(186, 120, 245)",
    icon="spell_mage_arcaneorb.jpg",
)

# 12s debuff on players
boss.add_cast(
    spell_id=1296873,
    name="Runic Tempest",
    duration=12,
    color="rgb(110, 140, 240)",
    icon="spell_mage_nethertempest.jpg",
)

# every ~60s
boss.add_cast(
    spell_id=1296945,
    name="Inexorable Advance",
    duration=5,
    color="rgb(220, 60, 60)",
    icon="ability_mage_massinvisibility.jpg",
)

boss.add_cast(
    spell_id=1297966,
    name="Time Stop",
    duration=3,
    color="rgb(240, 200, 90)",
    icon="spell_mage_altertime_active.jpg",
)

boss.add_cast(
    spell_id=1297971,
    name="Open Portal",
    duration=5,
    color="rgb(186, 120, 245)",
    icon="spell_arcane_blast.jpg",
)
