from dataclasses import dataclass

from Options import PerGameCommonOptions, Range


class GoalChapter(Range):
    """
    The chapter whose end wins the game. Only the locations up to that chapter are included.
    This first version holds chapter 1 only: beat Royal Academy's practice match to win.
    """

    display_name = "Goal Chapter"
    range_start = 1
    range_end = 1
    default = 1


@dataclass
class InazumaElevenOptions(PerGameCommonOptions):
    goal_chapter: GoalChapter
