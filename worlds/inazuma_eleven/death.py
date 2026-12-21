"""DeathLink (options death_link and death_link_penalty, research/decisions.md, C63, D44, D52, D54 and D62).

A death is a defeat: a match lost (final result screen, fewer goals than them) or a challenge (mini-match) lost (the
game's counter of challenges lost goes up), whether a Game Over follows or not. Running away from a challenge is
counted apart by the game and sends nothing. Defeats the story imposes send nothing (SCRIPTED_MATCHES,
SCRIPTED_CHALLENGES). A
match lost on penalties does not count (the goals stay equal).

A received death:
- during a match or a challenge, makes it lost at once: the score goes to 0-40 and the clock to the end of the half
  (a story match then ends in its Game Over, so the player goes back to the last save). The game still plays some
  added time: with one goal of difference the player could equalise;
- elsewhere, depends on death_link_penalty:
  - points (default): 20% of the Motivation and Friendship Points are lost, rounded up (points_left);
  - title screen: the game goes back to it, as after a Game Over, and the player goes on from the last save. It waits
    for the end of a running scene (dialogue, cutscene): going back in the middle of one freezes the game;
- on the title screen, is dropped.
A defeat caused by a received death sends nothing back, even if the client is restarted before the match ends: a
match found already at 0-40 by a new client was lost that way.
"""
from __future__ import annotations

from typing import NamedTuple

from . import ram

OUTSIDE, PLAYING, RESULT = 0, 1, 2
"""Where the player is, from ram.MATCH_ON and ram.MATCH_OVER (match_state)."""
END_OF_HALF = 54_000
"""Clock written to end the half being played: the longest half is 30 min (54 000 in 1/30 s); a shorter half or a
challenge ends too, as soon as the clock is past its end."""
LOST_SCORE = bytes([0, 40])
"""Score (us, them) of a match lost because of a received death: too far to come back during the added time."""


SCRIPTED_MATCHES = (
    (1132, 1135),    # first half against Royal Academy (games.dat 15), lost 0-20
    (10250, 10270),  # first half against Zeus (games.dat 17)
)
"""StoryFlag ranges of the matches the story makes you lose."""
SCRIPTED_CHALLENGES = frozenset({
    # Kevin's Dragon Crash scenes of chapter 2 (games.dat 25, a scripted mini-match), after the matches against the
    # Inazuma KFT: the story stays at 2085 after the first one, moves to 2095 right after the second one (#155).
    (2085, 25), (2094, 25), (2095, 25),
    (7050, 39), (7130, 39),  # sumo shots of chapter 7
    (8141, 14),              # rugby shot of chapter 8
    (9030, 9), (9140, 39), (9150, 9),  # sumo shots of chapter 9
})
"""(StoryFlag, opponent) of the shots that the game counts as challenges lost whatever the player does (C67, C83),
read while they are played: the story moves on right after. Also compared with the values read when the loss is
seen: a short scene may be over before the client sees it being played (fast forward)."""


def points_left(total: int) -> int:
    """What remains of `total` points after a death: 20% are lost, rounded up."""
    return total - (total + 4) // 5


class MatchState(NamedTuple):
    phase: int
    our_goals: int
    their_goals: int
    friendly: int
    """games.dat entry of the friendly match chosen at Silvia's, or 0."""
    top_match: int
    """Node of the Top Match chosen at the governor's, or 0."""
    clock: int
    map_code: bytes = b""
    story_flag: int = 0
    challenge_losses: int = 0
    opponent: int = 0
    """games.dat entry of the last challenge."""
    scene_running: bool = False
    """An event scene is running (ram.SCENE_BUSY or ram.SCENE_STEP)."""


def match_state(on: bytes, over: bytes, goals: bytes, pending: bytes, clock: bytes, map_code: bytes = b"",
                story_flag: int = 0, challenge_losses: bytes = b"", opponent: bytes = b"",
                scene: bytes = b"") -> MatchState:
    phase = OUTSIDE if not on[0] else RESULT if over[0] else PLAYING
    return MatchState(phase, goals[0], goals[1], int.from_bytes(pending[:2], "little"),
                      int.from_bytes(pending[2:4], "little"), int.from_bytes(clock[:4], "little"), map_code,
                      story_flag, int.from_bytes(challenge_losses, "little"), int.from_bytes(opponent, "little"),
                      any(scene))


