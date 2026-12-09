from collections import Counter

from BaseClasses import ItemClassification, LocationProgressType

from ..items import DOOR_KEYS, ITEM_NAME_TO_ID, TECHNIQUE_ITEMS, classification
from ..location_data import CHESTS, ITEMS, POINTS, STORY_MILESTONES
from ..locations import (CHALLENGES, CHEST_ID_BASE, FRIENDLY_GRADES, FRIENDLY_MATCHES, LOCATION_NAME_TO_ID, SHOP_GOODS,
                         MILESTONE_CHAPTERS, RECRUITS, SIDE_TOP_MATCHES, SPECIAL_RECRUITS, STORY_MATCHES, TOP_GRADES,
                         TOP_MATCHES, included_milestones)
from . import InazumaElevenTestBase


def chapter_one() -> list:
    return [data for data in CHESTS if data.chapter == 1]


def story_chests() -> list:
    """The chests of chapters 1-10: the 5 others only appear after the end (research/decisions.md, C68)."""
    return [data for data in CHESTS if data.chapter <= 10]


class TestWholeStory(InazumaElevenTestBase):
    def test_every_chest_match_and_milestone_but_the_last(self) -> None:
        names = {location.name for location in self.multiworld.get_locations(self.player) if location.address}
        milestones = {title for number, title in STORY_MILESTONES if number != 255}
        self.assertEqual({data.name for data in story_chests()} | set(STORY_MATCHES) | milestones, names)

    def test_goal_is_milestone_255(self) -> None:
        self.assertEqual(0, self.world.fill_slot_data()["goal_story_flag"])

    def test_story_only_places_hold_nothing_important(self) -> None:
        for data in CHESTS:
            if not data.revisit:
                location = self.multiworld.get_location(data.name, self.player)
                self.assertEqual(LocationProgressType.EXCLUDED, location.progress_type, data.name)


class TestChapterOne(InazumaElevenTestBase):
    options = {"goal_chapter": 1}

    def test_locations_are_the_chapter_one_chests_and_matches(self) -> None:
        names = {location.name for location in self.multiworld.get_locations(self.player) if location.address}
        matches = {name for name, (_, step) in STORY_MATCHES.items() if step.chapter == 1}
        self.assertEqual({data.name for data in chapter_one()} | matches, names)
        self.assertEqual([], included_milestones(self.world))

    def test_pool_holds_the_chest_contents_and_the_missing_door_keys(self) -> None:
        pool = Counter(item.name for item in self.multiworld.itempool if item.player == self.player)
        for data in chapter_one():
            if data.item not in ITEMS or ITEMS[data.item][1] != "heal":  # heals may give way to the added keys
                self.assertGreaterEqual(pool[data.item], 1, data.item)
        needed = {key for data in chapter_one() for key in data.keys}
        for key in needed:
            self.assertEqual(1, pool[key], key)

    def test_no_locked_room_yet(self) -> None:
        # The chests behind the club doors only appear from chapter 2 on (research/decisions.md, C65).
        self.assertEqual([], [data.name for data in chapter_one() if data.keys])

    def test_open_chests_need_nothing(self) -> None:
        for data in chapter_one():
            if not data.keys:
                with self.subTest(data.name):
                    self.assertTrue(self.can_reach_location(data.name))

    def test_goal_is_the_start_of_chapter_two(self) -> None:
        self.assertEqual(2000, self.world.fill_slot_data()["goal_story_flag"])


class TestChapterThree(InazumaElevenTestBase):
    options = {"goal_chapter": 3, "progressive_chapters": False}

    def test_locked_rooms_need_their_keys(self) -> None:
        locked = next(data for data in CHESTS if data.keys == ("Baseball club key",))
        self.assertEqual(3, locked.chapter)
        self.assertFalse(self.can_reach_location(locked.name))
        self.collect_by_name("Baseball club key")
        self.assertTrue(self.can_reach_location(locked.name))


