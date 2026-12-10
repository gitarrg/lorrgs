"""Consumables of WoW Forever."""

from lorgs.models.wow_potion import WowPotion


MAJOR_FRENZY_POTION = WowPotion(
    spell_id=1251940,
    cooldown=120,
    duration=30,
    color="hsl(0, 70%, 55%)",
    name="Major Frenzy Potion",
    icon="inv_potione_6.jpg",
    item=250943,
    roles=["tank", "mdps", "rdps"],  # rdps for Hunters
)
"""Increases Attack Power for 30 sec."""
