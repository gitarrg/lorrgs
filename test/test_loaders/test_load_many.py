"""`BaseLoader.load_many` asks Warcraft Logs once and hands each loader its own root."""

import asyncio

from lorgs.loaders.base_loader import BaseLoader


class _QueryLoader(BaseLoader):
    def __init__(self, query: str) -> None:
        super().__init__(None)  # ty: ignore[invalid-argument-type]
        self.query = query
        self.seen: object = None

    def get_query(self) -> str:
        return self.query

    def process_query_result(self, query: object) -> None:
        self.seen = query


class _Client:
    def __init__(self, result: dict[str, object]) -> None:
        self.result = result
        self.queries: list[str] = []

    async def query(self, query: str) -> dict[str, object]:
        self.queries.append(query)
        return self.result


def test_load_many_sends_one_query_and_returns_each_root() -> None:
    """A report query and a world query come back under the names they were written with."""
    report = _QueryLoader('reportData { report(code: "ABC") { code } }')
    world = _QueryLoader("\nworldData { encounter(id: 1) { id } }")
    client = _Client(
        {
            "l0": {"report": {"code": "ABC"}},
            "l1": {"encounter": {"id": 7}},
        },
    )

    asyncio.run(BaseLoader.load_many(report, world, client=client))

    assert len(client.queries) == 1
    assert client.queries[0].startswith("l0: reportData")
    assert "l1:" in client.queries[0]
    assert "worldData" in client.queries[0]
    assert report.seen.report.code == "ABC"  # ty: ignore[unresolved-attribute]
    assert world.seen.world_data.encounter.id == 7  # ty: ignore[unresolved-attribute]
