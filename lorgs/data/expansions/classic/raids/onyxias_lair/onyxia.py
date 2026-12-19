"""Onyxia.

Drafted from the casts in the three top kills (WoW Forever), e.g. https://www.warcraftlogs.com/reports/DLYMHhrAawR9qp84?fight=1
"""

from lorgs.models.raid_boss import RaidBoss


ONYXIA = RaidBoss(
    id=251084,
    name="Onyxia",
    nick="Onyxia",
    icon="achievement_boss_onyxia.jpg",
)
boss = ONYXIA

################################################################################
# Spells

# Phase 1 and 3
boss.add_cast(
    spell_id=18435,
    name="Flame Breath",
    duration=2,
    color="rgb(232, 143, 42)",
    icon="spell_fire_fire.jpg",
)

boss.add_cast(
    spell_id=18500,
    name="Wing Buffet",
    duration=1,
    color="rgb(200, 160, 110)",
    icon="inv_misc_monsterscales_14.jpg",
)

# Phase 2
boss.add_cast(
    spell_id=1298428,
    name="Blast Nova",
    duration=5,
    color="rgb(220, 60, 60)",
    icon="spell_fire_selfdestruct.jpg",
)

# Phase 3: fears the raid
boss.add_cast(
    spell_id=22686,
    name="Bellowing Roar",
    duration=1.5,
    color="rgb(150, 90, 200)",
    icon="spell_shadow_charm.jpg",
)

boss.add_cast(
    spell_id=1298437,
    name="Ignite Weapon",
    duration=10,
    color="rgb(232, 143, 42)",
    icon="spell_fire_flameblades.jpg",
    show=False,
)

boss.add_cast(
    spell_id=18392,
    name="Fireball",
    duration=3,
    color="rgb(232, 143, 42)",
    icon="spell_fire_flamebolt.jpg",
    show=False,
)

boss.add_cast(
    spell_id=15847,
    name="Tail Sweep",
    duration=1,
    color="rgb(200, 160, 110)",
    icon="inv_misc_monsterscales_05.jpg",
    show=False,
)
