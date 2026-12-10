"""Anara Chillwind.

Lunar half first, Umbral half after Astral Bulwark (~60s).

Drafted from the casts in the three top kills, e.g. https://www.warcraftlogs.com/reports/qckp28KxvbjN3FRr?fight=17
"""

from lorgs.models.raid_boss import RaidBoss


ANARA_CHILLWIND = RaidBoss(
    id=3341,
    name="Anara Chillwind",
    nick="Anara",
    icon="achievement_zone_mount-hyjal.jpg",
)
boss = ANARA_CHILLWIND

################################################################################
# Spells

# marks random players; a Collapsing Star forms where it is removed
boss.add_cast(
    spell_id=1271351,
    name="Lunar Mark",
    duration=1.5,
    color="rgb(186, 120, 245)",
    icon="spell_nature_moonglow.jpg",
)

# dot, explodes on players within 20 yds on expiry
boss.add_cast(
    spell_id=1270650,
    name="Lunar Fire",
    duration=1.5,
    color="rgb(186, 120, 245)",
    icon="spell_nature_starfall.jpg",
)

# stars on random players every 1s
boss.add_cast(
    spell_id=1286114,
    name="Starfall",
    duration=2.5,
    color="rgb(186, 120, 245)",
    icon="ability_druid_starfall.jpg",
)

# raid damage and knockback
boss.add_cast(
    spell_id=1288388,
    name="Lunar Cascade",
    duration=1,
    color="rgb(186, 120, 245)",
    icon="spell_arcane_starfire.jpg",
)

# mana shield on Anara
boss.add_buff(
    spell_id=1271632,
    name="Astral Bulwark",
    duration=12,
    color="rgb(240, 220, 120)",
    icon="spell_arcane_arcaneresilience.jpg",
)

# marks random players; a black hole forms where it is removed
boss.add_cast(
    spell_id=1271352,
    name="Umbral Mark",
    duration=1.5,
    color="rgb(140, 70, 200)",
    icon="artifactability_balancedruid_newmoon.jpg",
)

# dot, explodes on players within 20 yds on expiry
boss.add_cast(
    spell_id=1270651,
    name="Umbral Fire",
    duration=1.5,
    color="rgb(140, 70, 200)",
    icon="spell_nature_starfall.jpg",
)
