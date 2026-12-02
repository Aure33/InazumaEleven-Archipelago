from __future__ import annotations

from itertools import pairwise
from typing import TYPE_CHECKING

from BaseClasses import Region

from .options import POST_GAME_CHAPTER

if TYPE_CHECKING:
    from . import InazumaElevenWorld

MENU = "Menu"


def chapter_region(chapter: int) -> str:
    return "After the End" if chapter == POST_GAME_CHAPTER else f"Chapter {chapter}"


def create_and_connect_regions(world: InazumaElevenWorld) -> None:
    # The story is a straight line of chapters and the places seen stay open afterwards (the town map keeps them), so
    # each chapter region holds what opens in that chapter. Nothing in the game stops the story for a missing item
    # yet: the chapters are not locked (research/faisabilite.md, section 4).
    goal = world.options.last_chapter()
    menu = Region(MENU, world.player, world.multiworld)
    chapters = [Region(chapter_region(chapter), world.player, world.multiworld) for chapter in range(1, goal + 1)]
    world.multiworld.regions += [menu, *chapters]
    menu.connect(chapters[0])
    for previous, chapter in pairwise(chapters):
        previous.connect(chapter)