class TestProgressiveChapters(InazumaElevenTestBase):
    def test_on_by_default_with_one_item_per_later_chapter(self) -> None:
        pool = [item for item in self.multiworld.itempool if item.name == "Progressive Chapter"]
        self.assertEqual(9, len(pool))
        self.assertTrue(all(item.classification == ItemClassification.progression for item in pool))
        self.assertEqual(1, self.world.fill_slot_data()["progressive_chapters"])

    def test_each_chapter_needs_one_more_item(self) -> None:
        items = [item for item in self.multiworld.itempool if item.name == "Progressive Chapter"]
        self.assertTrue(self.can_reach_region("Chapter 1"))
        for chapter, item in enumerate(items, start=2):
            self.assertFalse(self.can_reach_region(f"Chapter {chapter}"), chapter)
            self.collect(item)
            self.assertTrue(self.can_reach_region(f"Chapter {chapter}"), chapter)


class TestProgressiveChaptersClosedPlaces(InazumaElevenTestBase):
    options = {"friendly_matches": True, "challenge_wins": 10, "recruits": 10, "special_recruits": True}

    def test_nothing_needed_where_a_waiting_story_can_close(self) -> None:
        chapter_item = self.get_item_by_name("Progressive Chapter")
        filler = self.world.create_item("Mineral water")
        for name in ("Friendly Match - Occult", "Win 1 Challenge", "Recruit 1 Player", "Gym - Flame kit"):
            location = self.world.get_location(name)
            self.assertFalse(location.item_rule(chapter_item), name)
            self.assertTrue(location.item_rule(filler), name)

    def test_open_where_no_wait_comes_later(self) -> None:
        # Kirkwood opens in chapter 10, the last one that waits; a gym chest of chapter 6 is reachable from then on.
        chapter_item = self.get_item_by_name("Progressive Chapter")
        for name in ("Friendly Match - Kirkwood", "Gym - Blue sky boots"):
            self.assertTrue(self.world.get_location(name).item_rule(chapter_item), name)


class TestProgressiveChaptersUpToTheGoal(InazumaElevenTestBase):
    options = {"goal_chapter": 3}

    def test_no_item_for_what_comes_after_the_goal(self) -> None:
        self.assertEqual(2, sum(item.name == "Progressive Chapter" for item in self.multiworld.itempool))


class TestProgressiveChaptersAfterTheEnd(InazumaElevenTestBase):
    options = {"goal": "inazuma_08"}

    def test_after_the_end_needs_nothing_more(self) -> None:
        items = [item for item in self.multiworld.itempool if item.name == "Progressive Chapter"]
        self.assertEqual(9, len(items))
        self.collect(items)
        self.assertTrue(self.can_reach_region("After the End"))


class TestFreeChapters(InazumaElevenTestBase):
    options = {"progressive_chapters": False}

    def test_no_item_and_no_lock(self) -> None:
        self.assertNotIn("Progressive Chapter", {item.name for item in self.multiworld.itempool})
        self.assertTrue(self.can_reach_region("Chapter 10"))
        self.assertEqual(0, self.world.fill_slot_data()["progressive_chapters"])


class TestData(InazumaElevenTestBase):
    run_default_tests = False

    def test_chests_appear_chapter_by_chapter(self) -> None:
        # Sport Clubs, checked in game (research/decisions.md, C65): each chest is only there from its chapter.
        chapters = {data.number: data.chapter for data in CHESTS}
        self.assertEqual({31: 1, 32: 2, 33: 5, 34: 7, 35: 10}, {n: chapters[n] for n in range(31, 36)})

    def test_shopping_arcade_opens_in_chapter_6(self) -> None:
        # People block its entrance until the middle of chapter 6 (research/decisions.md, C66).
        chapters = {data.number: data.chapter for data in CHESTS}
        self.assertEqual({441: 6, 442: 6}, {n: chapters[n] for n in (441, 442)})

    def test_five_chests_after_the_end(self) -> None:
        # "Chapter 11" in their map scripts: opened in game after the end (research/decisions.md, C68).
        self.assertEqual({94, 395, 425, 444, 481}, {data.number for data in CHESTS if data.chapter == 11})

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


