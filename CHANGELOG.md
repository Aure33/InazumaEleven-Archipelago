# Changelog

This file lists the notable changes to the world. Versions follow `world_version` in
`worlds/inazuma_eleven/archipelago.json`. The `Unreleased` section becomes the notes of the `dev` pre-release.

## Unreleased

### Changed
- PopTracker pack: the pack of a stable release (from 0.16.1 on) shows the room minimaps instead of grey boxes.

## 0.16.1 - 2026-12-21

DeathLink fixes. Replace the apworld; games already generated keep working.

### Fixed
- DeathLink: the two chapter 2 scenes where Kevin uses Dragon Crash, after the matches against the Inazuma KFT, no
  longer send a death. The game counts them as challenges lost whatever the player does. This was also the death seen
  "after a won match" with fast forward: the first scene comes right after the match.
- DeathLink: a challenge lost by the story is recognised even when the client did not see it being played (fast
  forward).

## 0.16.0 - 2026-12-13

The Spanish game can now be used. Replace the apworld; games already generated keep working.

### Added
- The European Spanish release (`YEES`, revision 0), with Spanish messages in chests. Archipelago item names stay in
  English.

## 0.15.0 - 2026-12-09

Two new goals on the governor's route. They apply to new games only: games already generated keep working.

### Added
- Goal **fallen_zeus** (the governor's other branch, up to Ultra Zeus) and goal **both** (win once Inazuma 08 and Ultra
  Zeus are beaten). New games only.

## 0.14.0 - 2026-12-09

Shops, real items in chests, the whole governor route, and a DeathLink fix.

### Fixed
- **DeathLink**: the client misread the match state (it followed the opposing team's form, which depends on the goal
  difference). A match lost by one or two goals sent no death; a match 3 goals behind sent one before it was over; a
  death received while leading by 3 goals took points instead of losing the match. All fixed; replace the apworld, games
  already generated keep working.

### Added
- Option **Shop Checks** (0 by default, up to 8 goods per shop): the first purchase of a good in one of the six shops
  sends a check, and the shop shows what you will get. New games only; new Shops tab in the PopTracker pack.
- **Chests say what they hold**: opening one shows the Archipelago item (and the player it is for) instead of the
  game's original item. This is in the client, so it also works in games already generated.
- Goal `inazuma_08`: with Friendly Matches, the other branch of the governor's route (up to Fallen Zeus) is made of
  checks too, and Friendly Match Grades adds rank checks on both branches. New games only.

## 0.13.0 - 2026-12-08

An experience multiplier. It applies to new games only: games already generated keep working.

### Added
- Option **Experience Multiplier** (`x1` by default, up to `x5`, with `x1_25` and `x1_5`): more experience from matches
  and challenges, while the client is connected. New games only.

## 0.12.0 - 2026-12-08

Rank checks for friendly matches. The new option applies to new games only: games already generated keep working.

### Added
- Option **Friendly Match Grades** (off by default, with Friendly Matches): `a` adds a rank A check for each team of
  Silvia's route (win by 3 goals or more), `a_and_s` also a rank S check (by 5 or more), which never holds a key or a
  chapter item. The PopTracker pack shows them.

## 0.11.0 - 2026-12-08

Chapters can now wait for an item. This applies to new games only: games already generated keep working and their
story is never held back.

### Added
- Option **Progressive Chapters**, **on by default**: each new chapter waits for one more Progressive Chapter item
  (9 for the whole story). The chapter starts and shows its objective, but nothing happens there until the item is
  received. A YAML file that does not name the option now gets it: set `progressive_chapters: false` to play as before.
  The PopTracker pack shows how many you have. With the option on, keys and Progressive Chapters are never placed
  where a waiting story can shut you out: friendly matches, challenge and recruit locations, and the gym chests of
  chapter 2.

## 0.10.0 - 2026-12-05

DeathLink: a death received outside a match now costs points instead of sending you to the title screen. Games already
generated and their saves keep working: only the apworld has to be replaced.

