from __future__ import annotations

from typing import TYPE_CHECKING

from rule_builder.rules import Has

from .chapters import items_needed
from .items import PROGRESSIVE_CHAPTER
from .locations import VICTORY, included_chests
from .regions import chapter_region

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
    if world.options.progressive_chapters:
        # Chapter n (and what comes after the end) waits for its Progressive Chapter items (chapters.py).
        for chapter in range(2, world.options.last_chapter() + 1):
            entrance = world.get_entrance(f"{chapter_region(chapter - 1)} -> {chapter_region(chapter)}")
            world.set_rule(entrance, Has(PROGRESSIVE_CHAPTER, items_needed(chapter)))
    world.set_completion_rule(Has(VICTORY))
