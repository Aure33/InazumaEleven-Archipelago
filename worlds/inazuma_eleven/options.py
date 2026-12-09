from dataclasses import dataclass

from Options import Choice, DeathLink, DefaultOnToggle, PerGameCommonOptions, Range, Toggle

ROYAL_ACADEMY_CHAPTER = 6
"""The Football Frontier regional final against Royal Academy ends chapter 6."""
ZEUS_CHAPTER = 10
"""The Football Frontier final against Zeus ends the story (chapter 10)."""
POST_GAME_CHAPTER = 11
"""What comes after the end of the story, counted as an 11th chapter (goal inazuma_08)."""


class Goal(Choice):
    """
    chapter: the end of the chapter chosen in Goal Chapter wins the game.
    royal_academy: win the Football Frontier regional final against Royal Academy (the end of chapter 6).
    zeus: win the Football Frontier final against Zeus and watch the credits (the whole story).
    inazuma_08: after the end of the story, beat Inazuma 08 at the end of the governor's Top Matches route (talk to him
    in his office, 2nd floor of the main building). The eight teams before it on the route are locations; two of them
    must be beaten with a team of a single element (all Air players, then all Fire players): recruit enough first.
    fallen_zeus: the same route's other branch, ending with Ultra Zeus (Fallen Zeus in English, last team of the top
    branch): two of its teams need a team of a single element too (all Earth players, then all Wood players).
    both: both branches, the goal is reached once Inazuma 08 and Ultra Zeus are beaten (all four elements needed).
    Only the locations you can do before the goal are included (Goal Chapter is only used by chapter).
    """

    display_name = "Goal"
    option_chapter = 0
    option_royal_academy = 1
    option_zeus = 2
    option_inazuma_08 = 3
    option_fallen_zeus = 4
    option_both = 5
    default = 0


class GoalChapter(Range):
    """
    The chapter whose end wins the game, when Goal is "chapter". Only the locations up to that chapter are included.
    10 is the whole story: win the Football Frontier final against Zeus and watch the credits.
    """

    display_name = "Goal Chapter"
    range_start = 1
    range_end = 10
    default = 10


class ProgressiveChapters(DefaultOnToggle):
    """
    Each new chapter waits for one more Progressive Chapter item (9 for the whole story). The chapter opens and gives
    you its first objective, but nothing happens there until you have the item: then go back to the objective (leave
    the place first if you are already there). Your locked doors' keys are not the only thing to look for any more.
    Off: the story is never held back.
    """

    display_name = "Progressive Chapters"


class FriendlyMatches(Toggle):
    """
    Winning a friendly match against each team of Silvia's first competition route sends a check (Occult, Wild,
    Brainwashing, Otaku, Royal Academy, Shuriken, Farm, Kirkwood). With the goal inazuma_08, also Fallen Zeus and the
    teams of the other branch of the governor's route. Talk to Silvia in the club room: a team joins the
    route once the story has beaten it, from chapter 3 on; only those you can play before the goal are included.
    """

    display_name = "Friendly Matches"


class FriendlyMatchGrades(Choice):
    """
    Only with Friendly Matches. More checks for winning a friendly match well, against each team (the governor's route
    too with the goal inazuma_08): rank A is a win by 3
    goals or more, rank S by 5 goals or more (a rank S sends the rank A check too, and the game keeps your best rank).
    off: no rank checks. a: rank A. a_and_s: rank A and rank S; nothing needed to go on is placed behind a rank S.
    """

    display_name = "Friendly Match Grades"
    option_off = 0
    option_a = 1
    option_a_and_s = 2
    default = 0


class ChallengeWins(Range):
    """
    Winning challenges (the mini-matches against club teams met at random while walking around, from chapter 2 on)
    sends checks at 1, 3, 5, 10, 15, 20, 25, 30, 40 and 50 wins. This sets how many of these tiers are locations: 0
    for none, 10 for all of them (up to 50 wins). Story mini-matches do not count (if you lose one the story lets you
    skip, such as the Love Allers one, it costs one challenge more).
    """

    display_name = "Challenge Wins"
    range_start = 0
    range_end = 10
    default = 0


