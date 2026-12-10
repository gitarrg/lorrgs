import sys
import unittest

import pytest
from lorgs.models import warcraftlogs_player
from lorgs.loaders.player_loader import PlayerLoader
from lorgs.models.warcraftlogs_player import Player
from lorgs.models.game_data import GameData
from lorgs.models.wow_spec import WowSpec

from lorgs.clients import wcl

from test import helpers
from test.test_models.test_warcraftlogs_fight import FIGHT_START, _fight, _fight_in_report


class TestPlayer(unittest.TestCase):
    def setUp(self):
        self.player = warcraftlogs_player.Player()
        self.loader = PlayerLoader(self.player, helpers.game_data_with())

    def test__set_source_id_from_events(self) -> None:
        events = [
            wcl.ReportEvent(type="something else", sourceID=2),
            wcl.ReportEvent(type="cast", sourceID=4),
            wcl.ReportEvent(type="cast", sourceID=8),
        ]

        self.player.source_id = -2
        self.loader._set_source_id_from_events(events)
        assert self.player.source_id == 4


def test_deaths_are_fight_relative() -> None:
    player = Player(source_id=7, name="Fallen")
    player.fight = _fight_in_report()

    player.process_death_events([
        wcl.DeathEvent(
            id=7,
            name="Fallen",
            type="Druid",
            deathTime=25_000,
            ability={"name": "Smash", "abilityIcon": "smash.jpg"},
        ),
    ])

    assert player.deaths == [{"ts": 4_000, "spell_name": "Smash", "spell_icon": "smash.jpg"}]


def test_deaths_raise_when_the_fight_has_no_report() -> None:
    player = Player(source_id=7, name="Fallen")
    player.fight = _fight(start_time=FIGHT_START)

    with pytest.raises(ValueError, match="Missing Parent Report"):
        player.process_death_events([
            wcl.DeathEvent(
                id=7,
                name="Fallen",
                type="Druid",
                deathTime=25_000,
                ability={"name": "Smash", "abilityIcon": "smash.jpg"},
            ),
        ])

    assert player.deaths == []


def _resurrect_query() -> wcl.Query:
    return helpers.events_query(
        [
            {
                "timestamp": 25_000,
                "type": "resurrect",
                "sourceID": 3,
                "targetID": 10,
                "abilityGameID": 20484,
            }
        ],
    )


def test_resurrections_are_fight_relative(spec: WowSpec, game_data: GameData) -> None:
    player = Player(source_id=10, name="Caster", spec_slug=spec.full_name_slug)
    player.fight = _fight_in_report()

    PlayerLoader(player, game_data).process_query_result(_resurrect_query())

    assert player.resurrects[0]["ts"] == 4_000


def test_resurrections_raise_when_the_fight_has_no_report(game_data: GameData) -> None:
    player = Player(source_id=10, name="Caster")
    player.fight = _fight(start_time=FIGHT_START)

    with pytest.raises(ValueError, match="Missing Parent Report"):
        PlayerLoader(player, game_data).process_query_result(_resurrect_query())

    assert player.resurrects == []


@pytest.mark.parametrize("has_talents", [True, False])
def test_combatant_info_only_for_game_versions_with_talents(has_talents: bool) -> None:
    game_data = helpers.game_data_with()
    helpers.game_version_with(game_data, has_talents=has_talents)
    player = Player(source_id=10, name="Caster")
    player.fight = _fight_in_report()

    fields = PlayerLoader(player, game_data).extra_report_fields()

    assert ("dataType: CombatantInfo" in fields) is has_talents


def test_no_combatant_info_when_talents_are_known() -> None:
    """User Report fights get talents from the Summary table already."""
    player = Player(source_id=10, name="Caster", talents={100: 1})
    player.fight = _fight_in_report()

    assert PlayerLoader(player, helpers.game_data_with()).extra_report_fields() == ""


if __name__ == "__main__":
    pytest.main(sys.argv)
