"""Amethrax.

Drafted from the casts in the three top kills, e.g. https://www.warcraftlogs.com/reports/Zw7af2NR4mdTXKn8?fight=81
"""

from lorgs.models.raid_boss import RaidBoss


AMETHRAX = RaidBoss(
    id=3484,
    name="Amethrax",
    nick="Amethrax",
    icon="achievement_dungeon_vaultofthewardens.jpg",
)
boss = AMETHRAX

################################################################################
# Spells

# raid damage plus a dot
boss.add_cast(
    spell_id=1305867,
    name="Geode Pulse",
    duration=2,
    color="rgb(186, 120, 245)",
    icon="inv_datacrystal07.jpg",
)

boss.add_cast(
    spell_id=1304518,
    name="Amethyst Attunement",
    duration=3,
    color="rgb(186, 120, 245)",
    icon="inv_jewelcrafting_nightseye_02.jpg",
)

boss.add_cast(
    spell_id=1305127,
    name="Amethyst Expulsion",
    duration=3,
    color="rgb(186, 120, 245)",
    icon="inv_ore_eternium.jpg",
)

# cone and knockback
boss.add_cast(
    spell_id=1322304,
    name="Crystal Breaker",
    duration=1,
    color="rgb(200, 160, 110)",
    icon="inv_weapon_hand_08.jpg",
)
