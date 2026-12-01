from __future__ import annotations

from typing import TYPE_CHECKING

from BaseClasses import Item, ItemClassification

from .location_data import ITEMS, POINTS

if TYPE_CHECKING:
    from . import InazumaElevenWorld

GAME_NAME = "Inazuma Eleven"

POINTS_ID_BASE = {"Motivation Points": 10_000, "Friendship Points": 20_000}
"""A points item's ID is its base + the amount it adds (game items use their own number, 1-1023)."""

# Keys checked by the locked doors of the map scripts, every time the door is used (research/decisions.md, C27, D26).
DOOR_KEYS = frozenset({"Baseball club key", "Tennis club key", "Athletics club key", "Cycling club key", "Dojo key",
                       "Swimming club key", "Gym key", "Gym storeroom key", "Tower hut key"})
USEFUL_KINDS = frozenset({"manual", "kit", "boots", "gloves", "bracelet", "pendant", "formation"})
FILLER_ITEM = "Mineral water"


def classification(name: str) -> ItemClassification:
    if name in DOOR_KEYS:
        return ItemClassification.progression
    if name in ITEMS and ITEMS[name][1] in USEFUL_KINDS:
        return ItemClassification.useful
    return ItemClassification.filler


ITEM_NAME_TO_ID: dict[str, int] = {
    **{name: number for name, (number, _) in ITEMS.items()},
    **{name: POINTS_ID_BASE[kind] + amount for name, (kind, amount) in POINTS.items()},
}

ITEM_NAME_GROUPS: dict[str, set[str]] = {"Keys": set(DOOR_KEYS)}
for _name, (_, _kind) in ITEMS.items():
    ITEM_NAME_GROUPS.setdefault(_kind.capitalize(), set()).add(_name)
ITEM_NAME_GROUPS["Points"] = set(POINTS)


class InazumaElevenItem(Item):
    game = GAME_NAME


def create_item(world: InazumaElevenWorld, name: str) -> InazumaElevenItem:
    return InazumaElevenItem(name, classification(name), ITEM_NAME_TO_ID[name], world.player)


def create_all_items(world: InazumaElevenWorld, contents: list[str]) -> None:
    """Put `contents` in the pool, topped up with filler to fill every location. When the added keys make it too long,
    heals give way to them, cheapest first."""
    contents = list(contents)
    slots = len(world.multiworld.get_unfilled_locations(world.player))
    heals = sorted((name for name in contents if name in ITEMS and ITEMS[name][1] == "heal"),
                   key=lambda name: ITEMS[name][0])
    while len(contents) > slots and heals:
        contents.remove(heals.pop(0))
    itempool = [world.create_item(name) for name in contents]
    missing = slots - len(itempool)
    itempool += [world.create_filler() for _ in range(missing)]
    world.multiworld.itempool += itempool
