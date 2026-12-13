"""Option shop_checks (research/decisions.md, C80 and D61).

A shop draws its list from the table of the items, which is always in memory: while Mark is in a shop's room, the client
writes there, in place of the name of each good still to check, what buying it will send. A purchase is a good added to
the bag while Motivation Points are spent; the client takes one copy back (the others stay) and sends the check.
"""
from __future__ import annotations

from . import ram
from .chest_text import plain
from .location_data import SHOPS

ORIGINAL_NAMES: dict[bytes, dict[int, bytes]] = {
    code: {item: names[index] for shop in SHOPS for item, _, *names in shop.goods}
    for index, code in enumerate((b"YEEF", b"YEEP", b"YEES"))
}
"""Release -> item number -> its name in the game."""
PRICES: dict[int, int] = {item: price for shop in SHOPS for item, price, *_ in shop.goods}


def name_field(name: bytes) -> bytes:
    return name[:ram.ITEM_NAME_SIZE - 1].ljust(ram.ITEM_NAME_SIZE, b"\0")


def offer_name(item: str, player: str) -> bytes:
    """The name a good takes: the item of the check and its player, ours too, so that an item of this game does not
    read like a normal good."""
    return name_field(f"{plain(item)} ({plain(player)})".encode("ascii"))


def bought(price: int, spent: int, added: int) -> bool:
    """Whether a good was bought between two readings, from the points spent and the quantity added."""
    return 0 < price <= spent and added > 0
