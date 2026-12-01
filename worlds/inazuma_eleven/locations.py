from __future__ import annotations

from typing import TYPE_CHECKING, NamedTuple

from BaseClasses import Location, LocationProgressType

from .items import GAME_NAME, InazumaElevenItem
from .location_data import CHESTS, STORY_MILESTONES, ChestData
from .regions import chapter_region

if TYPE_CHECKING:
    from . import InazumaElevenWorld

CHEST_ID_BASE = 1_000
"""A chest's location ID is CHEST_ID_BASE + its chest number (its bit in the opened-chest table)."""
MILESTONE_ID_BASE = 3_000
"""A story milestone's location ID is MILESTONE_ID_BASE + its number (101-255)."""
MATCH_ID_BASE = 5_000


class StoryStep(NamedTuple):
    chapter: int
    story_flag: int
    """The step is done once StoryFlag reaches this value (research/story_flow.md)."""


# Story matches, won once StoryFlag reaches the value set after the win (played in research/9, research/story_flow.md).
# Names use the official English team names of the EU ROM.
STORY_MATCHES: dict[str, tuple[int, StoryStep]] = {
    # Mini-match on the way to the pitch (games.dat 27): the story goes on with 1024.
    "Rugby Club Challenge": (1, StoryStep(1, 1024)),
    # Practice match against the senior Football Club (games.dat 31 and 32), then 1110.
    "Football Club Practice Match": (2, StoryStep(1, 1110)),
    # Sumo Club challenge (games.dat 20): won -> 1130, lost -> 1127 (script 92011500).
    "Sumo Club Challenge": (3, StoryStep(1, 1130)),
    # Practice match against Royal Academy (games.dat 15 then 1, with Axel); it ends with 1140.
    "Royal Academy Practice Match": (4, StoryStep(1, 1140)),
}

# StoryFlag at the start of each chapter: reaching the next one clears a chapter (states chNN_01_debut, issue #9).
CHAPTER_START_FLAGS = {1: 1000, 2: 2000, 3: 3000, 4: 4000, 5: 5000, 6: 6000, 7: 7000, 8: 8000, 9: 9000, 10: 10000}
LAST_CHAPTER = 10

MILESTONE_CHAPTERS = {
    # Chapter in which the counter reached each milestone in the research playthrough (113 states, issue #11).
    101: 2, 105: 2, 110: 3, 115: 3, 120: 3, 125: 3, 130: 4, 135: 4, 145: 4, 150: 4, 155: 5, 160: 5, 165: 5, 170: 5,
    175: 6, 180: 6, 185: 6, 140: 4, 190: 6, 195: 6, 200: 7, 205: 7, 210: 7, 215: 7, 220: 8, 225: 8, 230: 8, 235: 9,
    240: 9, 245: 10, 250: 10, 251: 10, 255: 10,
}

LOCATION_NAME_TO_ID: dict[str, int] = {
    **{data.name: CHEST_ID_BASE + data.number for data in CHESTS},
    **{title: MILESTONE_ID_BASE + number for number, title in STORY_MILESTONES},
    **{name: MATCH_ID_BASE + index for name, (index, _) in STORY_MATCHES.items()},
}

LOCATION_NAME_GROUPS: dict[str, set[str]] = {"Story Matches": set(STORY_MATCHES),
                                            "Milestones": {title for _, title in STORY_MILESTONES}}
for _data in CHESTS:
    LOCATION_NAME_GROUPS.setdefault(_data.area, set()).add(_data.name)

GOAL_EVENT = "Goal"
VICTORY = "Victory"


class InazumaElevenLocation(Location):
    game = GAME_NAME


def included_chests(world: InazumaElevenWorld) -> list[ChestData]:
    return [data for data in CHESTS if data.chapter <= world.options.goal_chapter]


def included_milestones(world: InazumaElevenWorld) -> list[tuple[int, str]]:
    """Story milestones before the goal (the last one, 255, is the end of the game: it is the goal there)."""
    goal = world.options.goal_chapter.value
    return [(number, title) for number, title in STORY_MILESTONES
            if MILESTONE_CHAPTERS[number] <= goal and number != 255]


def included_matches(world: InazumaElevenWorld) -> dict[str, StoryStep]:
    return {name: step for name, (_, step) in STORY_MATCHES.items() if step.chapter <= world.options.goal_chapter}


def goal_story_flag(goal_chapter: int) -> int:
    """StoryFlag value that ends the goal chapter (the start of the next one). The whole story ends with milestone 255
    instead (research/decisions.md, D30), sent as goal_milestone."""
    return CHAPTER_START_FLAGS.get(goal_chapter + 1, 0)


def original_contents(world: InazumaElevenWorld) -> list[str]:
    """Items of the included chests in the original game, plus each door key that an included chest needs and that no
    included chest holds (some keys are given by people, or by nothing at all): they make up the item pool."""
    chests = included_chests(world)
    contents = [data.item for data in chests]
    needed = {key for data in chests for key in data.keys}
    contents += sorted(needed - set(contents))
    return contents


def create_all_locations(world: InazumaElevenWorld) -> None:
    for data in included_chests(world):
        region = world.get_region(chapter_region(data.chapter))
        location = InazumaElevenLocation(world.player, data.name, LOCATION_NAME_TO_ID[data.name], region)
        if not data.revisit:  # a place only the story visits: one chance, so never anything important
            location.progress_type = LocationProgressType.EXCLUDED
        region.locations.append(location)
    for number, title in included_milestones(world):
        world.get_region(chapter_region(MILESTONE_CHAPTERS[number])).add_locations(
            {title: LOCATION_NAME_TO_ID[title]}, InazumaElevenLocation)
    for name, step in included_matches(world).items():
        world.get_region(chapter_region(step.chapter)).add_locations({name: LOCATION_NAME_TO_ID[name]},
                                                                     InazumaElevenLocation)
    world.get_region(chapter_region(world.options.goal_chapter.value)).add_event(
        GOAL_EVENT, VICTORY, location_type=InazumaElevenLocation, item_type=InazumaElevenItem)

