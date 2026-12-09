from __future__ import annotations

from typing import TYPE_CHECKING, NamedTuple

from BaseClasses import Location, LocationProgressType

from .chapters import GYM_MAPS, waits_after
from .items import GAME_NAME, InazumaElevenItem
from .options import POST_GAME_CHAPTER, Goal
from .location_data import CHESTS, ITEMS, RECRUIT_MILESTONES, SHOPS, STORY_MILESTONES, ChestData
from .regions import chapter_region

if TYPE_CHECKING:
    from . import InazumaElevenWorld

CHEST_ID_BASE = 1_000
"""A chest's location ID is CHEST_ID_BASE + its chest number (its bit in the opened-chest table)."""
MILESTONE_ID_BASE = 3_000
"""A story milestone's location ID is MILESTONE_ID_BASE + its number (101-255)."""
MATCH_ID_BASE = 5_000
FRIENDLY_ID_BASE = 7_000
"""A friendly match's location ID is FRIENDLY_ID_BASE + its games.dat entry."""
TOP_MATCH_ID_BASE = 7_100
"""A Top Match's location ID is TOP_MATCH_ID_BASE + its node on the governor's route."""
CHALLENGE_ID_BASE = 7_200
"""A challenge tier's location ID is CHALLENGE_ID_BASE + its number of wins."""
RECRUIT_ID_BASE = 7_300
"""A recruit tier's location ID is RECRUIT_ID_BASE + its number of players."""
FRIENDLY_A_ID_BASE = 7_400
"""A friendly match's rank A location ID is FRIENDLY_A_ID_BASE + its games.dat entry."""
FRIENDLY_S_ID_BASE = 7_500
"""Same for rank S."""
TOP_A_ID_BASE = 7_600
"""A Top Match's rank A location ID is TOP_A_ID_BASE + its node."""
TOP_S_ID_BASE = 7_700
"""Same for rank S."""
SHOP_ID_BASE = 8_000
"""A shop good's location ID is SHOP_ID_BASE + 10 * its shop number + its rank, cheapest first."""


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
    # Chapter 2. A match sets its StoryFlag value just before the kick-off: the threshold is the value after the win.
    "Love Allers Challenge": (5, StoryStep(2, 2037)),  # games.dat 131, at 2035
    "Inazuma Kids FC Match": (6, StoryStep(2, 2080)),  # games.dat 11, at 2070
    "Occult Match": (7, StoryStep(2, 3000)),  # games.dat 2, at 2115; the win ends the chapter
    # Chapter 3
    "Umbrella Match": (8, StoryStep(3, 3080)),  # games.dat 12, at 3060 (the game sets 3081 after it)
    "Black Suit Mystery Challenge": (9, StoryStep(3, 3120)),  # games.dat 47, at 3100; 3110 = launched again
    "Wild Match": (10, StoryStep(3, 4000)),  # games.dat 3, at 3170
    # Chapter 4
    "Slum Lords Challenge": (11, StoryStep(4, 4045)),  # games.dat 48, at 4040
    "Brainwashing Match": (12, StoryStep(4, 5000)),  # at the station, 4180
    # Chapter 5
    "Street Sally's Match": (13, StoryStep(5, 5060)),  # games.dat 13, at 5050 (5045/5047: launched again)
    "Otaku Match": (14, StoryStep(5, 5120)),  # at the station, 5110
    "Otaku Geeks Challenge": (15, StoryStep(5, 5170)),  # games.dat 49, at 5150; 5160 = launched again
    # Chapter 6 (Mr. Sweet's practice match at 6140 is left out: the win did not set the next value, C41)
    "Black Suit Mystery Challenge (Chapter 6)": (16, StoryStep(6, 6160)),  # games.dat 50, at 6150-6155
    "Royal Academy Match": (17, StoryStep(6, 7000)),  # games.dat 6, at 6230
    # Chapter 7
    "Shuriken Stars Challenge": (18, StoryStep(7, 7180)),  # games.dat 51, at 7130; 7140 = launched again
    "Veterans Match": (19, StoryStep(7, 7225)),  # games.dat 14, at 7220
    "Shuriken Match": (20, StoryStep(7, 8000)),  # at the station, 7240
    # Chapter 8
    "Rugby Club Challenge (Chapter 8)": (21, StoryStep(8, 8142)),  # games.dat 25, at 8141
    "Farm Match": (22, StoryStep(8, 8180)),  # at the station, 8170
    # Chapter 9
    "Sumo Club Challenge (Chapter 9)": (23, StoryStep(9, 9030)),  # games.dat 20, at 9020
    "Sumo Club Challenge (Chapter 9, Again)": (24, StoryStep(9, 9150)),  # games.dat 20, at 9130-9140
    "Kirkwood Match": (25, StoryStep(9, 9205)),  # at the station, 9200
    # Chapter 10: the first half against Zeus is a scene; the final itself is the goal (milestone 255).
    "Zeus Match (Dark's Office)": (26, StoryStep(10, 10280)),  # games.dat 17, at 10270
}



