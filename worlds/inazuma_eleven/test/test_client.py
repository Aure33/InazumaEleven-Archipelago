import asyncio
import struct
import unittest
from types import SimpleNamespace
from unittest.mock import AsyncMock, patch

from .. import ram
from ..client import (CHEST_CONTENTS, Contents, InazumaElevenClient, Snapshot, chapter_of, club_challenges, done_locations, given_amount, goal_reached,
                      in_game, newly_opened, received_writes, recruited, release_of, technique_writes, tracker_keys)
from ..chest_text import WORDS, chest_in_reach, message, player_position
from ..experience import EXP_WORDS, exp_word, needs_patch
from ..items import ITEM_NAME_TO_ID
from ..location_data import CHEST_POSITIONS, CHESTS
from ..locations import CHEST_ID_BASE, LOCATION_NAME_TO_ID, MILESTONE_ID_BASE, SHOP_GOODS, shop_location_id
from ..options import ExpMultiplier
from ..shops import ORIGINAL_NAMES, PRICES, bought, offer_name
from ..techniques import TECHNIQUE_ID_BASE


def snapshot(**changes) -> Snapshot:
    base = Snapshot(b"mr01b04\0", 1000, 0, bytes(ram.OPENED_CHESTS_SIZE), bytes(ram.INVENTORY_SIZE),
                    {"Motivation Points": 0, "Friendship Points": 0}, 0)
    return base._replace(**changes)


