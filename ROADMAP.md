# Roadmap

The aim is an [Archipelago](https://archipelago.gg) world for *Inazuma Eleven* (Nintendo DS, French ROM `YEEF`
rev. 0), played in BizHawk with the generic BizHawk Client and **without patching the ROM**.

Work is tracked on the [project board](https://github.com/users/Aure33/projects/3). Each phase below is a
[milestone](https://github.com/Aure33/InazumaEleven-Archipelago/milestones), and it ends with a result that can be
tested, not with a date.

## Scope of v1.0

The scope was decided on 2026-11-27 from the [feasibility study](research/faisabilite.md), which is in French.

- **Locations**: chests (142 with an item in the ROM), story matches (~14 plus ~14 scripted mini-matches), and the
  40 story milestones the game lists (in the French ROM: « Victoire sur Occulte ! », « Celia a rejoint le
  club ! »…).
- **Items**:
  - consumables are filler;
  - technique manuals and equipment are useful;
  - key items the game checks in the inventory are progression.
- **Goal**: win the Football Frontier (the final against Zeus).
- **Experimental**: lock story techniques until their item is received, starting with Axel Blaze's Fire Tornado.

Later, as options: wins against club teams, post-game challenges, recruitment, DeathLink.

## Milestones

| # | Milestone | Done when |
|---|---|---|
| M0 | Project setup | The board, labels, milestones, templates, ROADMAP, CONTRIBUTING and CI exist, and the first PR is merged with green checks |
| M1 | ROM data extraction | A script reads items, chests, matches, milestones and teams from the ROM and writes their names to `research/rom_names.md` |
| M2 | Memory map | `research/ram_map.md` lists the chest flags, the story flags, the inventory and the techniques, each one verified in game |
| M3 | Minimal world (v0.1.0) | A chapter 1 world generates, its tests pass in CI, and v0.1.0 is released |
| M4 | Minimal client (v0.2.0) | In a live test the client sends a check, receives an item, removes the original item and resends offline checks without duplicates |
| M5 | Full story (v0.x) | All chapters are in the world, key items are progression, the goal is the Football Frontier, and mass seed generation passes |
| M6 | Locked techniques (experimental) | Fire Tornado is locked until its item without breaking the Royal Academy match, or the idea is documented as dropped |
| M7 | First multiworld (v1.0.0) | A full multiworld with other players is finished without blocking, and v1.0.0 is released |
| M8 | PopTracker pack | A pack with the same logic as the world shows correct locations on a real seed |
| M9 | Options | Club teams, post-game challenges, recruitment and DeathLink are each in the world, tested and documented |

## Versions

- `0.x` until the first multiworld game, then `1.0.0`. The version is `world_version` in
  `worlds/inazuma_eleven/archipelago.json`.
- Each merge to `main` rebuilds the **`dev` pre-release**, which is for testing.
- Stable versions are published by pushing a tag `vX.Y.Z` (see [CONTRIBUTING.md](CONTRIBUTING.md#releases)).