class FriendlyMatch(NamedTuple):
    entry: int
    """games.dat entry of the match; its win count is at ram.FRIENDLY_MATCHES + 2 * (entry - 33)."""
    chapter: int
    """First chapter in which it can be played: the team is on Silvia's route from the start of that chapter (bit
    entry - 33 of the route mask, read in every research state) and the team before it on the branch is too."""


# Silvia's first competition route (research/decisions.md, C57-C58): two branches, played in order, each ending in a
# reward chest. Fallen Zeus (entry 42) only comes after the end of the story: only with the goal inazuma_08.
FRIENDLY_MATCHES: dict[str, FriendlyMatch] = {
    "Friendly Match - Occult": FriendlyMatch(34, 3),
    "Friendly Match - Wild": FriendlyMatch(35, 4),
    "Friendly Match - Brainwashing": FriendlyMatch(36, 5),
    "Friendly Match - Otaku": FriendlyMatch(37, 6),
    "Friendly Match - Royal Academy": FriendlyMatch(38, 9),
    "Friendly Match - Shuriken": FriendlyMatch(39, 8),
    "Friendly Match - Farm": FriendlyMatch(40, 9),
    "Friendly Match - Kirkwood": FriendlyMatch(41, 10),
    "Friendly Match - Fallen Zeus": FriendlyMatch(42, POST_GAME_CHAPTER),
}

class FriendlyGrade(NamedTuple):
    entry: int
    chapter: int
    letter: str


# Option friendly_match_grades (research/decisions.md, C74): rank A = won by 3-4 goals, S = by 5 or more.
FRIENDLY_GRADE_ID_BASES = {"A": FRIENDLY_A_ID_BASE, "S": FRIENDLY_S_ID_BASE}
FRIENDLY_GRADES: dict[str, FriendlyGrade] = {
    f"{name} (Rank {letter})": FriendlyGrade(match.entry, match.chapter, letter)
    for letter in FRIENDLY_GRADE_ID_BASES for name, match in FRIENDLY_MATCHES.items()
}

# The governor's Top Matches route after the end of the story (research/decisions.md, C59): node -> its u16 in the
# table at ram.TOP_MATCHES. Only the branch that ends with Inazuma 08 (node 9, the goal inazuma_08); the other branch
# (nodes 11-19) is left out. The Woods need a team of Air players only, The Mountains of Fire players only.
TOP_MATCHES: dict[str, int] = {
    "Top Match - FF Regional Pick A": 1,
    "Top Match - The Woods": 2,
    "Top Match - Benchers 1": 3,
    "Top Match - Old Kirkwood": 4,
    "Top Match - FF National Pick A": 5,
    "Top Match - Benchers 3": 6,
    "Top Match - The Mountains": 7,
    "Top Match - Inazuma Town": 8,
}
INAZUMA_08_NODE = 9
FALLEN_ZEUS_NODE = 19