### Added
- Option **Death Link Penalty**: what a death received outside a match does. `points` (default): you lose 20% of your
  Motivation and Friendship Points, said in BizHawk; `title_screen`: back to your last save, as before. Games already
  generated use `points`.

### Fixed
- **DeathLink**: restarting the BizHawk Client during a match lost because of a received death sent a death back.

## 0.9.1 - 2026-12-04

DeathLink: every defeat counts, and a received death no longer freezes a dialogue. Games already generated and their
saves keep working: only the apworld has to be replaced.

### Changed
- **DeathLink**: every defeat now sends a death: matches without a Game Over and challenges too. Running away and
  the defeats the story imposes do not count.
- **DeathLink**: a death received during a match now makes it 0-40 (before: one goal behind, which could be equalised
  during the added time).

### Fixed
- **DeathLink**: a death received during a dialogue or a cutscene froze the game. It now waits until the scene is over.

## 0.9.0 - 2026-12-04

One file to start everything.

### Added
- **Patch file**: generation writes `AP_..._<name>.apie1` for each Inazuma Eleven player. Opening it starts BizHawk
  with your ROM (English or French, checked first) and the connector script, and opens the BizHawk Client. The game
  is not changed: the file only copies your ROM.

## 0.8.1 - 2026-12-04

PopTracker pack: pins on the minimaps.

### Changed
- PopTracker pack: each chest pin now sits on its chest on the room's minimap, instead of in a row under it.
- PopTracker pack: door keys turn on and off with a left click (before, only a right click turned them off).

## 0.8.0 - 2026-12-03

Fixes from the first multiworld game, and the chests after the end.

