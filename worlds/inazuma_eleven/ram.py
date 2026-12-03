"""Memory addresses, as offsets in BizHawk's "Main RAM" domain (DS address = 0x02000000 + offset).

The constants are those of the French release (YEEF rev. 0), each checked in game (research/ram_map.md). The English
release (YEEP rev. 0) has the same code and data with a 0x560-byte shorter ARM9 binary: its whole static data area
(BSS) is the French one moved 0x560 bytes down, which holds every address below (research/decisions.md, C51; checked in
game on the English release, C52).
"""
from typing import NamedTuple

MAIN_RAM = "Main RAM"

ROM_HEADER_COPY = 0x3FFE00
"""Copy of the cartridge header made at boot (DS address 0x027FFE00): title, then game code at +0x0C."""
TITLE = b"INAZUMA11\0\0\0"
"""Title in the header copy (12 bytes), followed by the game code (4 bytes) and the maker code "01" (Nintendo)."""
MAKER = b"01"
REVISION_OFFSET = 0x1E
"""Revision byte in the header copy: 0 for both supported releases."""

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
TOP_MATCHES = 0x0CB698
"""Same table for the governor's Top Matches route, index = node (research/decisions.md, C59)."""
TOP_MATCHES_SIZE = 2 * 20
CHALLENGE_WINS = 0x0CB160
"""u32, saved: challenges (mini-matches) won, story challenges included. Played, lost and fled are the u32 at -4, +4
and +8 (research/decisions.md, C61)."""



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


FRENCH = Addresses(INVENTORY, MOTIVATION_POINTS, FRIENDSHIP_POINTS, ROSTER, OPENED_CHESTS, RECEIVED_ITEMS_COUNTER,
                   STORY_FLAG, MILESTONE_COUNTER, CURRENT_MAP, PLAYER_RECORDS, FRIENDLY_MATCHES, TOP_MATCHES,
                   CHALLENGE_WINS)
ENGLISH_SHIFT = -0x560
"""The English static data area (0x020BB040-0x020FC7E0) is the French one (0x020BB5A0-0x020FCD40) minus 0x560: same
size, and the 63 data addresses used by the code move by the same amount (research/decisions.md, C51)."""
ENGLISH = Addresses(*(address + ENGLISH_SHIFT for address in FRENCH))
RELEASES = {b"YEEF": FRENCH, b"YEEP": ENGLISH}
"""Game code (header copy +0x0C) -> addresses of that release."""

POINTS_CAP = 999_999
ITEM_CAP = 99
LAST_MILESTONE = 255
""""We won the national championship!": written after the credits, it stays (research/decisions.md, D30)."""
