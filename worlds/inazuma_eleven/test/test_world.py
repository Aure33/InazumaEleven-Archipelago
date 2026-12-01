from collections import Counter

from BaseClasses import ItemClassification

from ..items import DOOR_KEYS, ITEM_NAME_TO_ID, classification
from ..location_data import CHESTS, ITEMS, POINTS
from ..locations import CHEST_ID_BASE, LOCATION_NAME_TO_ID, STORY_MATCHES
from . import InazumaElevenTestBase


def chapter_one() -> list:
    return [data for data in CHESTS if data.chapter == 1]


class TestChapterOne(InazumaElevenTestBase):
    def test_locations_are_the_chapter_one_chests_and_matches(self) -> None:
        names = {location.name for location in self.multiworld.get_locations(self.player) if location.address}
        self.assertEqual({data.name for data in chapter_one()} | set(STORY_MATCHES), names)

    def test_pool_holds_the_chest_contents_and_the_missing_door_keys(self) -> None:
        pool = Counter(item.name for item in self.multiworld.itempool if item.player == self.player)
        for data in chapter_one():
            if data.item not in ITEMS or ITEMS[data.item][1] != "heal":  # heals may give way to the added keys
                self.assertGreaterEqual(pool[data.item], 1, data.item)
        needed = {key for data in chapter_one() for key in data.keys}
        for key in needed:
            self.assertEqual(1, pool[key], key)

    def test_locked_rooms_need_their_keys(self) -> None:
        locked = next(data for data in chapter_one() if data.keys == ("Baseball club key",))
        self.assertFalse(self.can_reach_location(locked.name))
        self.collect_by_name("Baseball club key")
        self.assertTrue(self.can_reach_location(locked.name))

    def test_open_chests_need_nothing(self) -> None:
        for data in chapter_one():
            if not data.keys:
                with self.subTest(data.name):
                    self.assertTrue(self.can_reach_location(data.name))

    def test_goal_is_the_start_of_chapter_two(self) -> None:
        self.assertEqual(2000, self.world.fill_slot_data()["goal_story_flag"])


class TestData(InazumaElevenTestBase):
    run_default_tests = False

    def test_ids_are_unique(self) -> None:
        self.assertEqual(len(ITEM_NAME_TO_ID), len(set(ITEM_NAME_TO_ID.values())))
        self.assertEqual(len(LOCATION_NAME_TO_ID), len(set(LOCATION_NAME_TO_ID.values())))

    def test_chest_ids_carry_the_chest_number(self) -> None:
        for data in CHESTS:
            self.assertEqual(CHEST_ID_BASE + data.number, LOCATION_NAME_TO_ID[data.name])

    def test_every_chest_item_and_key_exists(self) -> None:
        for data in CHESTS:
            self.assertIn(data.item, ITEM_NAME_TO_ID)
            for key in data.keys:
                self.assertIn(key, DOOR_KEYS)
        for key in DOOR_KEYS:
            self.assertIn(key, ITEMS)

    def test_points_and_keys_classification(self) -> None:
        for key in DOOR_KEYS:
            self.assertEqual(ItemClassification.progression, classification(key))
        for name in POINTS:
            self.assertEqual(ItemClassification.filler, classification(name))