class TestStoryTechniques(InazumaElevenTestBase):
    options = {"story_techniques": True}

    def test_the_six_story_techniques_are_in_the_pool(self) -> None:
        pool = {item.name for item in self.multiworld.itempool if item.player == self.player}
        self.assertTrue(set(TECHNIQUE_ITEMS) <= pool)
        self.assertEqual(1, self.world.fill_slot_data()["story_techniques"])


class TestStoryTechniquesUpToChapterTwo(InazumaElevenTestBase):
    options = {"story_techniques": True, "goal_chapter": 2}

    def test_only_those_taught_by_the_goal(self) -> None:
        pool = {item.name for item in self.multiworld.itempool if item.player == self.player} & set(TECHNIQUE_ITEMS)
        self.assertEqual({"Kevin Dragonfly - Dragon Crash", "Axel Blaze - Fire Tornado"}, pool)


def location_names(test: InazumaElevenTestBase) -> set[str]:
    return {location.name for location in test.multiworld.get_locations(test.player) if location.address}


class TestGoalRoyalAcademy(InazumaElevenTestBase):
    options = {"goal": "royal_academy", "goal_chapter": 2, "friendly_matches": True}

    def test_nothing_after_the_regional_final(self) -> None:
        names = location_names(self)
        chests = {data.name for data in CHESTS if data.chapter <= 6}
        matches = {name for name, (_, step) in STORY_MATCHES.items() if step.chapter <= 6}
        milestones = {title for number, title in STORY_MILESTONES if MILESTONE_CHAPTERS[number] <= 6}
        friendlies = {"Friendly Match - Occult", "Friendly Match - Wild", "Friendly Match - Brainwashing",
                      "Friendly Match - Otaku"}
        self.assertEqual(chests | matches | milestones | friendlies, names)
        self.assertIn("Royal Academy Match", names)

    def test_goal_is_the_start_of_chapter_seven(self) -> None:
        slot_data = self.world.fill_slot_data()
        self.assertEqual(7000, slot_data["goal_story_flag"])
        self.assertEqual(6, slot_data["goal_chapter"])


class TestGoalZeus(InazumaElevenTestBase):
    options = {"goal": "zeus", "goal_chapter": 3, "friendly_matches": True}

    def test_whole_story_and_the_friendlies_before_the_final(self) -> None:
        names = location_names(self)
        self.assertEqual(set(FRIENDLY_MATCHES) - {"Friendly Match - Fallen Zeus"}, names & set(FRIENDLY_MATCHES))
        self.assertEqual(set(), names & set(TOP_MATCHES))
        self.assertTrue({data.name for data in story_chests()} <= names)
        self.assertFalse({data.name for data in CHESTS if data.chapter == 11} & names)
        self.assertEqual(0, self.world.fill_slot_data()["goal_story_flag"])
        self.assertEqual(1, self.world.fill_slot_data()["friendly_matches"])


class TestFriendlyRankA(InazumaElevenTestBase):
    options = {"friendly_matches": True, "friendly_match_grades": "a"}

    def test_one_rank_a_per_team(self) -> None:
        wins = location_names(self) & set(FRIENDLY_MATCHES)
        self.assertEqual({f"{name} (Rank A)" for name in wins}, location_names(self) & set(FRIENDLY_GRADES))
        self.assertEqual(1, self.world.fill_slot_data()["friendly_match_grades"])


class TestFriendlyRankS(InazumaElevenTestBase):
    options = {"friendly_matches": True, "friendly_match_grades": "a_and_s", "progressive_chapters": False}

    def test_nothing_needed_behind_a_rank_s(self) -> None:
        key = self.world.create_item("Gym key")
        self.assertTrue(self.world.get_location("Friendly Match - Occult (Rank A)").item_rule(key))
        self.assertFalse(self.world.get_location("Friendly Match - Occult (Rank S)").item_rule(key))


class TestFriendlyRanksNeedFriendlies(InazumaElevenTestBase):
    options = {"friendly_match_grades": "a_and_s"}

    def test_no_rank_without_friendly_matches(self) -> None:
        self.assertEqual(set(), location_names(self) & set(FRIENDLY_GRADES))
        self.assertEqual(0, self.world.fill_slot_data()["friendly_match_grades"])


