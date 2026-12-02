from dataclasses import dataclass

from Options import PerGameCommonOptions, Range, Toggle


class GoalChapter(Range):
    """
    The chapter whose end wins the game. Only the locations up to that chapter are included.
    10 is the whole story: win the Football Frontier final against Zeus and watch the credits.
    """

    display_name = "Goal Chapter"
    range_start = 1
    range_end = 10
    default = 10


class StoryTechniques(Toggle):
    """
    Experimental. The six techniques the story teaches (Axel Blaze's Fire Tornado, Mark Evans' Majin The Hand...) are
    items: when the story teaches one, it is taken back until you receive it. The story goes on without them.
    """

    display_name = "Story Techniques"


@dataclass
class InazumaElevenOptions(PerGameCommonOptions):
    goal_chapter: GoalChapter
    story_techniques: StoryTechniques
