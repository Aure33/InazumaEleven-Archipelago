"""Memory addresses of the French release (YEEF rev. 0), as offsets in BizHawk's "Main RAM" domain.

DS address = 0x02000000 + offset. Each one comes from research/ram_map.md, where it was checked in game.
"""

MAIN_RAM = "Main RAM"

ROM_HEADER_COPY = 0x3FFE00
"""Copy of the cartridge header made at boot (DS address 0x027FFE00): title, then game code at +0x0C."""
EXPECTED_HEADER = b"INAZUMA11\0\0\0YEEF01"
"""Title "INAZUMA11", game code YEEF (French release), maker 01 (Nintendo); revision byte at +0x1E = 0."""

INVENTORY = 0x0CACEC
INVENTORY_SIZE = 1024
"""Quantity of item n at INVENTORY + n (1 byte, capped at 99), for every kind of item (research/decisions.md, C44)."""
MOTIVATION_POINTS = 0x0CB100
"""u32, the shop currency ("Motivation" in the menu), capped at 999 999."""
FRIENDSHIP_POINTS = 0x0CB104
"""u32, "Friendship" in the menu."""
ROSTER = 0x0CB354
"""1 bit per player who joined the team: bit i = player record i (research/decisions.md, C43)."""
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

POINTS_CAP = 999_999
ITEM_CAP = 99
LAST_MILESTONE = 255
""""We won the national championship!": written after the credits, it stays (research/decisions.md, D30)."""