# The other branch, which ends with Fallen Zeus: not on the way to the goal, so only with friendly_matches, and nothing
# needed is ever placed there. The Windies need a team of Earth players only, The Fires of Wood players only.
SIDE_TOP_MATCHES: dict[str, int] = {
    "Top Match - FF Regional Pick B": 11,
    "Top Match - The Windies": 12,
    "Top Match - Benchers 2": 13,
    "Top Match - Baseball All Stars": 14,
    "Top Match - FF National Pick B": 15,
    "Top Match - Glasses": 16,
    "Top Match - The Fires": 17,
    "Top Match - Strange Guys": 18,
    "Top Match - Fallen Zeus": 19,
}


class TopGrade(NamedTuple):
    node: int
    letter: str


# Same ranks as Silvia's matches (research/decisions.md, C78). None for Inazuma 08, which ends the game.
TOP_GRADE_ID_BASES = {"A": TOP_A_ID_BASE, "S": TOP_S_ID_BASE}
TOP_GRADES: dict[str, TopGrade] = {
    f"{name} (Rank {letter})": TopGrade(node, letter)
    for letter in TOP_GRADE_ID_BASES for name, node in (TOP_MATCHES | SIDE_TOP_MATCHES).items()
}

# Challenges won (research/decisions.md, C61): the game keeps no record of which club team was beaten, only a saved
# count of the challenges won (ram.CHALLENGE_WINS). The tiers of the option challenge_wins, in order.
CHALLENGE_WIN_TIERS = (1, 3, 5, 10, 15, 20, 25, 30, 40, 50)
CHALLENGE_CHAPTER = 2
"""Random challenges were met from chapter 2 on, not in chapter 1 (research/decisions.md, C61)."""


def challenge_name(wins: int) -> str:
    return f"Win {wins} Challenge{'s' if wins > 1 else ''}"


CHALLENGES: dict[str, int] = {challenge_name(wins): wins for wins in CHALLENGE_WIN_TIERS}

STORY_CHALLENGE_FLAGS = (1020, 1095, 1120, 2035, 3100, 4040, 5150, 6140, 6150, 7130)
"""The game counts every mini-match won as a challenge won, the story's too (research/decisions.md, C67). A story
mini-match the story makes you win (or that is won in a normal playthrough) can only be played once StoryFlag reaches
one of these values: rugby, practice match, sumo, Love Allers, Black Suit Mystery, Slum Lords, Otaku Geeks, Mr. Sweet's
practice match, Black Suit Mystery again, Shuriken Stars. The scripted shot-stopping ones (sumo, rugby: chapters 7-9)
end as losses and are not in the list."""


def story_challenges(story_flag: int) -> int:
    """Wins of the story mini-matches that the challenge counter holds once StoryFlag has reached `story_flag` (counted
    from the kick-off: until the win the count is one short, never one too many)."""
    return sum(1 for flag in STORY_CHALLENGE_FLAGS if story_flag >= flag)


# Players recruited (research/decisions.md, C62): a recruit sets the bit of his player record in the roster table
# (ram.ROSTER). The story itself brings these 16 players, and the two guests of the rugby mini-match of the prologue
# (657 Miles Ryan, 683 Ort Omaton, who stay in the table, C67); the tiers of the option recruits count the others.
STORY_ROSTER = frozenset({1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 29, 568, 657, 683, 1025, 1030})
RECRUIT_TIERS = (1, 2, 3, 5, 8, 10, 15, 20, 25, 30)
RECRUIT_CHAPTER = 2
"""Celia searches for players from StoryFlag 2037 on, in chapter 2 (research/decisions.md, C62)."""


def recruit_name(players: int) -> str:
    return f"Recruit {players} Player{'s' if players > 1 else ''}"


RECRUITS: dict[str, int] = {recruit_name(players): players for players in RECRUIT_TIERS}

