"""Memory addresses, as offsets in BizHawk's "Main RAM" domain (DS address = 0x02000000 + offset).

The constants are those of the French release (YEEF rev. 0), each checked in game (research/ram_map.md). The English
release (YEEP rev. 0) has the same code and data with a 0x560-byte shorter ARM9 binary: its whole static data area
(BSS) is the French one moved 0x560 bytes down, which holds every address below (research/decisions.md, C51; checked in
game on the English release, C52). The Spanish release (YEES rev. 0) is the same again, moved 0x120 bytes down
(research/decisions.md, C82).
"""
from typing import NamedTuple

MAIN_RAM = "Main RAM"

ROM_HEADER_COPY = 0x3FFE00
"""Copy of the cartridge header made at boot (DS address 0x027FFE00): title, then game code at +0x0C."""
TITLE = b"INAZUMA11\0\0\0"
"""Title in the header copy (12 bytes), followed by the game code (4 bytes) and the maker code "01" (Nintendo)."""
MAKER = b"01"
REVISION_OFFSET = 0x1E
"""Revision byte in the header copy: 0 for every supported release."""

INVENTORY = 0x0CACEC
INVENTORY_SIZE = 1024
"""Quantity of item n at INVENTORY + n (1 byte, capped at 99), for every kind of item (research/decisions.md, C44)."""
MOTIVATION_POINTS = 0x0CB100
"""u32, the shop currency ("Motivation" in the menu), capped at 999 999."""
FRIENDSHIP_POINTS = 0x0CB104
"""u32, "Friendship" in the menu."""
ROSTER = 0x0CB354
"""1 bit per player who joined the team: bit i = player record i (research/decisions.md, C43). A recruit's bit is set
once his "Add member" screen is done (C62)."""
ROSTER_SIZE = 300
"""2400 bits: one per player record."""
OPENED_CHESTS = 0x0E0960
"""1 bit per chest: chest n at OPENED_CHESTS + n // 8, bit n % 8 (research/decisions.md, C28)."""
OPENED_CHESTS_SIZE = 124
"""Chests 0-991; no chest uses the last 4 bytes of the 128-byte table (the highest chest number is 694)."""
RECEIVED_ITEMS_COUNTER = 0x0E09DC
"""u32, the last 4 bytes of the chest table: saved with the game and used by no chest (research/decisions.md, C46)."""
STORY_FLAG = 0x0DC5E8
"""u32, story progress (script variable 65540): research/story_flow.md lists its values."""
MILESTONE_COUNTER = 0x0DC66C
"""u32, number of the last story milestone reached, 101 to 255 (research/decisions.md, C43)."""
CURRENT_MAP = 0x0D4808
"""8 bytes of text, the code of the current map (mr01b04...)."""
PLAYER_RECORDS = 0x0E09E0
"""Player records, right after the chest table: the team in a changing order, and more players around matches
(research/decisions.md, C55). Name at +0, unitbase number at +0x42, learned techniques at +0x98."""
PLAYER_RECORD_SIZE = 0xFC
PLAYER_RECORD_COUNT = 96
"""How many records the client reads: up to 80 seen around a match (Axel Blaze was record 68); other data follows."""
RECORD_UNIT = 0x42
RECORD_TECHNIQUES = 0x98
"""4 u16 slots, the techniques the player has learned (0 = empty), filled in order by the game's learn routine."""
RECORD_TECHNIQUE_FLAGS = 0xA4
"""1 byte per technique slot, set to 0 by the learn routine when it fills the slot."""
TECHNIQUE_SLOTS = 4
FRIENDLY_MATCHES = 0x0CB644
"""u16 per friendly match, index = games.dat entry - 33: wins = value >> 5, the best grade in the 5 low bits; 0 until
the first win (research/decisions.md, C57-C58)."""
FRIENDLY_MATCHES_SIZE = 2 * 34
FRIENDLY_GRADE_VALUES = {"A": 8, "S": 12}
FRIENDLY_GRADE_END = 16
"""Rank in the 5 low bits: 4-7 shows B, 8-11 A, 12-15 S on the route screen, anything else nothing (the game writes 4,
8 or 12)."""
EXP_GAIN_CODE = (0x07D340, 0x082160)
"""ARM9 code, same place in the French and English releases (not shifted like the data): the two `mov r5, r2` that take
the experience gained (research/decisions.md, C75)."""
TOP_MATCHES = 0x0CB698
"""Same table for the governor's Top Matches route, index = node (research/decisions.md, C59)."""
TOP_MATCHES_SIZE = 2 * 20
CHALLENGE_WINS = 0x0CB160
"""u32, saved: challenges (mini-matches) won, story challenges included. Played, lost and fled are the u32 at -4, +4
and +8 (research/decisions.md, C61)."""
CHALLENGE_LOSSES = CHALLENGE_WINS + 4
"""u32, saved: challenges lost. Running away is counted apart (C61)."""
CHALLENGE_OPPONENT = 0x0CB11C
"""u16, games.dat entry of the last challenge (C61)."""
MATCH_ON = 0x0CB131
"""u8: 1 from the kick-off screen of a match or a challenge until its last screen is closed, 0 outside (C81)."""
MATCH_OVER = 0x0CACBD
"""u8: 1 once the match or challenge is over (final screens); it stays after, until the next one (C81). The byte at
0x0CB159, used up to 0.13.0, is the form of the opposing team (it follows the goal difference)."""
MATCH_GOALS = 0x0CACC6
"""2 u8, goals scored by us and by them: the score the match result is decided on (C63)."""
SCORE_SHOWN = 0x0FA68C
"""2 u8, the score on the screen (us, them), and a copy 8 bytes later (C33)."""
SCORE_SHOWN_COPY = SCORE_SHOWN + 8
MATCH_TIME = 0x0CAC40
"""2 u32, the match clock of the half being played, in 1/30 s. Past the end of the half, the half ends; past the end
of a challenge, the challenge is lost (C38, C63)."""
FRIENDLY_PENDING = 0x0CBE7A
"""u16, games.dat entry of the friendly match chosen at Silvia's (0 before the first one); the u16 after it is the
node of the Top Match chosen at the governor's (C57, C59, C63)."""
SCENE_MODE = 0x0E0924
"""u32, the scene to go to, read by the scene manager in its step 5 (SCENE_STEP): 1 = back to the title screen, as
after a Game Over (C63)."""
SCENE_BUSY = 0x0E093C
"""u32, 1 while the scene manager plays an event scene (dialogue, chest message, cutscene, match)."""
SCENE_STEP = 0x0E0950
"""u32, step of the scene manager, 0 when no scene runs (research/decisions.md, C71). Writing SCENE_MODE 1 then step 5 sends the game back to the
title screen (C63)."""