class Recruits(Range):
    """
    Recruiting players sends checks at 1, 2, 3, 5, 8, 10, 15, 20, 25 and 30 players recruited. Ask Celia in the club
    room (from chapter 2 on) to search for a player, walk around until she calls back, choose the player (paid in
    Friendship Points), then find him and win his challenge. This sets how many of these tiers are locations: 0 for
    none, 10 for all of them (up to 30 players). Only players beyond the story team count (the guests of the
    first rugby mini-match do not).
    """

    display_name = "Recruits"
    range_start = 0
    range_end = 10
    default = 0


class SpecialRecruits(Toggle):
    """
    The seven players of the milestones screen who join outside the story are locations: Paul Peabody (ask him 27
    times, from chapter 1 on), Shaun Staid, Boe Tyer, Char Shumaker, Jen Quibble and Scout Messenger (Celia's search;
    they need a team level of 16, 21 or 26) and Erik Eagle (late in chapter 10, at the hospital with Bobby Shearer in
    your party).
    """

    display_name = "Special Recruits"


class ShopChecks(Range):
    """
    The first purchase of a shop good sends a check, and the shop shows what you will get instead of the good's name:
    this sets how many goods of each shop are checks, cheapest first (0 for none, 8 at most). Six shops: the school
    shop, the two sports shops, the two stores and the sweet shop. Prices stay the same; once bought, the good is sold
    as usual. Nothing needed to go on is placed in a shop.
    """

    display_name = "Shop Checks"
    range_start = 0
    range_end = 8
    default = 0


class ExpMultiplier(Choice):
    """
    Multiplies the experience your players get from matches and challenges: x1 (the game as it is), x1_25, x1_5, x2,
    x3, x4 or x5. Parts of a point are lost (x1_25 on 9 points gives 11). The end of match screen may still show the
    normal amount.
    """

    display_name = "Experience Multiplier"
    option_x1 = 100
    option_x1_25 = 125
    option_x1_5 = 150
    option_x2 = 200
    option_x3 = 300
    option_x4 = 400
    option_x5 = 500
    default = 100


class StoryTechniques(Toggle):
    """
    Experimental. The six techniques the story teaches (Axel Blaze's Fire Tornado, Mark Evans' Majin The Hand...) are
    items: when the story teaches one, it is taken back until you receive it. The story goes on without them.
    """

    display_name = "Story Techniques"


class DeathLinkPenalty(Choice):
    """
    With Death Link, what a death received outside a match does (during a match or a challenge, it is always lost 0-40).
    points: you lose 20% of your Motivation and Friendship Points.
    title_screen: the game goes back to the title screen, as after a Game Over: you go on from your last save.
    """

    display_name = "Death Link Penalty"
    option_points = 0
    option_title_screen = 1
    default = 0


@dataclass
class InazumaElevenOptions(PerGameCommonOptions):
    goal: Goal
    goal_chapter: GoalChapter
    progressive_chapters: ProgressiveChapters
    friendly_matches: FriendlyMatches
    friendly_match_grades: FriendlyMatchGrades
    challenge_wins: ChallengeWins
    recruits: Recruits
    special_recruits: SpecialRecruits
    shop_checks: ShopChecks
    exp_multiplier: ExpMultiplier
    story_techniques: StoryTechniques
    death_link: DeathLink
    death_link_penalty: DeathLinkPenalty

    def last_chapter(self) -> int:
        """The chapter whose end is the goal (POST_GAME_CHAPTER: after the end of the story)."""
        if self.goal == Goal.option_royal_academy:
            return ROYAL_ACADEMY_CHAPTER
        if self.goal == Goal.option_zeus:
            return ZEUS_CHAPTER
        if self.goal in (Goal.option_inazuma_08, Goal.option_fallen_zeus, Goal.option_both):
            return POST_GAME_CHAPTER
        return self.goal_chapter.value
