"""Sonya Darkhollow.

Avatar of Vengeance (1292836, a ~45s buff at ~2:50) looks like a phase change.

Drafted from the casts in the three top kills, e.g. https://www.warcraftlogs.com/reports/NJMvmfcRKPgDTrjn?fight=44
"""

from lorgs.models.raid_boss import RaidBoss


SONYA_DARKHOLLOW = RaidBoss(
    id=3490,
    name="Sonya Darkhollow",
    nick="Sonya",
    icon="achievement_dungeon_vaultofthewardens.jpg",
)
boss = SONYA_DARKHOLLOW

################################################################################
# Spells

# three casts, every ~52s
boss.add_cast(
    spell_id=1305053,
    name="Shadow Barrage",
    duration=3,
    color="rgb(150, 90, 200)",
    icon="spell_holy_circleofrenewal_shadow.jpg",
)

# after a Blink, a 15s bleed on players
boss.add_cast(
    spell_id=1292396,
    name="Fan of Knives",
    duration=2,
    color="rgb(220, 60, 60)",
    icon="ability_rogue_fanofknives.jpg",
)

boss.add_cast(
    spell_id=1308908,
    name="Mark of the Raven",
    duration=6,
    color="rgb(90, 110, 200)",
    icon="inv_pet_wardenowl.jpg",
)

boss.add_cast(
    spell_id=1292828,
    name="Assimilate",
    duration=10,
    color="rgb(240, 200, 90)",
    icon="spell_shadow_burningspirit.jpg",
)

# tank hits
boss.add_cast(
    spell_id=1292753,
    name="Forceful Kick",
    duration=1,
    color="rgb(200, 160, 110)",
    icon="ability_monk_roundhousekick.jpg",
    show=False,
)

boss.add_cast(
    spell_id=1292387,
    name="Shadow Strike",
    duration=1,
    color="rgb(200, 160, 110)",
    icon="ability_rogue_shadowstrike.jpg",
    show=False,
)