class TestGovernorRoute(InazumaElevenTestBase):
    options = {"goal": "inazuma_08", "friendly_matches": True, "friendly_match_grades": "a_and_s"}

    def test_both_branches_and_their_ranks(self) -> None:
        names = location_names(self)
        self.assertLessEqual(set(TOP_MATCHES) | set(SIDE_TOP_MATCHES) | set(TOP_GRADES), names)

    def test_nothing_needed_off_the_way_to_the_goal(self) -> None:
        key = self.world.create_item("Gym key")
        for name in ("Top Match - Fallen Zeus", "Top Match - Fallen Zeus (Rank A)",
                     "Top Match - The Woods (Rank S)"):
            self.assertFalse(self.world.get_location(name).item_rule(key), name)
        for name in ("Top Match - The Woods", "Top Match - The Woods (Rank A)"):
            self.assertTrue(self.world.get_location(name).item_rule(key), name)


class TestGovernorRouteWithoutFriendlies(InazumaElevenTestBase):
    options = {"goal": "inazuma_08", "friendly_match_grades": "a_and_s"}

    def test_only_the_way_to_the_goal(self) -> None:
        names = location_names(self)
        self.assertLessEqual(set(TOP_MATCHES), names)
        self.assertEqual(set(), names & (set(SIDE_TOP_MATCHES) | set(TOP_GRADES)))


class TestNoGovernorRouteBeforeTheEnd(InazumaElevenTestBase):
    options = {"goal": "zeus", "friendly_matches": True, "friendly_match_grades": "a_and_s"}

    def test_no_top_match(self) -> None:
        self.assertEqual(set(), location_names(self) & (set(TOP_MATCHES) | set(SIDE_TOP_MATCHES) | set(TOP_GRADES)))


class TestNoFriendliesByDefault(InazumaElevenTestBase):
    def test_no_friendly_match(self) -> None:
        self.assertEqual(set(), location_names(self) & set(FRIENDLY_MATCHES))


class TestGoalInazuma08(InazumaElevenTestBase):
    options = {"goal": "inazuma_08", "friendly_matches": True}

    def test_whole_story_then_the_governors_route(self) -> None:
        names = location_names(self)
        milestones = {title for _, title in STORY_MILESTONES}  # 255 included: the goal comes after it
        self.assertEqual({data.name for data in CHESTS} | set(STORY_MATCHES) | milestones | set(FRIENDLY_MATCHES)
                         | set(TOP_MATCHES) | set(SIDE_TOP_MATCHES), names)

    def test_goal_is_a_win_against_inazuma_08(self) -> None:
        slot_data = self.world.fill_slot_data()
        self.assertEqual(9, slot_data["goal_top_match"])
        self.assertEqual([9], slot_data["goal_top_matches"])
        self.assertEqual(11, slot_data["goal_chapter"])
        self.assertEqual(0, self.world.fill_slot_data()["goal_story_flag"])


class TestGoalFallenZeus(InazumaElevenTestBase):
    options = {"goal": "fallen_zeus"}

    def test_only_the_other_branch(self) -> None:
        names = location_names(self)
        self.assertTrue(set(SIDE_TOP_MATCHES) <= names)
        self.assertFalse(set(TOP_MATCHES) & names)
        self.assertEqual([19], self.world.fill_slot_data()["goal_top_matches"])
        self.assertEqual(11, self.world.fill_slot_data()["goal_chapter"])


class TestGoalBoth(InazumaElevenTestBase):
    options = {"goal": "both"}

    def test_both_branches_without_friendly_matches(self) -> None:
        names = location_names(self)
        self.assertTrue(set(SIDE_TOP_MATCHES) | set(TOP_MATCHES) <= names)
        self.assertEqual([9, 19], self.world.fill_slot_data()["goal_top_matches"])


