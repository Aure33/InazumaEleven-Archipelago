"""What a chest says when opened (research/decisions.md, C76): the real Archipelago item instead of the one the game
had there. The game takes its reward messages from six pointers; near a closed chest the client points them at its own
text, and back to the game's when the player walks away. The text lives in the room of a Nintendo Wi-Fi Connection
error message, a service that no longer exists. The ROM is not modified.
"""
from __future__ import annotations

import struct
import unicodedata
from collections.abc import Collection

from . import ram
from .location_data import CHEST_POSITIONS, CHESTS

NEAR = 20_000
"""The text is set from this distance on: more than a second of walking before the chest can be opened."""
LINE = 30
"""Characters that fit on one line of the message box."""

CHEST_CHAPTERS = {data.number: data.chapter for data in CHESTS}
WORDS = {b"YEEF": ("Vous obtenez:", "pour"), b"YEEP": ("Item found:", "for"),
         b"YEES": ("Has conseguido:", "para")}
"""Release -> first line of the message, and the word before the other player's name."""


def player_position(characters: bytes, ended: bool) -> tuple[int, int]:
    """(x, z) of Mark in the character table. He is character 0 during the story. After its end he is not, and is the
    one whose number (+0x7C) is 10 (during the story other characters can carry that number)."""
    start = 0
    if ended:
        for offset in range(0, len(characters) - ram.CHARACTER_SIZE + 1, ram.CHARACTER_SIZE):
            if struct.unpack_from("<H", characters, offset + ram.CHARACTER_NUMBER)[0] == ram.MARK_NUMBER:
                start = offset
                break
    x, _, z = struct.unpack_from("<3i", characters, start)
    return x, z


def chest_in_reach(map_code: str, position: tuple[int, int], opened: bytes, chapter: int,
                   chests: Collection[int]) -> int | None:
    """The nearest closed chest of `chests` on this map, there since this chapter or before, within NEAR."""
    best, nearest = None, NEAR ** 2
    for number in chests:
        place = CHEST_POSITIONS.get(number, {}).get(map_code)
        if place is None or CHEST_CHAPTERS[number] > chapter or opened[number // 8] >> (number % 8) & 1:
            continue
        distance = (place[0] - position[0]) ** 2 + (place[1] - position[1]) ** 2
        if distance < nearest:
            best, nearest = number, distance
    return best


def plain(text: str) -> str:
    """The characters the game shows as written: ASCII, without "%" (the text goes through its formatting)."""
    ascii_text = unicodedata.normalize("NFKD", text).encode("ascii", "ignore").decode()
    return " ".join("".join(c for c in ascii_text if c.isprintable() and c != "%").split())


def message(words: tuple[str, str], item: str, player: str | None, size: int) -> bytes:
    """At most three lines, ending with a zero byte, in `size` bytes. `player`: whose item it is, when not ours."""
    heading, to = words
    item = plain(item) or "Archipelago item"
    if player is None:  # two lines for the name, cut between words when it can be
        cut = item.rfind(" ", 0, LINE + 1) if len(item) > LINE else len(item)
        cut = cut if cut > 0 else LINE
        rest = item[cut:].strip()[:LINE - 1]
        lines = [heading, item[:cut], rest] if rest else [heading, item]
    else:
        lines = [heading, item[:LINE], f"{to} {plain(player)[:LINE - 6] or '?'}"]
    return "\n".join(lines)[:size - 2].encode() + b"!\0"


def pointer_bytes(release: ram.ChestText, ours: bool) -> bytes:
    values = (0x02000000 + release.buffer,) * len(release.originals) if ours else release.originals
    return struct.pack(f"<{len(values)}I", *values)
