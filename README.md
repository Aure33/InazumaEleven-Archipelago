# Inazuma Eleven (DS) for Archipelago

[![Tests](https://github.com/Aure33/InazumaEleven-Archipelago/actions/workflows/tests.yml/badge.svg)](https://github.com/Aure33/InazumaEleven-Archipelago/actions/workflows/tests.yml)

This is a work in progress: an [Archipelago](https://archipelago.gg) multiworld integration for *Inazuma Eleven*
(Nintendo DS), played in BizHawk with the generic BizHawk Client. The ROM is not modified; a client reads and writes
the game's memory.

You need your own copy of the game, European release, **English** (game code `YEEP`), French (`YEEF`) or Spanish (`YEES`, experimental), revision 0:
this repository contains no ROM and no game data.

## How to play (short version)

1. Install `inazuma_eleven.apworld` from the [latest release](https://github.com/Aure33/InazumaEleven-Archipelago/releases/latest)
   (double-click it). Whoever **generates** the multiworld needs it; the other players do not.
2. Fill in a YAML (template in the release) and generate the multiworld as usual. Custom worlds are generated
   locally; the result can then be hosted on archipelago.gg or on your own computer.
3. Open your `AP_..._<name>.apie1` file: BizHawk starts with your ROM and the connector script, and the BizHawk Client
   opens. Connect to the server and type your slot name.

The [setup guide](worlds/inazuma_eleven/docs/setup_en.md) has every step.

- [Roadmap](ROADMAP.md): scope of v1.0 and milestones
- [Project board](https://github.com/users/Aure33/projects/3)
- [Contributing](CONTRIBUTING.md): workflow, labels, releases
- [Changelog](CHANGELOG.md)

## PopTracker pack

A [PopTracker](https://github.com/black-sliver/PopTracker) pack shows every room that holds a chest, with its minimap
from the game and a pin on each chest, where it stands in the room, and a Story tab with the matches and milestones of each chapter. With the
Archipelago connection of PopTracker it follows your game: received keys and Progressive Chapters, checked locations, the story chapter you
have reached (what you can open now) and the area you are in.

Every release has the pack: `inazuma_eleven_poptracker.zip`. Its room cards show grey boxes (with the pins at the
right places), because the minimaps come from the game and are never published. To get them, build the pack from your own ROM:

```sh
python3 -m venv research/.venv && research/.venv/bin/pip install -r research/requirements.txt
research/.venv/bin/python research/scripts/minimap.py render build/tracker_assets/minimaps "<your ROM>"
ARCHIPELAGO=<Archipelago source checkout> <its Python> tools/build_poptracker.py    # pack in build/poptracker/
```

Then copy `build/poptracker/inazuma_eleven.zip` into the `packs` folder of PopTracker, load "Inazuma Eleven
Archipelago" and connect with the AP button (server, slot name). The BizHawk Client must be connected too: it sends
your chapter and map.

## License

[MIT](LICENSE). The repository holds no game data: the ROM, saves and anything extracted from the game stay on your
computer.
