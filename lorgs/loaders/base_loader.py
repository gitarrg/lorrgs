"""Base class for all loaders."""

from __future__ import annotations

# IMPORT STANDARD LIBRARIES
import abc
import typing

# IMPORT LOCAL LIBRARIES
from lorgs.clients import wcl
from lorgs.clients.wcl import WarcraftlogsClient


if typing.TYPE_CHECKING:
    from lorgs.models.game_data import GameData


def _root_field(query: str) -> str:
    """The first identifier in a query: `reportData`, `worldData`, or whatever the loader wrote."""
    parts = query.split(maxsplit=1)
    if not parts:
        raise ValueError("query has no root field")
    return parts[0]


class BaseLoader:
    """Base class for all loaders."""

    def __init__(self, game_data: GameData) -> None:
        self.game_data = game_data

    @abc.abstractmethod
    def get_query(self) -> str:
        """Get the query for the loader."""

    @abc.abstractmethod
    def process_query_result(self, query: wcl.Query) -> None:
        """Process the query result, parsed into the root `wcl.Query`."""

    def needs_load(self) -> bool:  # ruff: ignore[no-self-use]
        """Check if the data needs to be loaded."""
        return True

    async def load(self, client: WarcraftlogsClient | None = None) -> None:
        """Load the data."""
        query = self.get_query()
        if not query:
            return

        if not client:
            client = WarcraftlogsClient.get_instance()

        result = await client.query(query)
        if not result:
            return

        self.process_query_result(wcl.Query.model_validate(result))

    @classmethod
    async def load_many(cls, *loaders: BaseLoader, client: WarcraftlogsClient | None = None) -> None:
        """Load every loader in one Warcraft Logs query.

        Each loader's `get_query()` is sent as `l0:`, `l1:`, and so on. The response
        slice comes back under that alias and is wrapped under the query's own root
        field before `process_query_result`.
        """
        if not loaders:
            return

        if not client:
            client = WarcraftlogsClient.get_instance()

        queries = [loader.get_query() for loader in loaders]
        document = " ".join(f"l{index}: {query}" for index, query in enumerate(queries))
        result = await client.query(document)
        if not result:
            return

        for index, loader in enumerate(loaders):
            root_field = _root_field(queries[index])
            wrapped = {root_field: result[f"l{index}"]}
            loader.process_query_result(wcl.Query.model_validate(wrapped))