RECRUIT_TO_RECORD = 67
"""A recruit milestone's number - 67 = the player's record, his bit in the roster table (C43)."""
SPECIAL_RECRUIT_CHAPTERS = {
    # Chapter from which each special recruit is in logic (research/decisions.md, C64, D45).
    1093: 1,  # Paul Peabody: from StoryFlag 1080, ask him 27 times (main building, sport clubs, tennis courts)
    977: 6,  # Shaun Staid: Celia's search, scout level 31 (team level 16)
    738: 8,  # Boe Tyer: scout level 41 (team level 21)
    761: 8,  # Char Shumaker: scout level 41
    818: 10,  # Jen Quibble: scout level 51 (team level 26)
    924: 10,  # Scout Messenger: scout level 51
    1091: 10,  # Erik Eagle: hospital hall with Bobby Shearer in the party, from StoryFlag 10130
}
SPECIAL_RECRUITS: dict[str, int] = {title: number for number, title in RECRUIT_MILESTONES}
"""Location name (the milestone's title) -> milestone number; its location ID is MILESTONE_ID_BASE + that number."""

# StoryFlag at the start of each chapter: reaching the next one clears a chapter (states chNN_01_debut, issue #9).
CHAPTER_START_FLAGS = {1: 1000, 2: 2000, 3: 3000, 4: 4000, 5: 5000, 6: 6000, 7: 7000, 8: 8000, 9: 9000, 10: 10000}
LAST_CHAPTER = 10

class ShopGood(NamedTuple):
    shop: int
    map: str
    chapter: int
    rank: int
    """0 for the cheapest good of its shop: the option shop_checks keeps the ranks below its value."""
    item: int
    price: int


# Option shop_checks (research/decisions.md, C80): buying a good the first time sends a check.
_ITEM_BY_NUMBER = {number: name for name, (number, _) in ITEMS.items()}
SHOP_GOODS: dict[str, ShopGood] = {
    f"{shop.name} - Buy {_ITEM_BY_NUMBER[item]}": ShopGood(shop.number, shop.map, shop.chapter, rank, item, price)
    for shop in SHOPS for rank, (item, price, _, _) in enumerate(shop.goods)
}


def shop_location_id(good: ShopGood) -> int:
    return SHOP_ID_BASE + 10 * good.shop + good.rank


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
    **{name: FRIENDLY_ID_BASE + match.entry for name, match in FRIENDLY_MATCHES.items()},
    **{name: FRIENDLY_GRADE_ID_BASES[grade.letter] + grade.entry for name, grade in FRIENDLY_GRADES.items()},
    **{name: TOP_MATCH_ID_BASE + node for name, node in (TOP_MATCHES | SIDE_TOP_MATCHES).items()},
    **{name: TOP_GRADE_ID_BASES[grade.letter] + grade.node for name, grade in TOP_GRADES.items()},
    **{name: CHALLENGE_ID_BASE + wins for name, wins in CHALLENGES.items()},
    **{name: RECRUIT_ID_BASE + players for name, players in RECRUITS.items()},
    **{name: MILESTONE_ID_BASE + number for name, number in SPECIAL_RECRUITS.items()},
    **{name: shop_location_id(good) for name, good in SHOP_GOODS.items()},
}

LOCATION_NAME_GROUPS: dict[str, set[str]] = {"Story Matches": set(STORY_MATCHES),
                                            "Milestones": {title for _, title in STORY_MILESTONES},
                                            "Friendly Matches": set(FRIENDLY_MATCHES),
                                            "Friendly Match Grades": set(FRIENDLY_GRADES),
                                            "Top Matches": set(TOP_MATCHES) | set(SIDE_TOP_MATCHES),
                                            "Top Match Grades": set(TOP_GRADES),
                                            "Challenges": set(CHALLENGES),
                                            "Recruits": set(RECRUITS),
                                            "Special Recruits": set(SPECIAL_RECRUITS),
                                            "Shops": set(SHOP_GOODS)}
for _data in CHESTS:
    LOCATION_NAME_GROUPS.setdefault(_data.area, set()).add(_data.name)

GOAL_EVENT = "Goal"
VICTORY = "Victory"


