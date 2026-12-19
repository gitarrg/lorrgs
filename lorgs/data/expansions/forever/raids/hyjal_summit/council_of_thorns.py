"""Council of Thorns.

Four druids: Lady Starsong, Mave Whisperwind, Elder Sendariel and Baelin Ashleaf.

Drafted from the casts in the three top kills, e.g. https://www.warcraftlogs.com/reports/gQ9R2FajDVTkJpvc?fight=92
"""

from lorgs.models.raid_boss import RaidBoss


COUNCIL_OF_THORNS = RaidBoss(
    id=3347,
    name="Council of Thorns",
    nick="Council",
)
boss = COUNCIL_OF_THORNS

################################################################################
# Spells

# Mave: heals all allies over 10s
boss.add_cast(
    spell_id=1280634,
    name="Tranquility",
    event_type="begincast",  # mostly interrupted: logs rarely have the cast
    duration=10,
    color="rgb(90, 190, 90)",
    icon="spell_nature_tranquility.jpg",
)

# Starsong: raid nature dot
boss.add_cast(
    spell_id=1289133,
    name="Mass Insect Swarm",
    duration=21,
    color="rgb(90, 190, 90)",
    icon="spell_nature_insectswarm.jpg",
)

# Sendariel: treants
boss.add_cast(
    spell_id=1281765,
    name="Force of Nature",
    duration=5,
    color="rgb(150, 150, 150)",
    icon="ability_druid_forceofnature.jpg",
)

# Sendariel: 30s hurricane
boss.add_cast(
    spell_id=1289129,
    name="Hurricane",
    duration=3,
    color="rgb(90, 190, 90)",
    icon="spell_nature_cyclone.jpg",
)

# Baelin: +10% damage to nearby allies
boss.add_cast(
    spell_id=1289145,
    name="Empowering Roar",
    duration=5,
    color="rgb(220, 60, 60)",
    icon="spell_druid_stamedingroar.jpg",
)

# Baelin
boss.add_cast(
    spell_id=1289137,
    name="Dire Bear Form",
    duration=1,
    color="rgb(200, 160, 110)",
    icon="ability_racial_bearform.jpg",
    show=False,
)

# Baelin
boss.add_cast(
    spell_id=1289136,
    name="Dire Cat Form",
    duration=1,
    color="rgb(200, 160, 110)",
    icon="ability_druid_catform.jpg",
    show=False,
)

# Starsong
boss.add_cast(
    spell_id=1280472,
    name="Starsurge",
    duration=3,
    color="rgb(186, 120, 245)",
    icon="spell_arcane_invocation.jpg",
    show=False,
)
