"""RaidZone and Bosses for Hyjal Summit (WoW Forever).

Ids are the Warcraft Logs ones (expansion 3001 "Forever"): `{worldData{zone(id:3002){encounters{id name}}}}`.
Boss order as Warcraft Logs lists them. The game files have no encounters for map 2981 yet,
so boss icons are Raider.IO's (`lorrgs_assets/images/bosses/`), which the frontend loads when a boss has no `icon`.

Rankings:
    https://forever.warcraftlogs.com/zone/rankings/3002
"""

# IMPORT LOCAL LIBRARIES
from lorgs.models.difficulty import RaidDifficulty
from lorgs.models.raid_zone import RaidZone

from .anara_chillwind import ANARA_CHILLWIND
from .ancient_of_decay import ANCIENT_OF_DECAY
from .bandalar_summit_guardian import BANDALAR_SUMMIT_GUARDIAN
from .council_of_thorns import COUNCIL_OF_THORNS
from .elder_minderel import ELDER_MINDEREL
from .gharalis_the_abyssal import GHARALIS_THE_ABYSSAL
from .kathris_the_haunted import KATHRIS_THE_HAUNTED
from .nythus_the_dreambound import NYTHUS_THE_DREAMBOUND
from .old_gloomlurker import OLD_GLOOMLURKER
from .sylvestris_dusksong import SYLVESTRIS_DUSKSONG
from .the_wild_king import THE_WILD_KING
from .time_lost_battalion import TIME_LOST_BATTALION
from .tracker_stillwind import TRACKER_STILLWIND


HYJAL_SUMMIT = RaidZone(
    id=3002,
    name="Hyjal Summit",
    icon="achievement_zone_mount-hyjal.jpg",
    difficulty=RaidDifficulty.NORMAL,
    bosses=[
        BANDALAR_SUMMIT_GUARDIAN,
        OLD_GLOOMLURKER,
        GHARALIS_THE_ABYSSAL,
        KATHRIS_THE_HAUNTED,
        ANARA_CHILLWIND,
        ELDER_MINDEREL,
        TRACKER_STILLWIND,
        ANCIENT_OF_DECAY,
        SYLVESTRIS_DUSKSONG,
        COUNCIL_OF_THORNS,
        NYTHUS_THE_DREAMBOUND,
        TIME_LOST_BATTALION,
        THE_WILD_KING,
    ],
)