class InazumaElevenLocation(Location):
    game = GAME_NAME


def included_chests(world: InazumaElevenWorld) -> list[ChestData]:
    return [data for data in CHESTS if data.chapter <= world.options.last_chapter()]


def included_milestones(world: InazumaElevenWorld) -> list[tuple[int, str]]:
    """Story milestones before the goal (the last one, 255, is the end of the game: it is the goal there, but a location
    when the goal comes after the end)."""
    goal = world.options.last_chapter()
    return [(number, title) for number, title in STORY_MILESTONES
            if MILESTONE_CHAPTERS[number] <= goal and (number != 255 or goal == POST_GAME_CHAPTER)]


def included_matches(world: InazumaElevenWorld) -> dict[str, StoryStep]:
    return {name: step for name, (_, step) in STORY_MATCHES.items() if step.chapter <= world.options.last_chapter()}


def included_friendlies(world: InazumaElevenWorld) -> dict[str, FriendlyMatch]:
    if not world.options.friendly_matches:
        return {}
    return {name: match for name, match in FRIENDLY_MATCHES.items() if match.chapter <= world.options.last_chapter()}


def included_friendly_grades(world: InazumaElevenWorld) -> dict[str, FriendlyGrade]:
    """Option friendly_match_grades: the ranks asked for, against the teams that friendly_matches includes."""
    letters = ("A", "S")[:world.options.friendly_match_grades.value]
    entries = {match.entry for match in included_friendlies(world).values()}
    return {name: grade for name, grade in FRIENDLY_GRADES.items() if grade.letter in letters and grade.entry in entries}


def goal_top_nodes(world: InazumaElevenWorld) -> list[int]:
    """The Top Match nodes to win for the goal: Inazuma 08 (main branch), Fallen Zeus (other branch) or both. Empty
    when the goal is not on the governor's route."""
    goal = world.options.goal
    if goal == Goal.option_inazuma_08:
        return [INAZUMA_08_NODE]
    if goal == Goal.option_fallen_zeus:
        return [FALLEN_ZEUS_NODE]
    if goal == Goal.option_both:
        return [INAZUMA_08_NODE, FALLEN_ZEUS_NODE]
    return []


def included_top_matches(world: InazumaElevenWorld) -> dict[str, int]:
    """The governor's route exists only after the story: the branch(es) to the goal, and with friendly_matches the
    other one too."""
    nodes = goal_top_nodes(world)
    if not nodes:
        return {}
    if world.options.friendly_matches or len(nodes) == 2:
        return TOP_MATCHES | SIDE_TOP_MATCHES
    return dict(TOP_MATCHES if nodes == [INAZUMA_08_NODE] else SIDE_TOP_MATCHES)


def included_top_grades(world: InazumaElevenWorld) -> dict[str, TopGrade]:
    """Options friendly_matches and friendly_match_grades, on the governor's route."""
    if not world.options.friendly_matches:
        return {}
    letters = ("A", "S")[:world.options.friendly_match_grades.value]
    nodes = set(included_top_matches(world).values())
    return {name: grade for name, grade in TOP_GRADES.items() if grade.letter in letters and grade.node in nodes}


def included_challenges(world: InazumaElevenWorld) -> dict[str, int]:
    """The first challenge_wins tiers, when the goal comes after the start of chapter 2."""
    if world.options.last_chapter() < CHALLENGE_CHAPTER:
        return {}
    return dict(list(CHALLENGES.items())[:world.options.challenge_wins.value])


def included_recruits(world: InazumaElevenWorld) -> dict[str, int]:
    """The first `recruits` tiers, when the goal comes after the start of chapter 2."""
    if world.options.last_chapter() < RECRUIT_CHAPTER:
        return {}
    return dict(list(RECRUITS.items())[:world.options.recruits.value])


