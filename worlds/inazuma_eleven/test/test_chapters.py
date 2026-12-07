import unittest
from types import SimpleNamespace
from unittest.mock import AsyncMock, patch

from .. import ram
from ..chapters import QUIET_FLAGS, items_needed, reachable_chapter, story_flag_to_write
from ..client import InazumaElevenClient, Snapshot
from ..items import PROGRESSIVE_CHAPTER_ID


class TestHoldingTheStory(unittest.TestCase):
    def test_held_at_the_quiet_value_without_the_item(self) -> None:
        self.assertEqual((3009, 3, True), story_flag_to_write(3010, 1, 10))

    def test_not_held_with_the_item(self) -> None:
        self.assertIsNone(story_flag_to_write(3010, 2, 10))

    def test_released_once_the_item_arrives(self) -> None:
        self.assertIsNone(story_flag_to_write(3009, 1, 10))
        self.assertEqual((3010, 3, False), story_flag_to_write(3009, 2, 10))

    def test_never_rewound_once_past(self) -> None:
        for flag in (3000, 3020, 3170, 10135):
            self.assertIsNone(story_flag_to_write(flag, 0, 10), flag)

    def test_nothing_locked_after_the_goal(self) -> None:
        self.assertIsNone(story_flag_to_write(4020, 0, 3))
        self.assertEqual((10019, 10, True), story_flag_to_write(10020, 0, 11))

    def test_every_chapter_can_be_held_and_released(self) -> None:
        for chapter, quiet in QUIET_FLAGS.items():
            with self.subTest(chapter):
                self.assertEqual((quiet - 1, chapter, True), story_flag_to_write(quiet, items_needed(chapter) - 1, 10))
                self.assertEqual((quiet, chapter, False), story_flag_to_write(quiet - 1, items_needed(chapter), 10))
                self.assertEqual(chapter, quiet // 1000)  # a held story stays in its chapter: its checks stay done

    def test_tracker_chapter_follows_the_items(self) -> None:
        self.assertEqual(2, reachable_chapter(3, 1))
        self.assertEqual(3, reachable_chapter(3, 5))
        self.assertEqual(11, reachable_chapter(11, 0))  # after the end


class TestClient(unittest.IsolatedAsyncioTestCase):
    async def run_hold(self, story_flag: int, items: int, accepted: bool = True):
        ctx = SimpleNamespace(slot_data={"goal_chapter": 10}, bizhawk_ctx=None,
                              items_received=[SimpleNamespace(item=PROGRESSIVE_CHAPTER_ID)] * items)
        before = Snapshot(b"mr01i02\0", story_flag, 0, b"", b"", {}, 0)
        with patch("worlds._bizhawk.guarded_write", AsyncMock(return_value=accepted)) as write, \
                patch("worlds._bizhawk.display_message", AsyncMock()) as message:
            after = await InazumaElevenClient().hold_chapters(ctx, before)
        return after, write, message

    async def test_holds_and_writes_only_with_no_scene_running(self) -> None:
        after, write, message = await self.run_hold(3010, 1)
        self.assertEqual(3009, after.story_flag)
        _, writes, guards = write.call_args.args
        self.assertEqual([(ram.FRENCH.story_flag, (3009).to_bytes(4, "little"), ram.MAIN_RAM)], writes)
        self.assertIn((ram.FRENCH.scene_busy, bytes(4), ram.MAIN_RAM), guards)
        self.assertIn((ram.FRENCH.scene_step, bytes(4), ram.MAIN_RAM), guards)
        message.assert_awaited_once()

    async def test_refused_write_says_nothing(self) -> None:
        after, _, message = await self.run_hold(3010, 1, accepted=False)
        self.assertEqual(3010, after.story_flag)
        message.assert_not_awaited()

    async def test_releases(self) -> None:
        after, _, _ = await self.run_hold(3009, 2)
        self.assertEqual(3010, after.story_flag)
