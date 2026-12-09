"""Option shop_checks (research/decisions.md, C80 and D61).

A shop draws its list from the table of the items, which is always in memory: while Mark is in a shop's room, the client
writes there, in place of the name of each good still to check, what buying it will send. A purchase is a good added to
the bag while Motivation Points are spent; the client takes one copy back (the others stay) and sends the check.
"""
from __future__ import annotations

from . import ram
from .chest_text import plain
from .location_data import SHOPS

LIST_WIDTH = 22
BOUGHT_MARK = b" (bought)"
ORIGINAL_NAMES: dict[bytes, dict[int, bytes]] = {
    code: {item: names[index] for shop in SHOPS for item, _, *names in shop.goods}
    for index, code in enumerate((b"YEEF", b"YEEP"))
}
"""Release -> item number -> its name in the game."""
PRICES: dict[int, int] = {item: price for shop in SHOPS for item, price, _, _ in shop.goods}


def name_field(name: bytes) -> bytes:
    return name[:ram.ITEM_NAME_SIZE - 1].ljust(ram.ITEM_NAME_SIZE, b"\0")


def offer_name(item: str, player: str | None) -> bytes:
    """The name a good takes: the item of the check, and its player when it is not for us."""
    text = plain(item) if player is None else f"{plain(item)} ({plain(player)})"
    return name_field(text.encode("ascii"))


def bought_name(original: bytes) -> bytes:
    """The name of a good already bought. Cut so that the mark stays whole in the list, which shows about 23 characters (the names
    of the game have one byte per letter)."""
    return name_field(original[:LIST_WIDTH - len(BOUGHT_MARK)] + BOUGHT_MARK)


def bought(price: int, spent: int, added: int) -> bool:
    """Whether a good was bought between two readings, from the points spent and the quantity added."""
    return 0 < price <= spent and added > 0
