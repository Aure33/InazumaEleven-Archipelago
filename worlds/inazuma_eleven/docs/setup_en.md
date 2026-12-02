# Inazuma Eleven setup guide

## Required software

- [Archipelago](https://github.com/ArchipelagoMW/Archipelago/releases) 0.6.8 or later
- [BizHawk](https://tasvideos.org/BizHawk/ReleaseHistory) 2.11 (melonDS core)
- Your own copy of Inazuma Eleven, European release: French (YEEF, revision 0) or English (YEEP, revision 0). The
  English release is experimental: its addresses were deduced from the French ones and are not tested in game yet.

## Installing the world

1. Download `inazuma_eleven.apworld` from the releases page.
2. Double-click it, or put it in the `custom_worlds` folder of your Archipelago installation.

## Generating a game

1. Get the template YAML from the releases page (or from the Options Creator of the Archipelago Launcher).
2. Put your YAML in the `Players` folder and run `ArchipelagoGenerate`.

## Playing

1. Open BizHawk and load your ROM. Start a new game or load your save.
2. In BizHawk, open Tools > Lua Console and load `data/lua/connector_bizhawk_generic.lua` from your Archipelago folder.
3. Start the **BizHawk Client** from the Archipelago Launcher and connect to the server with your slot name.

Messages such as "Found your ..." or "Received ..." appear in BizHawk. A chest still shows its original item: the client
takes it back at once. A chest opened while the client is not connected keeps its item; its check is sent when you
connect again.

## PopTracker pack

A PopTracker pack with the minimaps of the game can be built from your own ROM: see the README of the world's
repository. Connect it to the server with the AP button; the BizHawk Client sends it your story chapter and the area
you are in.
