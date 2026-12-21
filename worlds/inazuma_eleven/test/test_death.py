import unittest

from .. import ram
from ..death import END_OF_HALF, OUTSIDE, PLAYING, RESULT, DeathTracker, MatchState, lose_writes, match_state, \
    points_left, reset_writes

FIELD = MatchState(OUTSIDE, 0, 0, 0, 0, 0, b"mr06b01\0", 3170)


def state(**changes) -> MatchState:
    return FIELD._replace(**changes)


class TestSendDeath(unittest.TestCase):
    def test_an_end_flag_left_by_the_last_match_sends_nothing(self) -> None:
        tracker = DeathTracker()
        tracker.in_game(state())
        self.assertEqual((False, None), tracker.in_game(state(phase=RESULT, their_goals=1)))  # never seen playing
        tracker.in_game(state(phase=PLAYING))
        self.assertTrue(tracker.in_game(state(phase=RESULT, their_goals=1))[0])

    def test_match_lost_sends_once(self) -> None:
        tracker = DeathTracker()
        self.assertEqual((False, None), tracker.in_game(state(phase=PLAYING)))
        self.assertEqual((True, None), tracker.in_game(state(phase=RESULT, their_goals=3)))
        self.assertEqual((False, None), tracker.in_game(state(phase=RESULT, their_goals=3)))
        self.assertEqual((False, None), tracker.in_game(state(their_goals=3)))
        tracker.in_game(state(phase=PLAYING))
        self.assertTrue(tracker.in_game(state(phase=RESULT, their_goals=1))[0])  # the next one counts too

    def test_challenge_lost(self) -> None:
        tracker = DeathTracker()
        tracker.in_game(state(phase=PLAYING, challenge_losses=4))
        self.assertEqual((True, None), tracker.in_game(state(challenge_losses=5)))
        self.assertEqual((False, None), tracker.in_game(state(challenge_losses=5)))

    def test_challenge_with_a_result_screen_counts_once(self) -> None:
        tracker = DeathTracker()
        tracker.in_game(state(phase=PLAYING))
        self.assertTrue(tracker.in_game(state(phase=RESULT, their_goals=1))[0])
        self.assertFalse(tracker.in_game(state(challenge_losses=1))[0])

    def test_loaded_save_is_not_a_defeat(self) -> None:
        tracker = DeathTracker()
        self.assertFalse(tracker.in_game(state(challenge_losses=7))[0])  # first reading
        tracker.on_title_screen()
        self.assertFalse(tracker.in_game(state(challenge_losses=8))[0])
        self.assertFalse(tracker.in_game(state(challenge_losses=20))[0])  # an emulator savestate

    def test_matches_imposed_by_the_story(self) -> None:
        for flag, sent in ((1134, False), (10270, False), (2070, True), (10330, True)):
            tracker = DeathTracker()
            tracker.in_game(state(phase=PLAYING, story_flag=flag))
            self.assertEqual(sent, tracker.in_game(state(phase=RESULT, their_goals=20, story_flag=flag))[0], flag)

    def test_shots_imposed_by_the_story(self) -> None:
        """Values read in the game while each shot is played; the story moves on right after some of them."""
        for flag, opponent, sent in ((7050, 39, False), (7130, 39, False), (8141, 14, False), (9030, 9, False),
                                     (9140, 39, False), (9150, 9, False), (7130, 51, True), (7050, 25, True),
                                     (1120, 20, True), (9040, 9, True)):
            tracker = DeathTracker()
            tracker.in_game(state(phase=PLAYING, story_flag=flag, opponent=opponent))
            after = state(story_flag=flag + 1, opponent=1, challenge_losses=1)
            self.assertEqual(sent, tracker.in_game(after)[0], (flag, opponent))

    def test_dragon_crash_scenes_of_chapter_2(self) -> None:
        """Values read in the game (#155): opponent 25 stays after the scene, the story is at 2085, then 2095."""
        for during, after in ((2085, 2085), (2094, 2095)):
            tracker = DeathTracker()
            tracker.in_game(state(story_flag=during - 5, opponent=11))
            tracker.in_game(state(phase=PLAYING, story_flag=during, opponent=25))
            self.assertFalse(tracker.in_game(state(story_flag=after, opponent=25, challenge_losses=1))[0], during)

    def test_scripted_scene_not_seen_being_played(self) -> None:
        """Fast forward: the scene is over before the client sees it; the values read after it are enough."""
        tracker = DeathTracker()
        tracker.in_game(state(phase=PLAYING, story_flag=2070, opponent=11))  # the match against the Inazuma KFT
        tracker.in_game(state(phase=RESULT, our_goals=3, story_flag=2080, opponent=11))
        self.assertFalse(tracker.in_game(state(story_flag=2085, opponent=25, challenge_losses=1))[0])
        tracker.in_game(state(phase=PLAYING, story_flag=2093, opponent=43, challenge_losses=1))
        self.assertFalse(tracker.in_game(state(story_flag=2095, opponent=25, challenge_losses=2))[0])
        # A real challenge lost later still sends one.
        tracker.in_game(state(phase=PLAYING, story_flag=2096, opponent=131, challenge_losses=2))
        self.assertTrue(tracker.in_game(state(story_flag=2096, opponent=131, challenge_losses=3))[0])

    def test_won_match_and_draw_send_nothing(self) -> None:
        tracker = DeathTracker()
        self.assertFalse(tracker.in_game(state(phase=RESULT, our_goals=2, their_goals=1))[0])
        self.assertFalse(tracker.in_game(state(phase=RESULT, our_goals=1, their_goals=1))[0])


