from __future__ import annotations

from typing import TYPE_CHECKING

from rule_builder.rules import Has

from .locations import VICTORY, included_chests

if TYPE_CHECKING:
    from . import InazumaElevenWorld


def set_all_rules(world: InazumaElevenWorld) -> None:
    # A chest behind locked doors needs every key on the way: the doors check the key in the bag each time
    # (research/decisions.md, C27).
    for data in included_chests(world):
        if data.keys:
            rule = Has(data.keys[0])
            for key in data.keys[1:]:
                rule = rule & Has(key)
            world.set_rule(world.get_location(data.name), rule)
    world.set_completion_rule(Has(VICTORY))
