"""Elder Tangleclaw.

Summons two random totems (earth, fire, wind, water) every ~46s.

Drafted from the casts in the three top kills, e.g. https://www.warcraftlogs.com/reports/kMN4vc87wfqGPjTJ?fight=52
"""

from lorgs.models.raid_boss import RaidBoss


ELDER_TANGLECLAW = RaidBoss(
    id=3486,
    name="Elder Tangleclaw",
    nick="Tangleclaw",
    icon="achievement_dungeon_vaultofthewardens.jpg",
)
boss = ELDER_TANGLECLAW

################################################################################
# Spells

# summons 2 totems
boss.add_cast(
    spell_id=1298801,
    name="Summon Totem",
    duration=2,
    color="rgb(150, 150, 150)",
    icon="trade_engineering.jpg",
)

# Earth Totem: Earthen Rumblers
boss.add_cast(
    spell_id=1299020,
    name="Call of the Earth",
    duration=5,
    color="rgb(150, 150, 150)",
    icon="spell_nature_earthelemental_totem.jpg",
)

# Water Totem: encases a player
boss.add_debuff(
    spell_id=1301177,
    name="Crushing Waters",
    duration=6,
    color="rgb(90, 190, 90)",
    icon="inv_elemental_primal_water.jpg",
)

# summons the missing totems and heals the active ones
boss.add_cast(
    spell_id=1302496,
    name="Totemic Resurgence",
    duration=3,
    color="rgb(220, 60, 60)",
    icon="ability_shaman_totemrelocation.jpg",
)

boss.add_cast(
    spell_id=1302131,
    name="Chain Lightning",
    duration=3,
    color="rgb(90, 190, 90)",
    icon="spell_nature_chainlightning.jpg",
    show=False,
)
