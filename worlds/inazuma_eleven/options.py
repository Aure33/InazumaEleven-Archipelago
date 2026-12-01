from dataclasses import dataclass

from Options import PerGameCommonOptions, Range


class GoalChapter(Range):
    """
    The chapter whose end wins the game. Only the locations up to that chapter are included.
    10 is the whole story: win the Football Frontier final against Zeus and watch the credits.
    """

    display_name = "Goal Chapter"
    range_start = 1
    range_end = 10
    default = 10


@dataclass
class InazumaElevenOptions(PerGameCommonOptions):
    goal_chapter: GoalChapter
