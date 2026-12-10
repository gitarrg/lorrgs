"""WoW Forever: the raids Warcraft Logs ranks so far (Onyxia, Hyjal Summit, Barrow Deeps).

The other Classic raids join once Warcraft Logs has zone and encounter ids for them.
"""

# IMPORT LOCAL LIBRARIES
from lorgs.data.expansions.classic import (
    ONYXIAS_LAIR,
)
from lorgs.data.expansions.forever import (
    BARROW_DEEPS,
    HYJAL_SUMMIT,
)
from lorgs.data.forever.consumables import MAJOR_FRENZY_POTION
from lorgs.data.forever.dungeons import ALL_DUNGEONS
from lorgs.models.season import Season


FOREVER_SEASON = Season(
    name="WoW Forever",
    slug="forever",
    ilvl=0,
    raids=[
        ONYXIAS_LAIR,
        HYJAL_SUMMIT,
        BARROW_DEEPS,
    ],
    dungeons=ALL_DUNGEONS,
    consumables=[MAJOR_FRENZY_POTION],
)
