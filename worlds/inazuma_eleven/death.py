"""DeathLink (option death_link, research/decisions.md, C63 and D44).

A death is a lost match:
- a story match lost ends in a Game Over and the title screen;
- a friendly match (Silvia) or a Top Match (the governor) lost just ends: no Game Over.
Some story matches are lost on purpose by the story (the first half against Royal Academy, 0-20): no Game Over follows,
so they never count. The result screen closes about 9 s before the title screen (Celia's words, "FIN DE LA PARTIE"), so
a defeat waits for the title screen, unless another match starts, the map changes or the story goes on first.
Challenges (mini-matches) do not count, and neither does a match lost on penalties (the goals stay equal).

A received death:
- during a match or a challenge, makes it lost at once: the score goes to 0-40 and the clock to the end of the half
  (a story match then ends in its Game Over, so the player goes back to the last save). The game still plays some
  added time: with one goal of difference the player could equalise;
- elsewhere, sends the game back to the title screen at once, as a Game Over does: the player goes on from the last
  save;
- on the title screen, is dropped.
A match lost because of a received death sends nothing back.
"""
from __future__ import annotations

from typing import NamedTuple

from . import ram

OUTSIDE, PLAYING, RESULT = 0, 1, 2
"""Values of ram.MATCH_PHASE."""
END_OF_HALF = 54_000
"""Clock written to end the half being played: the longest half is 30 min (54 000 in 1/30 s); a shorter half or a
challenge ends too, as soon as the clock is past its end."""
LOST_SCORE = bytes([0, 40])
"""Score (us, them) of a match lost because of a received death: too far to come back during the added time."""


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


def match_state(phase: bytes, goals: bytes, pending: bytes, clock: bytes, map_code: bytes = b"",
                story_flag: int = 0) -> MatchState:
    return MatchState(phase[0], goals[0], goals[1], int.from_bytes(pending[:2], "little"),
                      int.from_bytes(pending[2:4], "little"), int.from_bytes(clock[:4], "little"), map_code,
                      story_flag)


class DeathTracker:
    """What to do with the match state read at each pass of the client: send a death, make a match lost, reset."""

    def __init__(self) -> None:
        self.lost: MatchState | None = None
        """State when a match ended lost, until what follows it (Game Over or not) is seen."""
        self.lost_sent: bool = False
        self.forced: bool = False
        """The match being played is lost because of a received death: its defeat sends nothing."""
        self.received: bool = False
        """A death was received and not applied yet."""

    def receive(self) -> None:
        self.received = True

    def on_title_screen(self) -> bool:
        """The game is on the title screen. True: send a death (the Game Over of a story match lost by the player)."""
        send = self.lost is not None and not self.lost_sent and not self.forced
        self.clear()
        self.received = False
        return send

    def clear(self) -> None:
        self.lost, self.lost_sent, self.forced = None, False, False

    def in_game(self, state: MatchState) -> tuple[bool, str | None]:
        """(send a death now, action for a received death: "lose" this match, "reset" to the title screen, or None)."""
        send = False
        if self.lost is not None and not self.forced and (
                state.phase == PLAYING or state.map_code != self.lost.map_code
                or state.story_flag != self.lost.story_flag):
            # The game went on without a Game Over: a story match lost on purpose by the story, or the friendly
            # match already counted.
            self.clear()
        if self.forced and state.phase != PLAYING:
            # The match lost because of a received death is over (its result screen may pass between two readings):
            # its defeat is handled, it sends nothing.
            self.lost, self.lost_sent, self.forced = state, True, False
        elif state.phase == RESULT and self.lost is None and state.our_goals < state.their_goals:
            self.lost = state
            # No Game Over after a friendly match or a Top Match: its defeat is the death.
            if state.friendly or state.top_match:
                send, self.lost_sent = True, True
        action = None
        if self.received:
            if state.phase == PLAYING:
                action, self.forced, self.received = "lose", True, False
            elif state.phase == OUTSIDE:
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
