"""Old Gloomlurker.

Raid damage (Gruesome Wail) every ~18s and Mist-Forgotten Horror adds.

Drafted from the casts in the three top kills, e.g. https://www.warcraftlogs.com/reports/gZRFKr4Ty7CwVjmq?fight=24
"""

from lorgs.models.raid_boss import RaidBoss


OLD_GLOOMLURKER = RaidBoss(
    id=3338,
    name="Old Gloomlurker",
    nick="Gloomlurker",
    icon="achievement_zone_mount-hyjal.jpg",
)
boss = OLD_GLOOMLURKER

################################################################################
# Spells

# physical damage to all players within 30 yds
boss.add_cast(
    spell_id=1271848,
    name="Gruesome Wail",
    duration=2,
    color="rgb(220, 60, 60)",
    icon="spell_shadow_deathscream.jpg",
)

# summons a Mist-Forgotten Horror
boss.add_cast(
    spell_id=1315307,
    name="Beseech the Mists",
    duration=3,
    color="rgb(150, 150, 150)",
    icon="ability_vanish.jpg",
)

# tank knockback, threat reset
boss.add_cast(
    spell_id=1306438,
    name="Mournful Blow",
    duration=1,
    color="rgb(232, 143, 42)",
    icon="ability_kick.jpg",
    show=False,
)
