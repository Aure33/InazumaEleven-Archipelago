# Inazuma Eleven setup guide

## Required software

- [Archipelago](https://github.com/ArchipelagoMW/Archipelago/releases) 0.6.8 or later
- [BizHawk](https://tasvideos.org/BizHawk/ReleaseHistory) 2.11 (melonDS core)
- Your own copy of Inazuma Eleven, European release: English (YEEP), French (YEEF) or Spanish (YEES, experimental), revision 0

## Installing the world

1. Download `inazuma_eleven.apworld` from the releases page.
2. Double-click it, or put it in the `custom_worlds` folder of your Archipelago installation.

## Generating a game

1. Get the template YAML from the releases page (or from the Options Creator of the Archipelago Launcher).
2. Put your YAML in the `Players` folder and run `ArchipelagoGenerate`.

Generation writes a file for each Inazuma Eleven player, `AP_..._<name>.apie1`, in the output zip (the room page of
archipelago.gg offers it too). Give each player their own.

## Playing

1. Open your `.apie1` file (double-click it, or "Open Patch" in the Archipelago Launcher). The first time, Archipelago
   asks for your ROM (English, French or Spanish) and for `EmuHawk.exe`, then remembers them.
2. BizHawk starts with your ROM and the connector script, and the **BizHawk Client** opens. Start a new game, or load
   your save, then connect the client to the server (`/connect <address>`) and type your slot name.

The file changes nothing in the game: it only checks your ROM and copies it next to the file. BizHawk names saves
after the game, not the file: every copy uses the same save, so a new game overwrites the previous one. Without the file, do it by hand: open BizHawk and load your ROM; open Tools > Lua Console and load
`data/lua/connector_bizhawk_generic.lua` from your Archipelago folder; start the **BizHawk Client** from the
Archipelago Launcher and connect.

Messages such as "Found your ..." or "Received ..." appear in BizHawk. A chest still shows its original item: the client
takes it back at once. A chest opened while the client is not connected keeps its item; its check is sent when you
connect again.

## PopTracker pack

Download `inazuma_eleven_poptracker.zip` from the release and put it in the `packs` folder of PopTracker. Load
"Inazuma Eleven Archipelago" and connect it to the server with the AP button; the BizHawk Client sends it your story
chapter and the area you are in.

The released pack shows grey boxes in place of the room minimaps, which come from the game (the chest pins are at
the same places). To get them, build the
pack from your own ROM: see the README of the world's repository.