class TestChallengeWins(InazumaElevenTestBase):
    options = {"challenge_wins": 4}

    def test_first_tiers_in_chapter_2(self) -> None:
        names = location_names(self)
        self.assertEqual({"Win 1 Challenge", "Win 3 Challenges", "Win 5 Challenges", "Win 10 Challenges"},
                         names & set(CHALLENGES))
        self.assertEqual("Chapter 2", self.multiworld.get_location("Win 1 Challenge", self.player).parent_region.name)
        self.assertEqual(4, self.world.fill_slot_data()["challenge_wins"])


class TestNoChallengesBeforeChapter2(InazumaElevenTestBase):
    options = {"goal": "chapter", "goal_chapter": 1, "challenge_wins": 10}

    def test_none(self) -> None:
        self.assertFalse(location_names(self) & set(CHALLENGES))
        self.assertEqual(0, self.world.fill_slot_data()["challenge_wins"])


class TestRecruits(InazumaElevenTestBase):
    options = {"recruits": 3}

    def test_first_tiers_in_chapter_2(self) -> None:
        self.assertEqual({"Recruit 1 Player", "Recruit 2 Players", "Recruit 3 Players"},
                         location_names(self) & set(RECRUITS))
        self.assertEqual("Chapter 2", self.multiworld.get_location("Recruit 1 Player", self.player).parent_region.name)
        self.assertEqual(3, self.world.fill_slot_data()["recruits"])


class TestNoRecruitsBeforeChapter2(InazumaElevenTestBase):
    options = {"goal": "chapter", "goal_chapter": 1, "recruits": 10}

    def test_none(self) -> None:
        self.assertFalse(location_names(self) & set(RECRUITS))
        self.assertEqual(0, self.world.fill_slot_data()["recruits"])


class TestSpecialRecruits(InazumaElevenTestBase):
    options = {"special_recruits": True}

    def test_all_seven_in_their_chapter(self) -> None:
        self.assertEqual(set(SPECIAL_RECRUITS), location_names(self) & set(SPECIAL_RECRUITS))
        self.assertEqual("Chapter 1", self.multiworld.get_location("Paul Peabody became a friend!",
                                                                   self.player).parent_region.name)
        self.assertEqual("Chapter 10", self.multiworld.get_location("Erik Eagle became a friend!",
                                                                    self.player).parent_region.name)
        self.assertEqual(1, self.world.fill_slot_data()["special_recruits"])


class TestSpecialRecruitsBeforeTheGoal(InazumaElevenTestBase):
    options = {"special_recruits": True, "goal": "royal_academy"}

    def test_only_those_before_chapter_6(self) -> None:
        self.assertEqual({"Paul Peabody became a friend!", "Shaun Staid became a friend!"},
                         location_names(self) & set(SPECIAL_RECRUITS))


class TestShopChecks(InazumaElevenTestBase):
    options = {"shop_checks": 8}

    def test_eight_goods_of_each_of_the_six_shops(self) -> None:
        names = {location.name for location in self.multiworld.get_locations(self.player)}
        self.assertEqual(48, len(names & set(SHOP_GOODS)))
        self.assertIn("School Shop - Buy Milk", names)
        self.assertEqual(8, self.world.fill_slot_data()["shop_checks"])

    def test_nothing_needed_is_sold(self) -> None:
        key = self.world.create_item("Gym key")
        for name in SHOP_GOODS:
            self.assertFalse(self.multiworld.get_location(name, self.player).item_rule(key), name)


class TestShopChecksUpToChapterThree(InazumaElevenTestBase):
    options = {"shop_checks": 2, "goal_chapter": 3}

    def test_only_shops_open_before_the_goal(self) -> None:
        shops = {location.name.split(" - ")[0] for location in self.multiworld.get_locations(self.player)
                 if location.name in SHOP_GOODS}
        self.assertEqual({"School Shop", "Station Store"}, shops)


class TestNoShopChecksByDefault(InazumaElevenTestBase):
    def test_no_shop_locations(self) -> None:
        names = {location.name for location in self.multiworld.get_locations(self.player)}
        self.assertEqual(set(), names & set(SHOP_GOODS))