def included_special_recruits(world: InazumaElevenWorld) -> dict[str, int]:
    """Option special_recruits: name -> chapter, for those doable before the goal."""
    if not world.options.special_recruits:
        return {}
    return {name: SPECIAL_RECRUIT_CHAPTERS[number] for name, number in SPECIAL_RECRUITS.items()
            if SPECIAL_RECRUIT_CHAPTERS[number] <= world.options.last_chapter()}


def included_shop_goods(world: InazumaElevenWorld) -> dict[str, ShopGood]:
    """Option shop_checks: that many goods of each shop that opens before the goal."""
    return {name: good for name, good in SHOP_GOODS.items()
            if good.rank < world.options.shop_checks.value and good.chapter <= world.options.last_chapter()}


def closed_while_waiting(world: InazumaElevenWorld) -> list[str]:
    """Locations that a story held by progressive_chapters can close (research/decisions.md, C73): nothing needed to
    go on may be there. The game takes Silvia (friendly matches) and Celia (recruits) away from the club room at some
    of those moments; Challenges are not checked there; the gym is shut at the start of chapter 3."""
    last_chapter = world.options.last_chapter()
    side = {name: match.chapter for name, match in included_friendlies(world).items()}
    side |= {name: grade.chapter for name, grade in included_friendly_grades(world).items()}
    side |= dict.fromkeys(included_challenges(world), CHALLENGE_CHAPTER)
    side |= dict.fromkeys(included_recruits(world), RECRUIT_CHAPTER)
    side |= included_special_recruits(world)
    names = [name for name, chapter in side.items() if waits_after(chapter, last_chapter)]
    if last_chapter >= 3:
        names += [data.name for data in included_chests(world) if data.map in GYM_MAPS and data.chapter < 3]
    return names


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
    for name, match in included_friendlies(world).items():
        world.get_region(chapter_region(match.chapter)).add_locations({name: LOCATION_NAME_TO_ID[name]},
                                                                      InazumaElevenLocation)
    for name, grade in included_friendly_grades(world).items():
        world.get_region(chapter_region(grade.chapter)).add_locations({name: LOCATION_NAME_TO_ID[name]},
                                                                      InazumaElevenLocation)
    for name in [*included_top_matches(world), *included_top_grades(world)]:
        world.get_region(chapter_region(POST_GAME_CHAPTER)).add_locations({name: LOCATION_NAME_TO_ID[name]},
                                                                          InazumaElevenLocation)
    for name in included_challenges(world):
        world.get_region(chapter_region(CHALLENGE_CHAPTER)).add_locations({name: LOCATION_NAME_TO_ID[name]},
                                                                          InazumaElevenLocation)
    for name in included_recruits(world):
        world.get_region(chapter_region(RECRUIT_CHAPTER)).add_locations({name: LOCATION_NAME_TO_ID[name]},
                                                                        InazumaElevenLocation)
    for name, chapter in included_special_recruits(world).items():
        world.get_region(chapter_region(chapter)).add_locations({name: LOCATION_NAME_TO_ID[name]},
                                                                InazumaElevenLocation)
    for name, good in included_shop_goods(world).items():
        world.get_region(chapter_region(good.chapter)).add_locations({name: LOCATION_NAME_TO_ID[name]},
                                                                     InazumaElevenLocation)
    world.get_region(chapter_region(world.options.last_chapter())).add_event(
        GOAL_EVENT, VICTORY, location_type=InazumaElevenLocation, item_type=InazumaElevenItem)
    # A rank S takes skill: it is a bonus, nobody waits for it.
    closed = [name for name, grade in included_friendly_grades(world).items() if grade.letter == "S"]
    closed += [name for name, grade in included_top_grades(world).items()
               if grade.letter == "S" or grade.node in SIDE_TOP_MATCHES.values()]
    closed += [name for name in included_top_matches(world) if name in SIDE_TOP_MATCHES]
    closed += included_shop_goods(world)  # a purchase costs points that have to be earned first
    if world.options.progressive_chapters:
        closed += closed_while_waiting(world)
    for name in closed:
        world.get_location(name).item_rule = lambda item: not item.advancement

