import unittest

from .. import ram
from ..death import END_OF_HALF, OUTSIDE, PLAYING, RESULT, DeathTracker, MatchState, lose_writes, match_state, \
    reset_writes

FIELD = MatchState(OUTSIDE, 0, 0, 0, 0, 0, b"mr06b01\0", 3170)


def state(**changes) -> MatchState:
    return FIELD._replace(**changes)


class TestSendDeath(unittest.TestCase):
    def test_story_match_lost_then_game_over(self) -> None:
        tracker = DeathTracker()
        self.assertEqual((False, None), tracker.in_game(state(phase=PLAYING)))
        self.assertEqual((False, None), tracker.in_game(state(phase=RESULT, their_goals=3)))
        # Celia's words: the phase is back to 0 on the same map, StoryFlag unchanged.
        self.assertEqual((False, None), tracker.in_game(state(their_goals=3)))
        self.assertTrue(tracker.on_title_screen())
        self.assertFalse(tracker.on_title_screen())

    def test_scripted_defeat_sends_nothing(self) -> None:
        # Royal Academy, first part: 0-20, then the story goes on with the second part.
        tracker = DeathTracker()
        tracker.in_game(state(phase=RESULT, their_goals=20, story_flag=1134))
        tracker.in_game(state(story_flag=1140))
        tracker.in_game(state(phase=PLAYING, story_flag=1140))
        self.assertFalse(tracker.on_title_screen())

    def test_won_match_and_draw_send_nothing(self) -> None:
        tracker = DeathTracker()
        tracker.in_game(state(phase=RESULT, our_goals=2, their_goals=1))
        self.assertFalse(tracker.on_title_screen())
        tracker.in_game(state(phase=RESULT, our_goals=1, their_goals=1))
        self.assertFalse(tracker.on_title_screen())

    def test_friendly_match_lost_sends_at_once(self) -> None:
        tracker = DeathTracker()
        self.assertEqual((True, None), tracker.in_game(state(phase=RESULT, their_goals=3, friendly=34)))
        self.assertEqual((False, None), tracker.in_game(state(phase=RESULT, their_goals=3, friendly=34)))
        tracker.in_game(state(friendly=34, map_code=b"mr01i11\0"))
        self.assertFalse(tracker.on_title_screen())

    def test_stale_defeat_does_not_hide_the_next_one(self) -> None:
        tracker = DeathTracker()
        tracker.in_game(state(phase=RESULT, their_goals=3, top_match=11, map_code=b"mr01i03\0", story_flag=10135))
        # Another game, without the title screen in between: a story match lost on another map.
        tracker.in_game(state(phase=RESULT, their_goals=3))
        tracker.in_game(state(their_goals=3))
        self.assertTrue(tracker.on_title_screen())

    def test_top_match_lost_sends_at_once(self) -> None:
        self.assertTrue(DeathTracker().in_game(state(phase=RESULT, their_goals=1, top_match=2))[0])


class TestReceiveDeath(unittest.TestCase):
    def test_on_the_field_reset(self) -> None:
        tracker = DeathTracker()
        tracker.receive()
        self.assertEqual((False, "reset"), tracker.in_game(state()))
        self.assertEqual((False, None), tracker.in_game(state()))
        self.assertFalse(tracker.on_title_screen())

    def test_in_a_match_lose_it_and_send_nothing(self) -> None:
        tracker = DeathTracker()
        tracker.receive()
        self.assertEqual((False, "lose"), tracker.in_game(state(phase=PLAYING)))
        self.assertEqual((False, "lose"), tracker.in_game(state(phase=PLAYING)))  # second half
        self.assertEqual((False, None), tracker.in_game(state(phase=RESULT, their_goals=1, friendly=34)))
        tracker.in_game(state(their_goals=1))
        self.assertFalse(tracker.on_title_screen())  # its Game Over

    def test_result_screen_missed_after_a_received_death(self) -> None:
        tracker = DeathTracker()
        tracker.receive()
        tracker.in_game(state(phase=PLAYING, map_code=b"mr01i03\0"))
        tracker.in_game(state(map_code=b"mr01i03\0", their_goals=1))  # back in the office, result not seen
        self.assertEqual((False, None), tracker.in_game(state(phase=PLAYING, map_code=b"mr01i03\0")))
        # The next match is lost by the player: it counts.
        self.assertEqual((True, None), tracker.in_game(state(phase=RESULT, their_goals=2, top_match=11,
                                                             map_code=b"mr01i03\0")))

    def test_waits_during_the_result_screen_and_drops_on_title(self) -> None:
        tracker = DeathTracker()
        tracker.receive()
        self.assertEqual((False, None), tracker.in_game(state(phase=RESULT, our_goals=1)))
        tracker.on_title_screen()
        self.assertEqual((False, None), tracker.in_game(state()))


class TestWrites(unittest.TestCase):
    def test_lose_writes(self) -> None:
        at = ram.ENGLISH
        writes = dict(lose_writes(at, state(phase=PLAYING, our_goals=2, their_goals=1, clock=900)))
        self.assertEqual(bytes([0, 40]), writes[at.match_goals])
        self.assertEqual(bytes([0, 40]), writes[at.score_shown])
        self.assertEqual(bytes([0, 40]), writes[at.score_shown_copy])
        self.assertEqual(END_OF_HALF.to_bytes(4, "little") * 2, writes[at.match_time])
        self.assertNotIn(at.match_time, dict(lose_writes(at, state(phase=PLAYING, clock=END_OF_HALF + 10))))

    def test_reset_writes(self) -> None:
        self.assertEqual([(0x0E0924 - 0x560, bytes([1, 0, 0, 0])), (0x0E0950 - 0x560, bytes([5, 0, 0, 0]))],
                         reset_writes(ram.ENGLISH))

    def test_match_state(self) -> None:
        read = match_state(b"\x02", b"\x00\x03", b"\x22\x00\x00\x00", b"\x10\x00\x00\x00", b"mr01i11\0", 10135)
        self.assertEqual(MatchState(RESULT, 0, 3, 34, 0, 16, b"mr01i11\0", 10135), read)
