"""RaidZone and Bosses for Barrow Deeps (WoW Forever).

Ids are the Warcraft Logs ones (expansion 3001 "Forever"): `{worldData{zone(id:3003){encounters{id name}}}}`.
Boss order as Warcraft Logs lists them. The game files have no encounters for map 3052 yet,
so boss icons are Raider.IO's (`lorrgs_assets/images/bosses/`), which the frontend loads when a boss has no `icon`.

Rankings:
    https://forever.warcraftlogs.com/zone/rankings/3003
"""

# IMPORT LOCAL LIBRARIES
from lorgs.models.difficulty import RaidDifficulty
from lorgs.models.raid_zone import RaidZone

from .amethrax import AMETHRAX
from .chillhowl import CHILLHOWL
from .dellynar_songwood import DELLYNAR_SONGWOOD
from .elder_tangleclaw import ELDER_TANGLECLAW
from .khalith_the_dreadspinner import KHALITH_THE_DREADSPINNER
from .ravus_and_darlissa import RAVUS_AND_DARLISSA
from .sonya_darkhollow import SONYA_DARKHOLLOW
from .well_of_sorrow import WELL_OF_SORROW


BARROW_DEEPS = RaidZone(
    id=3003,
    name="Barrow Deeps",
    icon="achievement_dungeon_vaultofthewardens.jpg",
    difficulty=RaidDifficulty.NORMAL,
    bosses=[
        KHALITH_THE_DREADSPINNER,
        ELDER_TANGLECLAW,
        CHILLHOWL,
        WELL_OF_SORROW,
        RAVUS_AND_DARLISSA,
        DELLYNAR_SONGWOOD,
        AMETHRAX,
        SONYA_DARKHOLLOW,
    ],
)
