"""Loaders for Actor (Player / Boss) data from WarcraftLogs."""

from __future__ import annotations

# IMPORT STANDARD LIBRARIES
import typing

# IMPORT LOCAL LIBRARIES
from lorgs.models.wow_spell import build_spell_query

from .actor_loader import ActorLoader


if typing.TYPE_CHECKING:
    from lorgs.clients import wcl
    from lorgs.models.game_data import GameData
    from lorgs.models.warcraftlogs_player import Player
    from lorgs.models.wow_actor import WowActor


def _combine_queries(*queries: str, op: str = "or") -> str:
    """Combine multiple queries.

    Essentially just wraps them in parentheses and joins
    them with the given operator.

    Example:
        >>> _combine_queries("foo", "bar", "baz", op="and")
        "((foo) and (bar) and (baz))"

        >>> _combine_queries("foo", "bar", "baz", op="or")
        "((foo) or (bar) or (baz))"

    """
    queries: list[str] = list(queries)
    queries = [q for q in queries if q]
    queries = [f"({q})" for q in queries]
    queries_combined = f" {op} ".join(queries)
    return f"({queries_combined})"


class PlayerLoader(ActorLoader):
    """Loader for Player actors with player-specific filtering."""

    actor: Player

    def __init__(self, actor: Player, game_data: GameData, actor_type: WowActor | None = None) -> None:
        super().__init__(actor, game_data, actor_type)

    ############################################################################
    #
    # Query
    #
    ############################################################################

    def get_sub_query(self) -> str:
        actor_type = self.actor_type

        casts_query = build_spell_query(*actor_type.all_spells)
        if casts_query and self.actor.name:
            casts_query = f"source.name='{self.actor.name}' and ({casts_query})"

        auras_query = build_spell_query(*actor_type.all_buffs, *actor_type.all_debuffs)
        if auras_query and self.actor.name:
            auras_query = f"target.name='{self.actor.name}' and ({auras_query})"

        events_query = build_spell_query(*actor_type.all_events)
        if events_query and self.actor.name:
            events_query = f"source.name='{self.actor.name}' and ({events_query})"

        resurrection_query = ""
        if self.actor.resurrects and self.actor.name:
            resurrection_query = f"target.name='{self.actor.name}' and type='resurrect'"

        return _combine_queries(casts_query, auras_query, events_query, resurrection_query)

    def extra_report_fields(self) -> str:
        """The fight's talents, on the cast query. One ranked player means one copy of this.

        Skipped when the Game Version has no talents, or the player has them already
        (User Report fights get them from the Summary table).
        """
        fight = self.actor.fight
        if fight is None or self.actor.talents:
            return ""
        game_version = self.game_data.game_version
        if game_version and not game_version.has_talents:
            return ""
        return f"combatant: events(fightIDs: [{fight.fight_id}], dataType: CombatantInfo, limit: 40) {{ data }}"

    ############################################################################
    #
    # Process
    #
    ############################################################################

    def _set_source_id_from_events(self, events: list[wcl.ReportEvent]) -> None:
        """Set the Source ID from the cast data.

        In some cases (eg.: data pulled from spec rankings) we don't know the source ID upfront..
        but we can fill that gap here
        """
        if self.actor.source_id > 0:
            return
        for event in events:
            if event.type == "cast":
                self.actor.source_id = event.sourceID
            if self.actor.source_id > 0:
                return

    def process_events(self, events: list[wcl.ReportEvent]) -> list[wcl.ReportEvent]:
        """Hook to preprocess the entire list of  Cast/Events.

        Args:
            events (list[wcl.ReportEvent]): The list of Events to be processed

        Returns:
            events (list[wcl.ReportEvent]): The processed list of Events

        """
        self._set_source_id_from_events(events)
        return super().process_events(events)

    def process_query_result(self, query: wcl.Query) -> None:
        super().process_query_result(query)
        if self.actor.source_id <= 0:
            return
        for row in query.report.combatant:
            if row.sourceID != self.actor.source_id or not row.talentTree:
                continue
            self.actor.talents = {node.id: node.rank for node in row.talentTree}
            return

    def process_event(self, event: wcl.ReportEvent) -> wcl.ReportEvent:
        spell_id = event.abilityGameID

        # special case: Ankh
        if spell_id == 21169:  # ruff: ignore[magic-value-comparison]
            event.type = "resurrect"

        if event.type == "resurrect":
            self._process_resurrect(event)
            event.abilityGameID = -1

        return super().process_event(event)

    def _process_resurrect(self, event: wcl.ReportEvent) -> None:
        data: dict[str, typing.Any] = {}
        if self.actor.fight:
            data["ts"] = self.actor.fight.to_fight_time(event.timestamp)
        else:
            data["ts"] = event.timestamp

        spell_id = event.abilityGameID
        spell = self.game_data.get_spell(spell_id)
        if spell:
            data["spell_name"] = spell.name
            data["spell_icon"] = spell.icon

        # new list so that pydantic's "exclude unset" doesn't exclude it.
        if not self.actor.resurrects:
            self.actor.resurrects = []

        # Look for the Source ID
        source_id = event.sourceID
        if self.actor.fight and self.actor.fight.report:
            source_player = self.actor.fight.get_player(source_id=source_id)
            if source_player:
                data["source_name"] = source_player.name
                data["source_class"] = source_player.class_slug

        self.actor.resurrects.append(data)