def with_chest(number: int) -> bytes:
    chests = bytearray(ram.OPENED_CHESTS_SIZE)
    chests[number // 8] |= 1 << (number % 8)
    return bytes(chests)


def characters(*records: tuple[int, int, int]) -> bytes:
    """(x, z, number) per character."""
    table = bytearray(ram.CHARACTER_SIZE * ram.CHARACTER_COUNT)
    for index, (x, z, number) in enumerate(records):
        struct.pack_into("<3i", table, index * ram.CHARACTER_SIZE, x, 0, z)
        struct.pack_into("<H", table, index * ram.CHARACTER_SIZE + ram.CHARACTER_NUMBER, number)
    return bytes(table)


class TestChestText(unittest.TestCase):
    def test_mark_is_the_first_character_until_the_end(self) -> None:
        table = characters((5, 6, 1501), (7, 8, ram.MARK_NUMBER))
        self.assertEqual((5, 6), player_position(table, ended=False))
        self.assertEqual((7, 8), player_position(table, ended=True))

    def test_the_nearest_closed_chest_of_the_map(self) -> None:
        chest = CHESTS[0]
        x, z = CHEST_POSITIONS[chest.number][chest.map]
        closed = bytes(ram.OPENED_CHESTS_SIZE)
        wanted = {chest.number}
        self.assertEqual(chest.number, chest_in_reach(chest.map, (x, z + 3000), closed, 11, wanted))
        self.assertIsNone(chest_in_reach(chest.map, (x, z + 30_000), closed, 11, wanted))
        self.assertIsNone(chest_in_reach(chest.map, (x, z), with_chest(chest.number), 11, wanted))
        self.assertIsNone(chest_in_reach(chest.map, (x, z), closed, chest.chapter - 1, wanted))
        self.assertIsNone(chest_in_reach("mr99x99", (x, z), closed, 11, wanted))

    def test_the_message_fits_its_room(self) -> None:
        self.assertEqual(b"Item found:\nGym key!\0", message(WORDS[b"YEEP"], "Gym key", None, 120))
        self.assertEqual(b"Item found:\nSenzu Bean\nfor Goku!\0", message(WORDS[b"YEEP"], "Senzu Bean", "Goku", 120))
        self.assertEqual(b"Vous obtenez:\nShield\npour Goku!\0", message(WORDS[b"YEEF"], "Shield", "Goku", 160))
        self.assertEqual(b"Has conseguido:\nShield\npara Goku!\0", message(WORDS[b"YEES"], "Shield", "Goku", 150))
        long = message(WORDS[b"YEEP"], "A very long item name that goes on and on % é forever " * 3, "Name" * 20, 120)
        self.assertLessEqual(len(long), 120)
        self.assertNotIn(b"%", long)
        self.assertTrue(all(len(line) <= 31 for line in long.rstrip(b"\0").split(b"\n")))

    def test_every_chest_has_a_position_and_every_release_a_message(self) -> None:
        self.assertEqual([], [data.name for data in CHESTS if data.map not in CHEST_POSITIONS.get(data.number, {})])
        self.assertEqual(set(ram.RELEASES), set(ram.CHEST_TEXTS))
        self.assertEqual(set(ram.RELEASES), set(WORDS))


class TestExperience(unittest.TestCase):
    def test_every_choice_has_its_instruction(self) -> None:
        self.assertEqual(set(ExpMultiplier.name_lookup), set(EXP_WORDS))

    def test_only_known_code_is_replaced(self) -> None:
        self.assertTrue(needs_patch(exp_word(100), 150))
        self.assertTrue(needs_patch(exp_word(500), 100))  # another seed was played: back to the game's own
        self.assertFalse(needs_patch(exp_word(150), 150))
        self.assertFalse(needs_patch(exp_word(100), 100))
        self.assertFalse(needs_patch(bytes(4), 150))


class TestReading(unittest.TestCase):
    def test_title_screen_is_not_in_game(self) -> None:
        self.assertTrue(in_game(b"mr01b04\0"))
        self.assertFalse(in_game(bytes(8)))

    def test_opened_chest_is_a_check(self) -> None:
        location = CHEST_ID_BASE + 13
        self.assertEqual({location}, done_locations(snapshot(chests=with_chest(13)), {location, CHEST_ID_BASE + 14}))

    def test_milestones_follow_the_counter(self) -> None:
        reached = done_locations(snapshot(milestones=110), {MILESTONE_ID_BASE + n for n in (101, 105, 110, 115)})
        self.assertEqual({MILESTONE_ID_BASE + n for n in (101, 105, 110)}, reached)

    def test_matches_follow_story_flag(self) -> None:
        sumo = LOCATION_NAME_TO_ID["Sumo Club Challenge"]
        self.assertEqual(set(), done_locations(snapshot(story_flag=1127), {sumo}))  # lost: 1127
        self.assertEqual({sumo}, done_locations(snapshot(story_flag=1130), {sumo}))

    def test_friendly_ranks_follow_the_best_grade(self) -> None:
        names = ("Friendly Match - Occult", "Friendly Match - Occult (Rank A)", "Friendly Match - Occult (Rank S)")
        win, rank_a, rank_s = (LOCATION_NAME_TO_ID[name] for name in names)
        table = bytearray(ram.FRIENDLY_MATCHES_SIZE)
        # One win, then the rank in the low bits: B, A, S (the values the game writes), and no win at all.
        for value, expected in ((32 + 4, {win}), (32 + 8, {win, rank_a}), (64 + 12, {win, rank_a, rank_s}),
                                (32 + 16, {win}), (12, set())):
            table[2:4] = value.to_bytes(2, "little")
            self.assertEqual(expected, done_locations(snapshot(friendlies=bytes(table)), {win, rank_a, rank_s}), value)

    def test_top_match_ranks_follow_the_best_grade(self) -> None:
        win = LOCATION_NAME_TO_ID["Top Match - Fallen Zeus"]
        rank_a = LOCATION_NAME_TO_ID["Top Match - Fallen Zeus (Rank A)"]
        rank_s = LOCATION_NAME_TO_ID["Top Match - Fallen Zeus (Rank S)"]
        table = bytearray(ram.TOP_MATCHES_SIZE)
        table[38:40] = (32 + 8).to_bytes(2, "little")  # node 19
        self.assertEqual({win, rank_a}, done_locations(snapshot(top_matches=bytes(table)), {win, rank_a, rank_s}))

    def test_friendly_matches_follow_the_win_count(self) -> None:
        occult, wild = LOCATION_NAME_TO_ID["Friendly Match - Occult"], LOCATION_NAME_TO_ID["Friendly Match - Wild"]
        table = bytearray(ram.FRIENDLY_MATCHES_SIZE)
        table[2:4] = (44).to_bytes(2, "little")  # Occult (games.dat 34): 1 win, grade 12, as seen in game
        table[4:6] = (12).to_bytes(2, "little")  # a grade without a win is not a win
        self.assertEqual({occult}, done_locations(snapshot(friendlies=bytes(table)), {occult, wild}))
        self.assertEqual(set(), done_locations(snapshot(), {occult}))

    def test_top_matches_and_inazuma_08(self) -> None:
        woods, pick = LOCATION_NAME_TO_ID["Top Match - The Woods"], LOCATION_NAME_TO_ID["Top Match - FF Regional Pick A"]
        table = bytearray(ram.TOP_MATCHES_SIZE)
        table[2:4] = (44).to_bytes(2, "little")  # node 1, FF Regional Pick A: the value of the real win seen in game
        self.assertEqual({pick}, done_locations(snapshot(top_matches=bytes(table)), {pick, woods}))
        self.assertFalse(goal_reached(snapshot(top_matches=bytes(table), milestones=255), 0, [9]))
        table[18:20] = (44).to_bytes(2, "little")  # node 9, Inazuma 08
        self.assertTrue(goal_reached(snapshot(top_matches=bytes(table)), 0, [9]))
        # Both branches: Inazuma 08 alone is not enough, Fallen Zeus (node 19) is needed too.
        self.assertFalse(goal_reached(snapshot(top_matches=bytes(table)), 0, [9, 19]))
        table[38:40] = (44).to_bytes(2, "little")
        self.assertTrue(goal_reached(snapshot(top_matches=bytes(table)), 0, [9, 19]))

    def test_challenge_tiers(self) -> None:
        one, three = LOCATION_NAME_TO_ID["Win 1 Challenge"], LOCATION_NAME_TO_ID["Win 3 Challenges"]
        self.assertEqual(set(), done_locations(snapshot(challenge_wins=0), {one, three}))
        self.assertEqual({one}, done_locations(snapshot(challenge_wins=2), {one, three}))
        self.assertEqual({one, three}, done_locations(snapshot(challenge_wins=3), {one, three}))

    def test_story_mini_matches_are_not_challenges(self) -> None:
        # First multiworld (#89): the rugby mini-match of the prologue set the counter to 1 at StoryFlag 1024.
        self.assertEqual(0, club_challenges(1, 1024))
        # Black Suit Mystery won in chapter 6 (6160): nine story mini-matches up to it.
        self.assertEqual(0, club_challenges(9, 6160))
        self.assertEqual(3, club_challenges(12, 6160))
        # After the end StoryFlag goes back to 10135 (C42): all ten are behind.
        self.assertEqual(5, club_challenges(15, 10135))
        # Until a story mini-match is won the count is one short, never one too many.
        self.assertEqual(0, club_challenges(0, 1020))

    def test_recruit_tiers(self) -> None:
        roster = bytearray(ram.ROSTER_SIZE)
        for record in (1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 29, 568, 1025, 1030):  # the story team at the end
            roster[record // 8] |= 1 << (record % 8)
        self.assertEqual(0, recruited(bytes(roster)))
        for guest in (657, 683):  # guests of the rugby mini-match of the prologue, who stay (#89)
            roster[guest // 8] |= 1 << (guest % 8)
        self.assertEqual(0, recruited(bytes(roster)))
        roster[292 // 8] |= 1 << (292 % 8)  # Kim Arite, recruited in game (C62)
        self.assertEqual(1, recruited(bytes(roster)))
        one, two = LOCATION_NAME_TO_ID["Recruit 1 Player"], LOCATION_NAME_TO_ID["Recruit 2 Players"]
        self.assertEqual({one}, done_locations(snapshot(recruits=recruited(bytes(roster))), {one, two}))

    def test_special_recruits_follow_the_roster(self) -> None:
        peabody = LOCATION_NAME_TO_ID["Paul Peabody became a friend!"]
        staid = LOCATION_NAME_TO_ID["Shaun Staid became a friend!"]
        roster = bytearray(ram.ROSTER_SIZE)
        roster[1026 // 8] |= 1 << (1026 % 8)  # Paul Peabody's record, seen in game (C64)
        self.assertEqual({peabody}, done_locations(snapshot(roster=bytes(roster)), {peabody, staid}))
        self.assertEqual(set(), done_locations(snapshot(), {peabody, staid}))

    def test_goal(self) -> None:
        self.assertFalse(goal_reached(snapshot(story_flag=1140), 2000))
        self.assertTrue(goal_reached(snapshot(story_flag=2000), 2000))
        # Whole story: milestone 255, even once StoryFlag goes back to 10135 after the credits.
        self.assertTrue(goal_reached(snapshot(story_flag=10135, milestones=255), 0))


class TestTakingBack(unittest.TestCase):
    def test_newly_opened(self) -> None:
        self.assertEqual([13], newly_opened(bytes(ram.OPENED_CHESTS_SIZE), with_chest(13), [13, 14]))
        self.assertEqual([], newly_opened(with_chest(13), with_chest(13), [13]))

    def test_given_amount_of_an_item_and_of_points(self) -> None:
        inventory = bytearray(ram.INVENTORY_SIZE)
        inventory[1] = 3
        after = snapshot(inventory=bytes(inventory), points={"Motivation Points": 900, "Friendship Points": 0})
        self.assertEqual(3, given_amount(Contents(1, "", 1), snapshot(), after))
        self.assertEqual(900, given_amount(Contents(0, "Motivation Points", 900), snapshot(), after))

    def test_points_chest_contents(self) -> None:
        self.assertEqual(Contents(0, "Motivation Points", 900), CHEST_CONTENTS[212])


class TestGiving(unittest.TestCase):
    def test_items_after_the_counter_are_added(self) -> None:
        water, key = ITEM_NAME_TO_ID["Mineral water"], ITEM_NAME_TO_ID["Gym key"]
        inventory = bytearray(ram.INVENTORY_SIZE)
        inventory[water] = 2
        quantities, points = received_writes(snapshot(inventory=bytes(inventory), counter=1),
                                             [key, water, water, ITEM_NAME_TO_ID["900 Motivation Points"]])
        self.assertEqual({water: 4}, quantities)  # the key was already given (counter 1)
        self.assertEqual({"Motivation Points": 900}, points)

    def test_caps(self) -> None:
        water = ITEM_NAME_TO_ID["Mineral water"]
        inventory = bytearray(ram.INVENTORY_SIZE)
        inventory[water] = 99
        quantities, points = received_writes(
            snapshot(inventory=bytes(inventory), points={"Motivation Points": 999_500, "Friendship Points": 0}),
            [water, ITEM_NAME_TO_ID["900 Motivation Points"]])
        self.assertEqual({water: 99}, quantities)
        self.assertEqual({"Motivation Points": 999_999}, points)


class TestTracker(unittest.TestCase):
    def test_chapter_of_story_flag(self) -> None:
        self.assertEqual(1, chapter_of(0))  # prologue, before StoryFlag 1000
        self.assertEqual(1, chapter_of(1140))
        self.assertEqual(6, chapter_of(6230))
        self.assertEqual(10, chapter_of(10135))  # back before the final after the credits (research/decisions.md, C42)
        self.assertEqual(11, chapter_of(10135, 255))  # but milestone 255 stays: after the end

    def test_keys_are_per_slot(self) -> None:
        self.assertNotEqual(tracker_keys(0, 1)["map"], tracker_keys(0, 2)["map"])


class TestReleases(unittest.TestCase):
    @staticmethod
    def header(code: bytes, revision: int = 0) -> bytes:
        header = bytearray(0x20)
        header[:0x12] = ram.TITLE + code + ram.MAKER
        header[ram.REVISION_OFFSET] = revision
        return bytes(header)

    def test_french_and_english(self) -> None:
        self.assertEqual(ram.FRENCH, release_of(self.header(b"YEEF")))
        english = release_of(self.header(b"YEEP"))
        self.assertEqual(ram.FRENCH.inventory - 0x560, english.inventory)
        self.assertEqual(ram.FRENCH.story_flag - 0x560, english.story_flag)

    def test_spanish(self) -> None:
        spanish = release_of(self.header(b"YEES"))
        self.assertEqual(ram.FRENCH.inventory - 0x120, spanish.inventory)
        self.assertEqual(ram.FRENCH.item_table_pointer - 0x120, spanish.item_table_pointer)

    def test_other_games_and_revisions(self) -> None:
        self.assertIsNone(release_of(self.header(b"YEEJ")))  # Japanese release: not supported
        self.assertIsNone(release_of(self.header(b"YEEF", revision=1)))
        self.assertIsNone(release_of(bytes(0x20)))


def record(name: bytes, unit: int, slots: tuple[int, ...]) -> bytes:
    data = bytearray(ram.PLAYER_RECORD_SIZE)
    data[:len(name)] = name
    data[ram.RECORD_UNIT:ram.RECORD_UNIT + 2] = unit.to_bytes(2, "little")
    for i, technique in enumerate(slots):
        data[ram.RECORD_TECHNIQUES + 2 * i:ram.RECORD_TECHNIQUES + 2 * i + 2] = technique.to_bytes(2, "little")
    return bytes(data)


class TestStoryTechniques(unittest.TestCase):
    FIRE_TORNADO = TECHNIQUE_ID_BASE + 143

    def test_taken_back_while_the_story_teaches_it(self) -> None:
        records = record(b"Mark Evans", 1, ()) + record(b"Axel Blaze", 10, (143,))
        offset = ram.PLAYER_RECORD_SIZE + ram.RECORD_TECHNIQUES
        self.assertEqual([(offset, bytes(2))], technique_writes(records, set(), 2115))

    def test_left_alone_outside_the_story_range(self) -> None:
        # Learned later, e.g. from the Fire Tornado manual: never removed.
        self.assertEqual([], technique_writes(record(b"Axel Blaze", 10, (143,)), set(), 5000))

    def test_given_once_received(self) -> None:
        writes = technique_writes(record(b"Axel Blaze", 10, (140,)), {self.FIRE_TORNADO}, 5000)
        self.assertEqual([(ram.RECORD_TECHNIQUES + 2, (143).to_bytes(2, "little")),
                          (ram.RECORD_TECHNIQUE_FLAGS + 1, bytes(1))], writes)
        self.assertEqual([], technique_writes(record(b"Axel Blaze", 10, (140, 143)), {self.FIRE_TORNADO}, 5000))

    def test_received_technique_is_not_an_inventory_item(self) -> None:
        self.assertEqual(({}, {}), received_writes(snapshot(), [self.FIRE_TORNADO]))

    def test_unreadable_records_are_skipped(self) -> None:
        self.assertEqual([], technique_writes(record(b"\xe0\x09\x0e\x02", 10, (143,)), set(), 2115))


class TestShops(unittest.TestCase):
    def test_a_purchase_is_points_spent_for_goods_added(self) -> None:
        self.assertTrue(bought(price=250, spent=250, added=1))
        self.assertTrue(bought(price=10, spent=30, added=3))
        self.assertFalse(bought(price=250, spent=0, added=1))  # a chest or a received item
        self.assertFalse(bought(price=250, spent=900, added=0))  # something else was bought

    def test_one_copy_of_several_is_taken_back(self) -> None:
        good = next(iter(SHOP_GOODS.values()))
        location = shop_location_id(good)
        client = InazumaElevenClient()
        client.previous = snapshot(map_code=good.map.encode() + b"\0",
                                   points={"Motivation Points": 10_000, "Friendship Points": 0})
        inventory = bytearray(ram.INVENTORY_SIZE)
        inventory[good.item] = 5
        after = client.previous._replace(inventory=bytes(inventory),
                                         points={"Motivation Points": 10_000 - 5 * good.price, "Friendship Points": 0})
        ctx = SimpleNamespace(bizhawk_ctx=None, checked_locations=set(), locations_checked=set(),
                              server_locations={location}, check_locations=AsyncMock())
        with patch("worlds.inazuma_eleven.client.bizhawk.guarded_write", AsyncMock(return_value=True)) as write, \
                patch.object(client, "tell_found_items", AsyncMock()):
            result = asyncio.run(client.check_shop(ctx, after))
        self.assertEqual(4, result.inventory[good.item])
        self.assertEqual(bytes((4,)), write.call_args.args[1][0][1])
        ctx.check_locations.assert_awaited_once_with({location})

    def test_a_good_is_named_after_its_check(self) -> None:
        self.assertEqual(b"Gym key (Mark)".ljust(32, b"\0"), offer_name("Gym key", "Mark"))
        self.assertEqual(b"Shield (Friend)".ljust(32, b"\0"), offer_name("Shield", "Friend"))
        long = offer_name("Progressive Chapter", "A very long player name")
        self.assertEqual(32, len(long))
        self.assertEqual(0, long[-1])

    def test_each_good_has_its_name_in_both_releases(self) -> None:
        for good in SHOP_GOODS.values():
            self.assertEqual(good.price, PRICES[good.item])
            for names in ORIGINAL_NAMES.values():
                self.assertTrue(0 < len(names[good.item]) < ram.ITEM_NAME_SIZE)

    def test_shop_checks_are_not_read_from_the_save(self) -> None:
        full = Snapshot(b"mr01i01\0", 99999, 255, b"\xff" * 64, b"\0" * 1024, {}, 0)
        self.assertEqual(set(), done_locations(full, [shop_location_id(good) for good in SHOP_GOODS.values()]))