### Added
- **Chests after the end**: the five chests that only appear after the end of the story (Divine gloves, Divine boots,
  F-Phoenix, Counter Strike, F-Heaven's Gate; checked in game) are locations with the goal inazuma_08, in the "After
  the End" region and on the PopTracker pack.

### Fixed
- **Chests appear chapter by chapter**: each chest is only there from a chapter written in its map's script, and
  the logic now knows it. Before, 111 of the 142 chests were in logic too early, some club keys among them (Baseball
  club key: chapter 3, Tennis: 4, Dojo: 5, Gym: 6, Swimming: 7), so a seed could ask for a chest that was not there
  yet. The PopTracker pack follows.
- **Shopping Arcade**: people block its entrance until the middle of chapter 6 ("Go to the arcade's noodle
  restaurant!"); its chests and the rooms behind it are now in logic from chapter 6, not 5.
- **Challenge Wins**: story mini-matches no longer count as challenges. The game counts every mini-match won, the
  story's too, so the first tiers were sent by the story alone ("Win 5 Challenges" by the end of chapter 6); the client
  now takes the story ones away.
- **Recruits**: the two guests of the rugby mini-match of the prologue (Miles Ryan, Ort Omaton), who stay in the team
  list, no longer count as recruits ("Recruit 2 Players" was sent in chapter 1).
- Docs: a lost story match only counts for DeathLink when it ends in a Game Over; some (Street Sally's) can simply be
  replayed.

## 0.7.0 - 2026-12-03

DeathLink and special recruits.

### Added
- Option **Special Recruits**: the seven players of the milestones screen who join outside the story (Paul Peabody,
  Shaun Staid, Boe Tyer, Char Shumaker, Jen Quibble, Scout Messenger, Erik Eagle) are locations, each in logic from
  the chapter where it can be done. The PopTracker pack shows them with the milestones.
- **DeathLink**: losing a match is a death (a story match lost, which ends in a Game Over, or a friendly match or Top
  Match lost; matches the story makes you lose and challenges do not count). A received death makes the match or
  challenge being played lost at once; anywhere else the game goes back to the title screen, as after a Game Over, so
  you go on from your last save.

## 0.6.0 - 2026-12-03

Challenge wins and recruits.

### Added
- Option **Challenge Wins**: checks for winning 1, 3, 5, 10, 15, 20, 25, 30, 40 and 50 challenges (the random
  mini-matches against club teams, from chapter 2 on); the option sets how many of these tiers are in (0, the default:
  none). The count is kept in the game's save. The PopTracker pack shows them on the Story tab, in chapter 2.
- Option **Recruits**: checks for recruiting 1, 2, 3, 5, 8, 10, 15, 20, 25 and 30 players through Celia's search, from
  chapter 2 on (players of the story team do not count); the option sets how many of these tiers are in (0, the
  default: none). The PopTracker pack shows them on the Story tab, in chapter 2.

## 0.5.0 - 2026-12-02

Four goals, friendly matches and story techniques.

### Added
- Option **Goal**: `zeus` (the final, the whole story), `royal_academy` (the regional final, end of chapter 6) or
  `chapter` (the end of the chapter set in Goal Chapter, the default), or `inazuma_08`: after the end, beat Inazuma 08
  on the governor's Top Matches route, whose eight teams before it are locations (two need a team of a single
  element), as are "We won the national championship!" and, with Friendly Matches, Fallen Zeus. Only the locations
  you can do before the goal are included.
- Option **Friendly Matches**: winning a friendly match against each of the eight teams of Silvia's first competition
  route (from chapter 3 on) sends a check. The PopTracker pack shows them on the Story tab.
- Experimental option **Story Techniques**: the six techniques the story teaches (Fire Tornado, Inazuma Drop, Dragon
  Crash, Majin The Hand, Triple Defence, Fire Rooster) are items. The client takes one back when the story teaches it
  before you receive it, and gives it back once received.
- The PopTracker pack comes with every release (`inazuma_eleven_poptracker.zip`), with grey boxes in place of the
  minimaps; build it from your ROM to get them.

### Changed
- The game page describes the whole story, the options and the PopTracker pack.
- Chest locations use the official English room names, read from the ROM (the name shown above the minimap): for
  example "Clubhouse Yard - Milk" is now "Sport Clubs - Milk". Location IDs do not change. The outdoor gym area is
  "Gym Area", to tell it from the gym itself.

## 0.4.0 - 2026-12-02

English release and PopTracker pack.

### Added
- PopTracker pack, built from your own ROM (`tools/build_poptracker.py`, see the README): one card per room with its
  minimap and a pin per chest, a Story tab with the matches and milestones of each chapter, the same logic as the
  world (door keys) plus the story chapter you have reached.
- The BizHawk Client stores your current map and story chapter in the server's data storage, for the pack: it opens
  the tab of your area and shows what you can open now.
- Support of the English European release (YEEP), tested in game: checks, received items, chest items taken back,
  goal and the PopTracker pack.

## 0.3.0 - 2026-12-01

The whole story.

### Added
- The whole story (Goal Chapter 1 to 10, default 10): the 142 chests, 26 story matches and 32 story milestones.
  With chapter 10 the goal is the end of the game: win the Football Frontier final and watch the credits.
- Places only the story visits (Royal Academy, Wild Jr High, Zeus Stadium) never hold progression items.

## 0.2.0 - 2026-12-01

Playable with the BizHawk Client (chapter 1).

### Added
- BizHawk client: sends opened chests, won story matches and story milestones (also those done while it was away),
  gives received items (bag or Motivation / Friendship Points) and takes back the original item of a chest. The
  number of items given is kept in the game's save, so reloading never gives them twice.
- Goal: the end of chapter 1 is sent to the server.

## 0.1.0 - 2026-12-01

Generates seeds; not playable yet (the BizHawk client comes with 0.2.0).

### Added
- First world (chapter 1): the 91 chests that can be reached during chapter 1 and the four matches of the chapter
  (Rugby Club, Football Club, Sumo Club, Royal Academy). Goal: the end of chapter 1.
- The keys of the locked club rooms are progression items; keys that no chest holds in the original game are added to
  the pool when a room needs them.
- Project setup: roadmap, contributing guide, issue and pull request templates, CI (hygiene checks, world tests,
  `dev` pre-release, tagged releases).