class TestReceiveDeath(unittest.TestCase):
    def test_on_the_field_reset(self) -> None:
        tracker = DeathTracker()
        tracker.receive()
        self.assertEqual((False, "reset"), tracker.in_game(state()))
        self.assertEqual((False, None), tracker.in_game(state()))

    def test_waits_for_the_end_of_a_scene(self) -> None:
        tracker = DeathTracker()
        tracker.receive()
        for _ in range(3):  # a dialogue: going back to the title screen now would freeze the game
            self.assertEqual((False, None), tracker.in_game(state(scene_running=True)))
        self.assertEqual((False, "reset"), tracker.in_game(state()))

    def test_scene_before_a_match_then_the_match_is_lost(self) -> None:
        tracker = DeathTracker()
        tracker.receive()
        self.assertEqual((False, None), tracker.in_game(state(scene_running=True)))
        self.assertEqual((False, "lose"), tracker.in_game(state(phase=PLAYING, scene_running=True)))

    def test_points_penalty_outside_a_match_even_during_a_scene(self) -> None:
        tracker = DeathTracker()
        tracker.receive()
        self.assertEqual((False, "points"), tracker.in_game(state(scene_running=True), points_penalty=True))
        self.assertEqual((False, None), tracker.in_game(state(), points_penalty=True))

    def test_points_penalty_still_loses_a_match(self) -> None:
        tracker = DeathTracker()
        tracker.receive()
        self.assertEqual((False, "lose"), tracker.in_game(state(phase=PLAYING), points_penalty=True))

    def test_points_left(self) -> None:
        for total, left in ((0, 0), (1, 0), (5, 4), (6, 4), (150, 120), (999_999, 799_999)):
            self.assertEqual(left, points_left(total), total)

    def test_in_a_match_lose_it_and_send_nothing(self) -> None:
        tracker = DeathTracker()
        tracker.receive()
        self.assertEqual((False, "lose"), tracker.in_game(state(phase=PLAYING)))
        self.assertEqual((False, "lose"), tracker.in_game(state(phase=PLAYING)))  # second half
        self.assertEqual((False, None), tracker.in_game(state(phase=RESULT, their_goals=40)))
        self.assertEqual((False, None), tracker.in_game(state(their_goals=40, challenge_losses=1)))

    def test_client_restarted_during_a_forced_loss(self) -> None:
        tracker = DeathTracker()
        self.assertEqual((False, "lose"), tracker.in_game(state(phase=PLAYING, their_goals=40, challenge_losses=2)))
        self.assertEqual((False, None), tracker.in_game(state(phase=RESULT, their_goals=40, challenge_losses=2)))
        self.assertEqual((False, None), tracker.in_game(state(their_goals=40, challenge_losses=3)))
        tracker = DeathTracker()  # restarted on the result screen
        self.assertEqual((False, None), tracker.in_game(state(phase=RESULT, their_goals=40)))
        # The next match is the player's own: it counts.
        tracker.in_game(state(phase=PLAYING))
        self.assertTrue(tracker.in_game(state(phase=RESULT, their_goals=1))[0])

    def test_result_screen_missed_after_a_received_death(self) -> None:
        tracker = DeathTracker()
        tracker.receive()
        tracker.in_game(state(phase=PLAYING, map_code=b"mr01i03\0"))
        tracker.in_game(state(map_code=b"mr01i03\0", their_goals=1))  # back in the office, result not seen
        self.assertEqual((False, None), tracker.in_game(state(phase=PLAYING, map_code=b"mr01i03\0")))
        # The next match is lost by the player: it counts.
        self.assertEqual((True, None), tracker.in_game(state(phase=RESULT, their_goals=2, map_code=b"mr01i03\0")))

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

    def test_where_the_player_is(self) -> None:
        for on, over, phase in ((0, 0, OUTSIDE), (0, 1, OUTSIDE), (1, 0, PLAYING), (1, 1, RESULT)):
            self.assertEqual(phase, match_state(bytes((on,)), bytes((over,)), b"\0\0", bytes(4), bytes(4)).phase)

    def test_match_state(self) -> None:
        read = match_state(b"\x01", b"\x01", b"\x00\x03", b"\x22\x00\x00\x00", b"\x10\x00\x00\x00", b"mr01i11\0", 10135)
        self.assertEqual(MatchState(RESULT, 0, 3, 34, 0, 16, b"mr01i11\0", 10135), read)
        for scene, running in ((bytes(8), False), (b"\x01\0\0\0\x02\0\0\0", True), (bytes(4) + b"\x01\0\0\0", True)):
            read = match_state(b"\x00", b"\x01", b"\0\0", bytes(4), bytes(4), scene=scene)
            self.assertEqual(running, read.scene_running)