CHARACTERS = 0x183988
"""Characters of the current map: X, Y, Z (s32) at the start of each record (research/decisions.md, C30, C68)."""
CHARACTER_SIZE = 0xD4
CHARACTER_COUNT = 16
CHARACTER_NUMBER = 0x7C
MARK_NUMBER = 10
"""u16 of a record: 10 for Mark after the end of the story, when he is no longer record 0 (others may carry 10 before)."""


class ChestText(NamedTuple):
    """The reward messages (research/decisions.md, C76): ARM9 data, whose places differ between releases."""
    pointers: int
    """Six pointers in a row: manual, formation card, battle card, motivation points, friendship points, item."""
    originals: tuple[int, ...]
    buffer: int
    """A long Nintendo Wi-Fi Connection error message, reused for our text."""
    buffer_size: int


CHEST_TEXTS = {
    b"YEEF": ChestText(0x0B46D0, (0x020B2058, 0x020B3240, 0x020B318C, 0x020B2278, 0x020B1F14, 0x020B18DC), 0x0B3F64, 160),
    b"YEEP": ChestText(0x0B4170, (0x020B1A98, 0x020B2038, 0x020B1E0C, 0x020B1E28, 0x020B1ED8, 0x020B0DA4), 0x0B3AA4, 120),
    b"YEES": ChestText(0x0B45AC, (0x020B1224, 0x020B2928, 0x020B2A30, 0x020B2474, 0x020B24EC, 0x020B1238), 0x0B3CAC, 150),
}


DS_MAIN_RAM = 0x02000000
"""DS address of offset 0 of Main RAM, to follow a pointer."""
DS_MAIN_RAM_SIZE = 0x400000
ITEM_TABLE_POINTER = 0x0E99BC
"""Address of the table of the items (item.dat as loaded): it moves, this pointer follows it (C80)."""
ITEM_RECORD_SIZE = 48
ITEM_NAME_SIZE = 32
ITEM_PRICE = 36
"""u16 of a record: its price in a shop."""


class Addresses(NamedTuple):
    """The addresses that differ between releases."""
    inventory: int
    motivation_points: int
    friendship_points: int
    roster: int
    opened_chests: int
    received_items_counter: int
    story_flag: int
    milestone_counter: int
    current_map: int
    player_records: int
    friendly_matches: int
    top_matches: int
    challenge_wins: int
    match_on: int
    match_over: int
    match_goals: int
    score_shown: int
    score_shown_copy: int
    match_time: int
    friendly_pending: int
    scene_mode: int
    scene_step: int
    challenge_losses: int
    challenge_opponent: int
    scene_busy: int
    characters: int
    item_table_pointer: int


FRENCH = Addresses(INVENTORY, MOTIVATION_POINTS, FRIENDSHIP_POINTS, ROSTER, OPENED_CHESTS, RECEIVED_ITEMS_COUNTER,
                   STORY_FLAG, MILESTONE_COUNTER, CURRENT_MAP, PLAYER_RECORDS, FRIENDLY_MATCHES, TOP_MATCHES,
                   CHALLENGE_WINS, MATCH_ON, MATCH_OVER, MATCH_GOALS, SCORE_SHOWN, SCORE_SHOWN_COPY, MATCH_TIME,
                   FRIENDLY_PENDING, SCENE_MODE, SCENE_STEP, CHALLENGE_LOSSES, CHALLENGE_OPPONENT,
                   SCENE_BUSY, CHARACTERS, ITEM_TABLE_POINTER)
ENGLISH_SHIFT = -0x560
"""The English static data area (0x020BB040-0x020FC7E0) is the French one (0x020BB5A0-0x020FCD40) minus 0x560: same
size, and the 63 data addresses used by the code move by the same amount (research/decisions.md, C51)."""
ENGLISH = Addresses(*(address + ENGLISH_SHIFT for address in FRENCH))
SPANISH_SHIFT = -0x120
"""Spanish static data area: 0x020BB480-0x020FCC20, the French one minus 0x120 (research/decisions.md, C82)."""
SPANISH = Addresses(*(address + SPANISH_SHIFT for address in FRENCH))
RELEASES = {b"YEEF": FRENCH, b"YEEP": ENGLISH, b"YEES": SPANISH}
"""Game code (header copy +0x0C) -> addresses of that release."""

POINTS_CAP = 999_999
ITEM_CAP = 99
LAST_MILESTONE = 255
""""We won the national championship!": written after the credits, it stays (research/decisions.md, D30)."""