class DeathTracker:
    """What to do with the match state read at each pass of the client: send a death, make a match lost, reset."""

    def __init__(self) -> None:
        self.received: bool = False
        """A death was received and not applied yet."""
        self.clear()

    def clear(self) -> None:
        self.playing: bool = False
        self.counted: bool = False
        """The defeat of the current match is handled (a challenge may show it twice: result screen, then counter)."""
        self.forced: bool = False
        """The match being played is lost because of a received death: its defeat sends nothing."""
        self.challenge_losses: int | None = None
        self.fought: tuple[int, int] | None = None
        """(StoryFlag, opponent) of the last match or challenge seen being played."""

    def receive(self) -> None:
        self.received = True

    def on_title_screen(self) -> None:
        """Nothing is pending on the title screen: the counters of the save loaded next are not new defeats."""
        self.clear()
        self.received = False

    def in_game(self, state: MatchState, points_penalty: bool = False) -> tuple[bool, str | None]:
        """(send a death now, action for a received death: "lose" this match, take "points", "reset" to the title
        screen, or None)."""
        first_reading = self.challenge_losses is None
        if first_reading and state.phase != OUTSIDE and bytes((state.our_goals, state.their_goals)) == LOST_SCORE:
            self.forced, self.playing = True, state.phase == PLAYING  # forced before the client was restarted
        if self.forced and state.phase != PLAYING:
            self.forced, self.counted = False, True
        if state.phase == PLAYING:
            self.fought = state.story_flag, state.opponent
        story_flag, opponent = self.fought or (state.story_flag, state.opponent)
        challenge_lost = self.challenge_losses is not None and state.challenge_losses == self.challenge_losses + 1
        # Only right after the match was seen being played: MATCH_OVER may still be set when the next one starts.
        match_lost = state.phase == RESULT and self.playing and state.our_goals < state.their_goals
        self.challenge_losses = state.challenge_losses
        send = False
        if challenge_lost or match_lost:
            imposed = ((story_flag, opponent) in SCRIPTED_CHALLENGES
                       or (state.story_flag, state.opponent) in SCRIPTED_CHALLENGES if challenge_lost
                       else any(first <= story_flag <= last for first, last in SCRIPTED_MATCHES))
            send = not (self.counted or self.forced or imposed)
            self.counted = True
        if state.phase == PLAYING and not self.playing:
            self.counted, self.forced = False, False  # a new match
        self.playing = state.phase == PLAYING
        action = None
        if self.received:
            if state.phase == PLAYING:
                action, self.forced, self.received = "lose", True, False
            elif state.phase == OUTSIDE and points_penalty:
                action, self.received = "points", False
            elif state.phase == OUTSIDE and not state.scene_running:
                action, self.received = "reset", False
        elif self.forced and state.phase == PLAYING:
            action = "lose"  # keep the match lost until it ends (the clock starts again at each half)
        return send, action


def lose_writes(at: ram.Addresses, state: MatchState) -> list[tuple[int, bytes]]:
    """LOST_SCORE on the result score and on the screen, and the clock past the end of the half."""
    writes = [(at.match_goals, LOST_SCORE), (at.score_shown, LOST_SCORE), (at.score_shown_copy, LOST_SCORE)]
    if state.clock < END_OF_HALF:
        writes.append((at.match_time, END_OF_HALF.to_bytes(4, "little") * 2))
    return writes


def reset_writes(at: ram.Addresses) -> list[tuple[int, bytes]]:
    """Scene "title screen", then the scene manager's step that reads it (research/decisions.md, C63)."""
    return [(at.scene_mode, (1).to_bytes(4, "little")), (at.scene_step, (5).to_bytes(4, "little"))]
