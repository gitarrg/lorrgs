"""Forever's raid bosses use their Raider.IO image from `lorrgs_assets/images/bosses/`."""

from __future__ import annotations

import pathlib

import pytest

from lorgs.data import FOREVER


BOSSES_FOLDER = pathlib.Path(__file__).parents[2] / "lorrgs_assets" / "images" / "bosses"
BOSSES = [(zone, boss) for zone in FOREVER.data.zones for boss in zone.bosses]


@pytest.mark.parametrize(("zone", "boss"), BOSSES, ids=[boss.full_name_slug for _, boss in BOSSES])
def test_boss_uses_its_local_image(zone, boss) -> None:
    # the frontend only loads `images/bosses/<zone>/<boss>.jpg` when a boss has no `icon`
    assert boss.icon == ""
    assert (BOSSES_FOLDER / zone.name_slug / f"{boss.full_name_slug}.jpg").is_file()
