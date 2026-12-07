"""Option progressive_chapters: the next chapter waits for one more Progressive Chapter item (research/decisions.md,
C72 and D55).

Each chapter ends with a scene that starts the next one, which then hands control back with a "go there" objective.
At that quiet moment the client writes StoryFlag - 1, a value no script reads: nothing happens at the objective until
the client writes the value back. The story is never rewound once past the quiet value.
"""
from __future__ import annotations

LAST_LOCKED_CHAPTER = 10
"""Chapters 2 to 10 wait for an item. What comes after the end of the story needs nothing more."""
QUIET_FLAGS = {2: 2010, 3: 3010, 4: 4020, 5: 5010, 6: 6025, 7: 7020, 8: 8010, 9: 9020, 10: 10020}
"""Chapter -> StoryFlag at its first quiet moment (research/ram_map.md)."""
GYM_MAPS = ("mr01i19", "mr01i30", "mr01i31")
"""The gym and its storeroom, closed during the whole of chapter 3 (research/decisions.md, C73)."""


def waits_after(chapter: int, last_chapter: int) -> bool:
    """Can the story be held at the start of a chapter later than `chapter`?"""
    return chapter < min(last_chapter, LAST_LOCKED_CHAPTER)


def items_needed(chapter: int) -> int:
    """Progressive Chapter items needed to play chapter `chapter`."""
    return min(chapter, LAST_LOCKED_CHAPTER) - 1


def held_flag(chapter: int) -> int:
    """StoryFlag of a story held at the start of `chapter`."""
    return QUIET_FLAGS[chapter] - 1


def story_flag_to_write(story_flag: int, received: int, last_chapter: int) -> tuple[int, int, bool] | None:
    """(new StoryFlag, chapter, now locked) when a story with `received` items has to be held or released, else None.
    `last_chapter` is the chapter whose end is the goal: nothing later is locked."""
    for chapter, quiet in QUIET_FLAGS.items():
        if story_flag == quiet and chapter <= last_chapter and received < items_needed(chapter):
            return held_flag(chapter), chapter, True
        if story_flag == held_flag(chapter) and received >= items_needed(chapter):
            return quiet, chapter, False
    return None


def reachable_chapter(chapter: int, received: int) -> int:
    """The chapter of the story as the logic sees it: not beyond what the items received open."""
    return chapter if chapter > LAST_LOCKED_CHAPTER else min(chapter, received + 1)
