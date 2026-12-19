"""Kathris the Haunted.

Soul Tether pulls the Fragmented Souls back to her; each one gives her a Soul Vigor stack.

Drafted from the casts in the three top kills, e.g. https://www.warcraftlogs.com/reports/w4gbhLdBaTcCPMWq?fight=25
"""

from lorgs.models.raid_boss import RaidBoss


KATHRIS_THE_HAUNTED = RaidBoss(
    id=3346,
    name="Kathris the Haunted",
    nick="Kathris",
)
boss = KATHRIS_THE_HAUNTED

################################################################################
# Spells

# raid damage, interrupts casts for 6s
boss.add_cast(
    spell_id=1269546,
    name="Shriek",
    event_type="begincast",  # logs have no cast
    duration=2,
    color="rgb(220, 60, 60)",
    icon="spell_shadow_deathsembrace.jpg",
)

# fears several players
boss.add_cast(
    spell_id=1289435,
    name="Tortured Mind",
    duration=4,
    color="rgb(140, 70, 200)",
    icon="spell_shadow_possession.jpg",
)

# shadow damage to nearby players
boss.add_cast(
    spell_id=1269872,
    name="Haunt",
    duration=5,
    color="rgb(140, 70, 200)",
    icon="ability_warlock_haunt.jpg",
)

# pulls the Fragmented Souls to her
boss.add_cast(
    spell_id=1270498,
    name="Soul Tether",
    duration=3,
    color="rgb(150, 150, 150)",
    icon="inv_shadowflame_orb.jpg",
)

# stacking +100% Shrouding Bolt damage taken
boss.add_cast(
    spell_id=1269404,
    name="Shrouding Bolt",
    duration=1.5,
    color="rgb(232, 143, 42)",
    icon="spell_shadow_shadowbolt.jpg",
    show=False,
)

boss.add_cast(
    spell_id=1289433,
    name="Shadow Vent",
    duration=1,
    color="rgb(140, 70, 200)",
    icon="ability_rogue_envelopingshadows.jpg",
    show=False,
)
