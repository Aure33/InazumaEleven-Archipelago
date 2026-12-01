# Inazuma Eleven

## What does randomization do to this game?

The items found in chests are shuffled across the multiworld. Winning story matches also sends checks. The game
itself is not changed: a client reads and writes the game's memory while you play in BizHawk.

This first version (0.1.0) holds **chapter 1 only**: the chests that can be reached during chapter 1 and the four
matches of the chapter (Rugby Club, Football Club, Sumo Club, Royal Academy). The goal is the end of chapter 1.

## What items are shuffled?

The contents of the chests: drinks and food, equipment (kits, boots, gloves, bracelets, pendants), technique
manuals, formations, Motivation Points, and the keys of the locked club rooms. The keys are the only progression
items: a locked door checks its key in your bag every time you use it.

Some keys are not in chests in the original game (people give them, or nothing does): they are added to the pool when
a room needs them.

## What does another world's item look like?

Nothing appears in the game: the chest gives its original item, which the client takes back.

## Which version of the game?

The French release (game code YEEF, revision 0). The English release (YEEP) is planned.

## Is the client ready?

Not yet: the BizHawk client comes with version 0.2.0. Version 0.1.0 only generates seeds.
