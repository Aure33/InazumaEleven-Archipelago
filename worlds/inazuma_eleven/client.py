"""BizHawk client: sends the checks read in the game's memory and gives the received items. The game is not changed.

Approach (research/decisions.md, D32): a chest still gives its original item and the client takes it back right after;
received items are added to the bag (or to the points), and how many were given is kept in the save, at
ram.RECEIVED_ITEMS_COUNTER, so a reload never gives them twice.
"""
from __future__ import annotations

import logging
import re
from collections.abc import Collection, Iterable
from typing import TYPE_CHECKING, NamedTuple

from NetUtils import ClientStatus
import worlds._bizhawk as bizhawk
from worlds._bizhawk.client import BizHawkClient

from . import ram
from .chapters import reachable_chapter, story_flag_to_write
from .chest_text import WORDS, chest_in_reach, message, player_position, pointer_bytes
from .death import DeathTracker, lose_writes, match_state, points_left, reset_writes
from .experience import exp_word, needs_patch
from .items import GAME_NAME, ITEM_NAME_TO_ID, PROGRESSIVE_CHAPTER_ID
from .location_data import CHESTS, ITEMS, POINTS, STORY_MILESTONES
from .locations import (CHALLENGE_ID_BASE, CHALLENGES, CHEST_ID_BASE, FRIENDLY_GRADE_ID_BASES, FRIENDLY_GRADES,
                        FRIENDLY_ID_BASE, FRIENDLY_MATCHES, LAST_CHAPTER, MATCH_ID_BASE, MILESTONE_ID_BASE,
                        RECRUIT_ID_BASE, RECRUIT_TO_RECORD, RECRUITS, SIDE_TOP_MATCHES, SPECIAL_RECRUITS,
                        SHOP_GOODS, STORY_MATCHES, STORY_ROSTER, TOP_GRADE_ID_BASES, TOP_GRADES, TOP_MATCH_ID_BASE,
                        TOP_MATCHES, shop_location_id, story_challenges)
from .options import POST_GAME_CHAPTER, DeathLinkPenalty
from .rom import PATCH_FILE_ENDING
from .shops import ORIGINAL_NAMES, PRICES, bought, bought_name, name_field, offer_name
from .techniques import STORY_TECHNIQUES, TECHNIQUE_ID_BASE

if TYPE_CHECKING:
    from worlds._bizhawk.context import BizHawkClientContext

logger = logging.getLogger("Client")

MAP_CODE = re.compile(rb"mr\d\d[a-z]\d\d\0")
ITEM_NAMES = {ap_id: name for name, ap_id in ITEM_NAME_TO_ID.items()}
POINTS_BY_ID = {ITEM_NAME_TO_ID[name]: (kind, amount) for name, (kind, amount) in POINTS.items()}


class Contents(NamedTuple):
    """What a chest gives: `quantity` of inventory slot `item`, or `quantity` points of kind `points`."""
    item: int
    points: str
    quantity: int


def chest_contents(item_name: str, quantity: int) -> Contents:
    if item_name in POINTS:
        kind, amount = POINTS[item_name]
        return Contents(0, kind, amount)
    return Contents(ITEMS[item_name][0], "", quantity)


CHEST_CONTENTS = {data.number: chest_contents(data.item, data.quantity) for data in CHESTS}
"""Chest number -> what it gives in the original game, which the client takes back."""
MATCH_FLAGS = {MATCH_ID_BASE + index: step.story_flag for index, step in STORY_MATCHES.values()}
MILESTONE_IDS = {MILESTONE_ID_BASE + number: number for number, _ in STORY_MILESTONES}
FRIENDLY_INDEXES = {FRIENDLY_ID_BASE + match.entry: match.entry - 33 for match in FRIENDLY_MATCHES.values()}
"""Friendly match location -> its u16 in the friendly match table."""
FRIENDLY_GRADE_INDEXES = {FRIENDLY_GRADE_ID_BASES[grade.letter] + grade.entry: (grade.entry - 33, grade.letter)
                          for grade in FRIENDLY_GRADES.values()}
"""Friendly match rank location -> its u16 in the friendly match table, and the rank."""
TOP_MATCH_INDEXES = {TOP_MATCH_ID_BASE + node: node for node in (TOP_MATCHES | SIDE_TOP_MATCHES).values()}
"""Top Match location -> its u16 in the Top Matches table."""
TOP_GRADE_INDEXES = {TOP_GRADE_ID_BASES[grade.letter] + grade.node: (grade.node, grade.letter)
                     for grade in TOP_GRADES.values()}
"""Top Match rank location -> its u16 in the Top Matches table, and the rank."""
CHALLENGE_IDS = {CHALLENGE_ID_BASE + wins: wins for wins in CHALLENGES.values()}
"""Challenge tier location -> challenges won it needs."""
RECRUIT_IDS = {RECRUIT_ID_BASE + players: players for players in RECRUITS.values()}
"""Recruit tier location -> players recruited it needs."""
SPECIAL_RECRUIT_RECORDS = {MILESTONE_ID_BASE + number: number - RECRUIT_TO_RECORD
                           for number in SPECIAL_RECRUITS.values()}
