"""Story techniques (option story_techniques): the techniques the story itself teaches become items.

A player's learned techniques are 4 u16 slots of his record in memory (ram.PLAYER_RECORDS, +0x98); the story writes a
technique there with the game's "learn" routine (research/decisions.md, C55). With the option on, the client takes a
story technique back when the story teaches it and the item has not been received, and writes it once the item comes.
"""
from typing import NamedTuple


class StoryTechnique(NamedTuple):
    player: str
    unit: int
    """Player number in unitbase.dat, also at +0x42 of his record in memory."""
    technique: str
    code: int
    """Technique number (command.dat), the value written in a slot."""
    chapter: int
    story_flags: tuple[int, int]
    """StoryFlag range in which the story teaches it: only there is the technique taken back, so that the same technique
    learned later from a manual is never removed."""

    @property
    def item_name(self) -> str:
        return f"{self.player} - {self.technique}"


# The techniques of unitstat.dat with learning level 100 (taught by an event, not by levels) that the story teaches, with
# the last research state without them and the first with them (research/decisions.md, C55).
STORY_TECHNIQUES = (
    StoryTechnique("Kevin Dragonfly", 11, "Dragon Crash", 141, 2, (2110, 3010)),
    StoryTechnique("Axel Blaze", 10, "Fire Tornado", 143, 2, (2110, 3010)),  # at the Occult match kick-off
    StoryTechnique("Axel Blaze", 10, "Inazuma Drop", 140, 3, (3125, 3140)),
    StoryTechnique("Mark Evans", 1, "Majin The Hand", 182, 7, (7130, 7130)),
    StoryTechnique("Nathan Swift", 2, "Fire Rooster", 206, 7, (7220, 7235)),
    StoryTechnique("Mark Evans", 1, "Triple Defence", 169, 9, (9130, 9165)),
)
TECHNIQUE_ID_BASE = 30_000
"""A story technique's item ID is TECHNIQUE_ID_BASE + its technique number."""