"""Special recruit location -> the player's record, his bit in the roster table."""
SHOP_LOCATIONS = {shop_location_id(good): good for good in SHOP_GOODS.values()}
"""Shop good location -> the good."""
STORY_TECHNIQUE_CODES = {technique.code for technique in STORY_TECHNIQUES}


class Snapshot(NamedTuple):
    map_code: bytes
    story_flag: int
    milestones: int
    chests: bytes
    inventory: bytes
    points: dict[str, int]
    counter: int
    friendlies: bytes = b""
    top_matches: bytes = b""
    challenge_wins: int = 0
    recruits: int = 0
    roster: bytes = b""


def release_of(header: bytes) -> ram.Addresses | None:
    """Addresses of the release whose header copy this is, or None for another game or an unsupported release."""
    if header[:len(ram.TITLE)] != ram.TITLE or header[0x10:0x12] != ram.MAKER or header[ram.REVISION_OFFSET] != 0:
        return None
    return ram.RELEASES.get(bytes(header[0x0C:0x10]))


def points_addresses(at: ram.Addresses) -> dict[str, int]:
    return {"Motivation Points": at.motivation_points, "Friendship Points": at.friendship_points}


def in_game(map_code: bytes) -> bool:
    """A save is loaded and the player is on a map: the map code is empty on the title screen (research/ram_map.md)."""
    return MAP_CODE.fullmatch(map_code) is not None


def bit_set(table: bytes, number: int) -> bool:
    return 0 <= number < len(table) * 8 and table[number // 8] >> (number % 8) & 1 == 1


def chest_opened(chests: bytes, number: int) -> bool:
    return bit_set(chests, number)


def in_roster(roster: bytes, record: int) -> bool:
    return bit_set(roster, record)


def friendly_won(friendlies: bytes, index: int) -> bool:
    """At least one win (value >> 5) in the friendly match table."""
    return 2 * index + 2 <= len(friendlies) and int.from_bytes(friendlies[2 * index:2 * index + 2], "little") >> 5 > 0


def friendly_ranked(friendlies: bytes, index: int, letter: str) -> bool:
    """Won with at least this rank: the game keeps the best one in the 5 low bits (ram.FRIENDLY_GRADE_VALUES)."""
    return (friendly_won(friendlies, index)
            and ram.FRIENDLY_GRADE_VALUES[letter] <= friendlies[2 * index] & 31 < ram.FRIENDLY_GRADE_END)


def recruited(roster: bytes) -> int:
    """Players in the roster table who are not of the story team."""
    return sum(1 for record in range(len(roster) * 8)
               if roster[record // 8] >> (record % 8) & 1 and record not in STORY_ROSTER)


def club_challenges(counter: int, story_flag: int) -> int:
    """Challenges won outside the story: the game's counter less the story mini-matches already played."""
    return max(0, counter - story_challenges(story_flag))


def done_locations(snapshot: Snapshot, location_ids: Collection[int]) -> set[int]:
    """Locations among `location_ids` that the game shows as done: chest opened, milestone counter reached, StoryFlag
    past the match, friendly match won, enough challenges won, enough players recruited, special recruit in the team."""
    done: set[int] = set()
    for location_id in location_ids:
        if location_id in SHOP_LOCATIONS:
            continue  # nothing in the save says a good was bought: check_shop sees the purchase itself
        if location_id in MILESTONE_IDS:
            reached = snapshot.milestones >= MILESTONE_IDS[location_id]
        elif location_id in FRIENDLY_INDEXES:
            reached = friendly_won(snapshot.friendlies, FRIENDLY_INDEXES[location_id])
        elif location_id in FRIENDLY_GRADE_INDEXES:
            reached = friendly_ranked(snapshot.friendlies, *FRIENDLY_GRADE_INDEXES[location_id])
        elif location_id in TOP_MATCH_INDEXES:
            reached = friendly_won(snapshot.top_matches, TOP_MATCH_INDEXES[location_id])
        elif location_id in TOP_GRADE_INDEXES:
            reached = friendly_ranked(snapshot.top_matches, *TOP_GRADE_INDEXES[location_id])
        elif location_id in CHALLENGE_IDS:
            reached = snapshot.challenge_wins >= CHALLENGE_IDS[location_id]
        elif location_id in RECRUIT_IDS:
            reached = snapshot.recruits >= RECRUIT_IDS[location_id]
        elif location_id in SPECIAL_RECRUIT_RECORDS:
            reached = in_roster(snapshot.roster, SPECIAL_RECRUIT_RECORDS[location_id])
        elif location_id in MATCH_FLAGS:
            # After the credits StoryFlag goes back to 10135 (before the final); milestone 255 stays (D30).
            reached = (snapshot.story_flag >= MATCH_FLAGS[location_id]
                       or snapshot.milestones >= ram.LAST_MILESTONE)
        else:
            reached = chest_opened(snapshot.chests, location_id - CHEST_ID_BASE)
        if reached:
            done.add(location_id)
    return done


def goal_reached(snapshot: Snapshot, goal_story_flag: int, goal_top_match: int = 0) -> bool:
    """The end of the goal chapter, or, for the whole story, milestone 255 (stays after the credits, D30), or after the
    end a win against the Top Match node `goal_top_match` (Inazuma 08)."""
    if goal_top_match:
        return friendly_won(snapshot.top_matches, goal_top_match)
    if goal_story_flag:
        return snapshot.story_flag >= goal_story_flag
    return snapshot.milestones >= ram.LAST_MILESTONE


def chapter_of(story_flag: int, milestones: int = 0) -> int:
    """Story chapter of a StoryFlag value: chapter n runs from n * 1000 (locations.CHAPTER_START_FLAGS). After the
    credits StoryFlag goes back to 10135, but milestone 255 stays: POST_GAME_CHAPTER, what comes after the end."""
    if milestones >= ram.LAST_MILESTONE:
        return POST_GAME_CHAPTER
    return max(1, min(LAST_CHAPTER, story_flag // 1000))


def tracker_keys(team: int, slot: int) -> dict[str, str]:
    """Data storage keys read by the PopTracker pack: the current map code (to open its tab) and story chapter (what
    is reachable now)."""
    return {"map": f"inazuma_eleven_map_{team}_{slot}", "chapter": f"inazuma_eleven_chapter_{team}_{slot}"}


def technique_writes(records: bytes, received_ids: Collection[int], story_flag: int) -> list[tuple[int, bytes]]:
    """(offset in the player records, bytes) that keep each story technique only once its item is received: taken back
    while the story teaches it (its StoryFlag range), written in the first empty slot once received (techniques.py).
    Only records with a readable name are touched (other data follows the table)."""
    writes: list[tuple[int, bytes]] = []
    for index in range(len(records) // ram.PLAYER_RECORD_SIZE):
        start = index * ram.PLAYER_RECORD_SIZE
        record = records[start:start + ram.PLAYER_RECORD_SIZE]
        name = record[:16].split(b"\0", 1)[0]
        if not (name[:1].isalpha() and name.isascii() and name.replace(b" ", b"").isalnum()):
            continue
        unit = int.from_bytes(record[ram.RECORD_UNIT:ram.RECORD_UNIT + 2], "little")
        slots = [int.from_bytes(record[ram.RECORD_TECHNIQUES + 2 * i:ram.RECORD_TECHNIQUES + 2 * i + 2], "little")
                 for i in range(ram.TECHNIQUE_SLOTS)]
        for technique in STORY_TECHNIQUES:
            if technique.unit != unit:
                continue
            received = TECHNIQUE_ID_BASE + technique.code in received_ids
            first, last = technique.story_flags
            if technique.code in slots and not received and first <= story_flag <= last:
                slot = slots.index(technique.code)
                writes.append((start + ram.RECORD_TECHNIQUES + 2 * slot, bytes(2)))
                slots[slot] = 0
            elif received and technique.code not in slots and 0 in slots:
                slot = slots.index(0)
                writes.append((start + ram.RECORD_TECHNIQUES + 2 * slot, technique.code.to_bytes(2, "little")))
                writes.append((start + ram.RECORD_TECHNIQUE_FLAGS + slot, bytes(1)))
                slots[slot] = technique.code
    return writes


def newly_opened(before: bytes, after: bytes, numbers: Iterable[int]) -> list[int]:
    return [number for number in numbers if chest_opened(after, number) and not chest_opened(before, number)]


def given_amount(contents: Contents, before: Snapshot, after: Snapshot) -> int:
    """How much of `contents` the game added between two readings."""
    if contents.points:
        return after.points[contents.points] - before.points[contents.points]
    return after.inventory[contents.item] - before.inventory[contents.item]


def received_writes(snapshot: Snapshot, received_ids: list[int]) -> tuple[dict[int, int], dict[str, int]]:
    """(inventory slot -> new quantity, points kind -> new total) once every item after the first `counter` received is
    added."""
    quantities: dict[int, int] = {}
    points: dict[str, int] = {}
    for ap_id in received_ids[snapshot.counter:]:
        if ap_id in POINTS_BY_ID:
            kind, amount = POINTS_BY_ID[ap_id]
            points[kind] = min(points.get(kind, snapshot.points[kind]) + amount, ram.POINTS_CAP)
        elif ap_id - TECHNIQUE_ID_BASE in STORY_TECHNIQUE_CODES:
            continue  # written in the player's record by sync_story_techniques
        elif ap_id == PROGRESSIVE_CHAPTER_ID:
            continue  # nothing in the game: hold_chapters counts them
        elif 0 < ap_id < len(snapshot.inventory):
            quantities[ap_id] = min(quantities.get(ap_id, snapshot.inventory[ap_id]) + 1, ram.ITEM_CAP)
        else:
            logger.warning(f"Received an unknown item ID {ap_id}, skipped")
    return quantities, points


def chapter_items(ctx: BizHawkClientContext) -> int:
    return sum(1 for network_item in ctx.items_received if network_item.item == PROGRESSIVE_CHAPTER_ID)


class InazumaElevenClient(BizHawkClient):
    game = GAME_NAME
    system = "NDS"
    patch_suffix = PATCH_FILE_ENDING

    def __init__(self) -> None:
        super().__init__()
        self.at = ram.FRENCH
        """Addresses of the release being played (validate_rom)."""
        self.previous: Snapshot | None = None
        self.pending: list[int] = []
        """Chests opened on this map whose original item has not been taken back yet."""
        self.sent_to_tracker: dict[str, str | int] = {}
        """Data storage key -> last value sent (sent again after a return to the title screen)."""
        self.death = DeathTracker()
        self.previous_death_link = 0.0
        self.code = b"YEEF"
        self.chest_text_seen: tuple | None = None
        """What the chest message was last chosen from: nothing is changed while the player stands still."""
        self.scouted: tuple | None = None

    async def validate_rom(self, ctx: BizHawkClientContext) -> bool:
        try:
            header = (await bizhawk.read(ctx.bizhawk_ctx, [(ram.ROM_HEADER_COPY, 0x20, ram.MAIN_RAM)]))[0]
        except bizhawk.RequestFailedError:
            return False
        at = release_of(header)
        if at is None:
            return False
        self.at = at
        self.code = next(code for code, release in ram.RELEASES.items() if release == at)
        self.death = DeathTracker()  # a new game: nothing seen yet
        self.chest_text_seen = None
        ctx.game = self.game
        ctx.items_handling = 0b111  # every item comes from the server, own world included (chests are taken back)
        ctx.want_slot_data = True
        ctx.watcher_timeout = 0.5
        return True

    async def read_snapshot(self, ctx: BizHawkClientContext) -> Snapshot:
        values = await bizhawk.read(
            ctx.bizhawk_ctx, [
            (self.at.current_map, 8, ram.MAIN_RAM),
            (self.at.story_flag, 4, ram.MAIN_RAM),
            (self.at.milestone_counter, 4, ram.MAIN_RAM),
            (self.at.opened_chests, ram.OPENED_CHESTS_SIZE, ram.MAIN_RAM),
            (self.at.inventory, ram.INVENTORY_SIZE, ram.MAIN_RAM),
            (self.at.motivation_points, 8, ram.MAIN_RAM),
            (self.at.received_items_counter, 4, ram.MAIN_RAM),
            (self.at.friendly_matches, ram.FRIENDLY_MATCHES_SIZE, ram.MAIN_RAM),
            (self.at.top_matches, ram.TOP_MATCHES_SIZE, ram.MAIN_RAM),
            (self.at.challenge_wins, 4, ram.MAIN_RAM),
            (self.at.roster, ram.ROSTER_SIZE, ram.MAIN_RAM),
        ])
        (map_code, story_flag, milestones, chests, inventory, points, counter, friendlies, top, challenges,
         roster) = values
        flag = int.from_bytes(story_flag, "little")
        return Snapshot(map_code, flag, int.from_bytes(milestones, "little"), chests,
                        inventory, {"Motivation Points": int.from_bytes(points[:4], "little"),
                                    "Friendship Points": int.from_bytes(points[4:], "little")},
                        int.from_bytes(counter, "little"), friendlies, top,
                        club_challenges(int.from_bytes(challenges, "little"), flag), recruited(roster), roster)

    async def game_watcher(self, ctx: BizHawkClientContext) -> None:
        if ctx.server is None or ctx.server.socket.closed or ctx.slot is None:
            return
        try:
            await self.set_exp_multiplier(ctx)
            snapshot = await self.read_snapshot(ctx)
            if not in_game(snapshot.map_code):
                self.previous, self.pending, self.sent_to_tracker = None, [], {}
                self.death.on_title_screen()
                return

            new_checks = done_locations(snapshot, ctx.server_locations) - ctx.locations_checked
            if new_checks:
                ctx.locations_checked |= new_checks
                await ctx.check_locations(new_checks)
                await self.tell_found_items(ctx, new_checks)

            snapshot = await self.take_back_original_items(ctx, snapshot)
            await self.scout(ctx)
            await self.set_chest_text(ctx, snapshot)
            if (ctx.slot_data or {}).get("shop_checks"):
                snapshot = await self.check_shop(ctx, snapshot)
                await self.set_shop_names(ctx, snapshot)

            slot_data = ctx.slot_data or {}
            goal = (slot_data.get("goal_story_flag", 0), slot_data.get("goal_top_match", 0))
            if not ctx.finished_game and goal_reached(snapshot, *goal):
                await ctx.send_msgs([{"cmd": "StatusUpdate", "status": ClientStatus.CLIENT_GOAL}])
                ctx.finished_game = True

            snapshot = await self.give_items(ctx, snapshot)
            if (ctx.slot_data or {}).get("story_techniques"):
                await self.sync_story_techniques(ctx, snapshot)
            # A seed generated before the option has no value: the story is not held.
            if (ctx.slot_data or {}).get("progressive_chapters"):
                snapshot = await self.hold_chapters(ctx, snapshot)
            await self.send_to_tracker(ctx, snapshot)
            snapshot = await self.handle_death_link(ctx, snapshot)
            self.previous = snapshot
        except bizhawk.RequestFailedError:
            pass

    async def set_exp_multiplier(self, ctx: BizHawkClientContext) -> None:
        """Option exp_multiplier (experience.py). Checked at every pass: a reboot puts the original code back. A seed
        without the option gets the original, in case another seed was played since the last reboot."""
        percent = (ctx.slot_data or {}).get("exp_multiplier", 100)
        found = await bizhawk.read(ctx.bizhawk_ctx, [(address, 4, ram.MAIN_RAM) for address in ram.EXP_GAIN_CODE])
        stale = [(address, current) for address, current in zip(ram.EXP_GAIN_CODE, found)
                 if needs_patch(current, percent)]
        if not stale:
            return
        if await bizhawk.guarded_write(ctx.bizhawk_ctx,
                                       [(address, exp_word(percent), ram.MAIN_RAM) for address, _ in stale],
                                       [(address, current, ram.MAIN_RAM) for address, current in stale]):
            logger.info(f"Experience from matches and challenges: x{percent / 100:g}.")

    async def scout(self, ctx: BizHawkClientContext) -> None:
        """Ask once what the chests and shop goods of the slot hold, to name it in the game (no hint is made)."""
        locations = sorted(location for location in ctx.server_locations
                           if location - CHEST_ID_BASE in CHEST_CONTENTS or location in SHOP_LOCATIONS)
        if self.scouted != (ctx.seed_name, ctx.slot) and locations:
            await ctx.send_msgs([{"cmd": "LocationScouts", "create_as_hint": 0, "locations": locations}])
            self.scouted = (ctx.seed_name, ctx.slot)

    def room_goods(self, ctx: BizHawkClientContext, map_code: bytes) -> dict[int, int]:
        """Item number -> location, for the goods that are checks in the shop of this room."""
        room = map_code[:7].decode()
        return {good.item: location for location, good in SHOP_LOCATIONS.items()
                if good.map == room and location in ctx.server_locations}

    def open_goods(self, ctx: BizHawkClientContext, map_code: bytes) -> dict[int, int]:
        """The goods of this room still to check."""
        done = ctx.checked_locations | ctx.locations_checked
        return {item: location for item, location in self.room_goods(ctx, map_code).items() if location not in done}

    async def check_shop(self, ctx: BizHawkClientContext, snapshot: Snapshot) -> Snapshot:
        """Send the check of a good bought since the last pass in this room, and take one copy back (shops.py)."""
        before = self.previous
        if before is None or before.map_code != snapshot.map_code:
            return snapshot
        spent = before.points["Motivation Points"] - snapshot.points["Motivation Points"]
        inventory = bytearray(snapshot.inventory)
        for item, location in self.open_goods(ctx, snapshot.map_code).items():
            if not bought(PRICES[item], spent, inventory[item] - before.inventory[item]):
                continue
            slot = self.at.inventory + item
            if not await bizhawk.guarded_write(ctx.bizhawk_ctx,
                                               [(slot, bytes((inventory[item] - 1,)), ram.MAIN_RAM)],
                                               [(slot, bytes((inventory[item],)), ram.MAIN_RAM)]):
                continue
            inventory[item] -= 1
            ctx.locations_checked.add(location)
            await ctx.check_locations({location})
            await self.tell_found_items(ctx, {location})
        return snapshot._replace(inventory=bytes(inventory))

    async def set_shop_names(self, ctx: BizHawkClientContext, snapshot: Snapshot) -> None:
        """In a shop's room, name each good still to check after what it sends and mark those already bought;
        elsewhere, give back its own name."""
        table = int.from_bytes((await bizhawk.read(
            ctx.bizhawk_ctx, [(self.at.item_table_pointer, 4, ram.MAIN_RAM)]))[0], "little") - ram.DS_MAIN_RAM
        originals = ORIGINAL_NAMES[self.code]
        if not 0 <= table < ram.DS_MAIN_RAM_SIZE - ram.ITEM_RECORD_SIZE * ram.INVENTORY_SIZE:
            return
        records = await bizhawk.read(ctx.bizhawk_ctx, [
            (table + ram.ITEM_RECORD_SIZE * item, ram.ITEM_RECORD_SIZE, ram.MAIN_RAM) for item in originals])
        goods, offers = self.room_goods(ctx, snapshot.map_code), self.open_goods(ctx, snapshot.map_code)
        writes = []
        for item, record in zip(originals, records):
            if int.from_bytes(record[ram.ITEM_PRICE:ram.ITEM_PRICE + 2], "little") != PRICES[item]:
                return  # not the table we know
            found = ctx.locations_info.get(offers.get(item, 0))
            if item in goods and item not in offers:
                name = bought_name(originals[item])
            elif found is None:
                name = name_field(originals[item])
            else:
                other = None if ctx.slot_concerns_self(found.player) else ctx.player_names[found.player]
                name = offer_name(ctx.item_names.lookup_in_slot(found.item, found.player), other)
            if record[:ram.ITEM_NAME_SIZE] != name:
                writes.append((table + ram.ITEM_RECORD_SIZE * item, name, ram.MAIN_RAM))
        if writes:
            await bizhawk.write(ctx.bizhawk_ctx, writes)

    async def set_chest_text(self, ctx: BizHawkClientContext, snapshot: Snapshot) -> None:
        """Near a closed chest, the game's reward messages say what the chest really holds (chest_text.py)."""
        chests = {location - CHEST_ID_BASE for location in ctx.server_locations
                  if location - CHEST_ID_BASE in CHEST_CONTENTS}
        release = ram.CHEST_TEXTS[self.code]
        characters, pointers = await bizhawk.read(ctx.bizhawk_ctx, [
            (self.at.characters, ram.CHARACTER_SIZE * ram.CHARACTER_COUNT, ram.MAIN_RAM),
            (release.pointers, 4 * len(release.originals), ram.MAIN_RAM)])
        ours, originals = pointer_bytes(release, True), pointer_bytes(release, False)
        if pointers not in (ours, originals):  # not the code we know
            return
        chapter = chapter_of(snapshot.story_flag, snapshot.milestones)
        position = player_position(characters, chapter == POST_GAME_CHAPTER)
        # The message is made when the chest opens: while the player stands still, it is left as it is.
        seen = (snapshot.map_code, position, len(ctx.locations_info))
        if seen == self.chest_text_seen:
            return
        number = chest_in_reach(snapshot.map_code[:7].decode(), position, snapshot.chests, chapter, chests)
        found = None if number is None else ctx.locations_info.get(CHEST_ID_BASE + number)
        if found is None:
            writes = [(release.pointers, originals, ram.MAIN_RAM)] if pointers != originals else []
        else:
            other = None if ctx.slot_concerns_self(found.player) else ctx.player_names[found.player]
            text = message(WORDS[self.code], ctx.item_names.lookup_in_slot(found.item, found.player), other,
                           release.buffer_size)
            writes = [(release.buffer, text, ram.MAIN_RAM), (release.pointers, ours, ram.MAIN_RAM)]
        if writes and not await bizhawk.guarded_write(ctx.bizhawk_ctx, writes,
                                                      [(release.pointers, pointers, ram.MAIN_RAM)]):
            return
        self.chest_text_seen = seen

    def death_link_on(self, ctx: BizHawkClientContext) -> bool:
        return bool((ctx.slot_data or {}).get("death_link"))

    async def send_death(self, ctx: BizHawkClientContext) -> None:
        await ctx.send_death(f"{ctx.player_names[ctx.slot]} lost a match.")
        self.previous_death_link = ctx.last_death_link

    async def handle_death_link(self, ctx: BizHawkClientContext, snapshot: Snapshot) -> Snapshot:
        """Option death_link (death.py): send a death for a lost match, apply a received one."""
        if not self.death_link_on(ctx):
            return snapshot
        # A seed generated before the option has no value: points, the default.
        points_penalty = not (ctx.slot_data or {}).get("death_link_penalty", DeathLinkPenalty.option_points)
        if "DeathLink" not in ctx.tags:
            await ctx.update_death_link(True)
            self.previous_death_link = ctx.last_death_link
        if self.previous_death_link != ctx.last_death_link:
            self.previous_death_link = ctx.last_death_link
            self.death.receive()
            outside = "20% of your points" if points_penalty else "and go back to your last save"
            logger.info(f"DeathLink: you lose the match being played, or else {outside}.")
        at = self.at
        phase, goals, pending, clock, losses, opponent, busy, step = await bizhawk.read(ctx.bizhawk_ctx, [
            (at.match_phase, 1, ram.MAIN_RAM), (at.match_goals, 2, ram.MAIN_RAM),
            (at.friendly_pending, 4, ram.MAIN_RAM), (at.match_time, 4, ram.MAIN_RAM),
            (at.challenge_losses, 4, ram.MAIN_RAM), (at.challenge_opponent, 2, ram.MAIN_RAM),
            (at.scene_busy, 4, ram.MAIN_RAM), (at.scene_step, 4, ram.MAIN_RAM)])
        state = match_state(phase, goals, pending, clock, snapshot.map_code, snapshot.story_flag, losses, opponent,
                            busy + step)
        send, action = self.death.in_game(state, points_penalty)
        if send:
            await self.send_death(ctx)
        if action is None:
            return snapshot
        if action == "points":
            return await self.take_points(ctx, snapshot)
        writes = lose_writes(at, state) if action == "lose" else reset_writes(at)
        guards = [(at.current_map, snapshot.map_code, ram.MAIN_RAM), (at.match_phase, phase, ram.MAIN_RAM)]
        if action == "reset":  # a scene may have started since the reading
            guards += [(at.scene_busy, busy, ram.MAIN_RAM), (at.scene_step, step, ram.MAIN_RAM)]
        if await bizhawk.guarded_write(ctx.bizhawk_ctx, [(address, data, ram.MAIN_RAM) for address, data in writes],
                                       guards) and action == "reset":
            await bizhawk.display_message(ctx.bizhawk_ctx, "DeathLink: back to your last save")
        elif action == "reset":
            self.death.receive()  # the game moved on before the write: try again at the next pass
        return snapshot

    async def take_points(self, ctx: BizHawkClientContext, snapshot: Snapshot) -> Snapshot:
        """The points penalty of a received death: 20% of each kind, said in BizHawk."""
        left = {kind: points_left(total) for kind, total in snapshot.points.items()}
        lost = {kind: snapshot.points[kind] - left[kind] for kind in left}
        addresses = points_addresses(self.at)
        guards = [(self.at.current_map, snapshot.map_code, ram.MAIN_RAM)]
        guards += [(addresses[kind], total.to_bytes(4, "little"), ram.MAIN_RAM)
                   for kind, total in snapshot.points.items()]
        writes = [(addresses[kind], total.to_bytes(4, "little"), ram.MAIN_RAM) for kind, total in left.items()]
        if not await bizhawk.guarded_write(ctx.bizhawk_ctx, writes, guards):
            self.death.receive()  # the points changed before the write: try again at the next pass
            return snapshot
        # Short: BizHawk cuts what is wider than its window.
        parts = [f"-{amount} {kind.removesuffix(' Points')}" for kind, amount in lost.items()]
        message = "DeathLink: " + ", ".join(parts)
        logger.info(message)
        await bizhawk.display_message(ctx.bizhawk_ctx, message)
        return snapshot._replace(points=left)

    async def sync_story_techniques(self, ctx: BizHawkClientContext, snapshot: Snapshot) -> None:
        """Option story_techniques: take a story technique back, or give it once received (technique_writes)."""
        size = ram.PLAYER_RECORD_SIZE * ram.PLAYER_RECORD_COUNT
        records = (await bizhawk.read(ctx.bizhawk_ctx, [(self.at.player_records, size, ram.MAIN_RAM)]))[0]
        received = {network_item.item for network_item in ctx.items_received}
        writes = technique_writes(records, received, snapshot.story_flag)
        if not writes:
            return
        guards = [(self.at.current_map, snapshot.map_code, ram.MAIN_RAM)]
        guards += [(self.at.player_records + offset, records[offset:offset + len(data)], ram.MAIN_RAM)
                   for offset, data in writes]
        await bizhawk.guarded_write(ctx.bizhawk_ctx, [(self.at.player_records + offset, data, ram.MAIN_RAM)
                                                      for offset, data in writes], guards)

    async def hold_chapters(self, ctx: BizHawkClientContext, snapshot: Snapshot) -> Snapshot:
        """Option progressive_chapters (chapters.py): hold the story at the start of a chapter, release it once its
        item is received. Never while a scene runs."""
        received = chapter_items(ctx)
        change = story_flag_to_write(snapshot.story_flag, received, (ctx.slot_data or {}).get("goal_chapter", 0))
        if change is None:
            return snapshot
        story_flag, chapter, locked = change
        idle = bytes(4)
        guards = [(self.at.current_map, snapshot.map_code, ram.MAIN_RAM),
                  (self.at.story_flag, snapshot.story_flag.to_bytes(4, "little"), ram.MAIN_RAM),
                  (self.at.scene_busy, idle, ram.MAIN_RAM), (self.at.scene_step, idle, ram.MAIN_RAM)]
        writes = [(self.at.story_flag, story_flag.to_bytes(4, "little"), ram.MAIN_RAM)]
        if not await bizhawk.guarded_write(ctx.bizhawk_ctx, writes, guards):
            return snapshot  # a scene is running: try again at the next pass
        # Short: BizHawk cuts what is wider than its window.
        message = f"Chapter {chapter} locked: find the item" if locked else f"Chapter {chapter} open: go back there"
        logger.info(f"Chapter {chapter} waits for a Progressive Chapter item." if locked else
                    f"Chapter {chapter} is open: go to your objective (leave the place first if you are there).")
        await bizhawk.display_message(ctx.bizhawk_ctx, message)
        return snapshot._replace(story_flag=story_flag)

    async def send_to_tracker(self, ctx: BizHawkClientContext, snapshot: Snapshot) -> None:
        """Store the current map and chapter in the server's data storage when they change, for the PopTracker pack."""
        values = {"map": snapshot.map_code.rstrip(b"\0").decode("ascii"),
                  "chapter": chapter_of(snapshot.story_flag, snapshot.milestones)}
        if (ctx.slot_data or {}).get("progressive_chapters"):
            values["chapter"] = reachable_chapter(values["chapter"], chapter_items(ctx))
        keys = tracker_keys(ctx.team, ctx.slot)
        for name, value in values.items():
            if self.sent_to_tracker.get(keys[name]) != value:
                await ctx.send_msgs([{"cmd": "Set", "key": keys[name], "default": value, "want_reply": False,
                                      "operations": [{"operation": "replace", "value": value}]}])
                self.sent_to_tracker[keys[name]] = value

    async def tell_found_items(self, ctx: BizHawkClientContext, location_ids: set[int]) -> None:
        """Say in BizHawk what each new check held and for whom: the game itself shows its original item."""
        if not ctx.locations_info:
            await ctx.send_msgs([{"cmd": "LocationScouts", "locations": sorted(ctx.server_locations),
                                  "create_as_hint": 0}])
            return
        for location_id in sorted(location_ids):
            item = ctx.locations_info.get(location_id)
            if item is None:
                continue
            name = ctx.item_names.lookup_in_slot(item.item, item.player)
            if item.player == ctx.slot:
                await bizhawk.display_message(ctx.bizhawk_ctx, f"Found your {name}")
            else:
                await bizhawk.display_message(ctx.bizhawk_ctx, f"Sent {name} to {ctx.player_names[item.player]}")

    async def take_back_original_items(self, ctx: BizHawkClientContext, snapshot: Snapshot) -> Snapshot:
        """A chest of this seed still gives its original item: remove it once the game has added it. Chests opened
        while the client was away keep their item (nothing tells them apart from the player's own items)."""
        previous = self.previous
        if previous is None or previous.map_code != snapshot.map_code:
            self.pending = []
            return snapshot
        watched = [location_id - CHEST_ID_BASE for location_id in ctx.server_locations
                   if location_id - CHEST_ID_BASE in CHEST_CONTENTS]
        self.pending += newly_opened(previous.chests, snapshot.chests, watched)
        inventory = bytearray(snapshot.inventory)
        points = dict(snapshot.points)
        taken: list[int] = []
        for number in self.pending:
            contents = CHEST_CONTENTS[number]
            if given_amount(contents, previous, snapshot) < contents.quantity:
                continue  # not given yet (the item comes when the message closes)
            if contents.points:
                points[contents.points] -= contents.quantity
            else:
                inventory[contents.item] -= contents.quantity
            taken.append(number)
        if not taken:
            return snapshot
        writes, guards = [], [(self.at.current_map, snapshot.map_code, ram.MAIN_RAM)]
        addresses = points_addresses(self.at)
        for kind, total in points.items():
            if total != snapshot.points[kind]:
                writes.append((addresses[kind], total.to_bytes(4, "little"), ram.MAIN_RAM))
                guards.append((addresses[kind], snapshot.points[kind].to_bytes(4, "little"), ram.MAIN_RAM))
        for slot in {CHEST_CONTENTS[number].item for number in taken if not CHEST_CONTENTS[number].points}:
            writes.append((self.at.inventory + slot, [inventory[slot]], ram.MAIN_RAM))
            guards.append((self.at.inventory + slot, [snapshot.inventory[slot]], ram.MAIN_RAM))
        if not await bizhawk.guarded_write(ctx.bizhawk_ctx, writes, guards):
            return snapshot
        self.pending = [number for number in self.pending if number not in taken]
        return snapshot._replace(inventory=bytes(inventory), points=points)

    async def give_items(self, ctx: BizHawkClientContext, snapshot: Snapshot) -> Snapshot:
        """Add every item received since the last time and store how many were given in the save (D32)."""
        received = [network_item.item for network_item in ctx.items_received]
        if snapshot.counter >= len(received):
            return snapshot
        quantities, points = received_writes(snapshot, received)
        writes = [(self.at.inventory + slot, [quantity], ram.MAIN_RAM) for slot, quantity in quantities.items()]
        guards = [(self.at.inventory + slot, [snapshot.inventory[slot]], ram.MAIN_RAM) for slot in quantities]
        addresses = points_addresses(self.at)
        for kind, total in points.items():
            writes.append((addresses[kind], total.to_bytes(4, "little"), ram.MAIN_RAM))
            guards.append((addresses[kind], snapshot.points[kind].to_bytes(4, "little"), ram.MAIN_RAM))
        writes.append((self.at.received_items_counter, len(received).to_bytes(4, "little"), ram.MAIN_RAM))
        guards += [(self.at.received_items_counter, snapshot.counter.to_bytes(4, "little"), ram.MAIN_RAM),
                   (self.at.current_map, snapshot.map_code, ram.MAIN_RAM)]
        if not await bizhawk.guarded_write(ctx.bizhawk_ctx, writes, guards):
            return snapshot
        for ap_id in received[snapshot.counter:]:
            await bizhawk.display_message(ctx.bizhawk_ctx, f"Received {ITEM_NAMES.get(ap_id, ap_id)}")
        inventory = bytearray(snapshot.inventory)
        for slot, quantity in quantities.items():
            inventory[slot] = quantity
        return snapshot._replace(inventory=bytes(inventory), points={**snapshot.points, **points},
                                 counter=len(received))
