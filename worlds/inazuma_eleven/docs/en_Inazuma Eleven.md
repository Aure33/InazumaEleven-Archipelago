# Inazuma Eleven

## What does randomization do to this game?

The items found in chests are shuffled across the multiworld. Winning story matches and reaching story milestones
also send checks. The game itself is not changed: a client reads and writes the game's memory while you play in
BizHawk.

The whole story is in: 137 chests, the 26 story matches and 32 story milestones. New chests appear as the story
goes on: each chest is only there from a given chapter, and the logic knows it. Five more chests only appear after the
end of the story (Divine gloves, Divine boots, F-Phoenix, Counter Strike, F-Heaven's Gate): they are locations with the
goal inazuma_08. The **Goal** option sets where the game ends:
- **zeus**: win the Football Frontier final against Zeus and watch the credits (the whole story);
- **royal_academy**: win the Football Frontier regional final against Royal Academy (the end of chapter 6);
- **inazuma_08**: after the end of the story, beat Inazuma 08 at the end of the governor's Top Matches route (talk
  to him in his office, on the 2nd floor of the main building). The eight teams before it are locations; The Woods
  must be beaten with a team of Air players only and The Mountains with Fire players only, so recruit enough players
  of those elements first;
- **fallen_zeus**: the same route's other branch, ending with Ultra Zeus (Fallen Zeus in English). The Windies must be
  beaten with a team of Earth players only and The Fires with Wood players only;
- **both**: both branches; the game is won once Inazuma 08 and Ultra Zeus are beaten (all four elements are needed);
- **chapter**: the end of the chapter chosen in **Goal Chapter** (10, the default, is the whole story).

Only the locations you can do before the goal are included.

With the **Progressive Chapters** option (on by default), each new chapter waits for one more **Progressive Chapter**
item: 9 for the whole story, fewer with an earlier goal. You win the last match of a chapter, the next one starts and
gives you its first objective, but nothing happens there until you have the item. BizHawk says so. Once you receive it,
go to the objective (leave the place and come back if you are already there). Meanwhile you can walk around, and the
logic knows which locations each chapter needs. The client holds the story back: stay connected while you play, as a
chapter started without the client is not held afterwards.

While a chapter waits, the game can close a few things: the gym (start of chapter 3), and Silvia or Celia can be away
from the club room. So nothing you need to go on is ever placed there: friendly matches, challenge and recruit
locations, and the gym chests of chapter 2 hold other items (except those that no later chapter wait can follow).

With the **Friendly Matches** option, winning a friendly match against each team of Silvia's first competition route
sends a check too: Occult, Wild, Brainwashing, Otaku, Royal Academy, Shuriken, Farm and Kirkwood. Talk to Silvia in the
club room: from chapter 3 on, each team the story has beaten joins her route, and the teams of a branch are played in
order. With the post-game goals, Fallen Zeus, who joins the route after the end, is one too.

With **Friendly Match Grades** on top of it, the rank you win with sends checks as well. The rank only depends on the
goal difference: B for a win by 1 or 2 goals, A by 3 or 4, S by 5 or more. `a` adds one rank A check per team;
`a_and_s` adds a rank S check too, where nothing needed to go on is ever placed. A rank S sends the rank A check with
it, and the game keeps your best rank, so a rematch never takes one away.

With the goals **inazuma_08**, **fallen_zeus** and **both**, the matches of the governor's route are checks as well (the
branch(es) that lead to the goal). Friendly Matches adds the other branch, and Friendly Match Grades adds ranks on both
(none on Inazuma 08 itself). Nothing needed to go on is placed on the other branch.

With the **Challenge Wins** option, winning challenges sends checks at 1, 3, 5, 10, 15, 20, 25, 30, 40 and 50 wins
(the option sets how many of these tiers are in). Challenges are the mini-matches against club teams that you meet at
random while walking around, from chapter 2 on. The game keeps the count in your save, so wins made while the client
is closed still count. Story mini-matches do not count: the client takes them away once the story has reached them, as
if each was won (one the story lets you skip after a loss, such as the Love Allers one, then costs one challenge more).

With the **Recruits** option, recruiting players sends checks at 1, 2, 3, 5, 8, 10, 15, 20, 25 and 30 players (the
option sets how many of these tiers are in). From chapter 2 on, talk to Celia in the club room and ask her to search for
a player; her search only moves on while you walk around outside the club room, and she calls you when it is done. Back
in the club room, choose a player (paid in Friendship Points), find him where Celia says, win his challenge and add him
on the "Add member" screen. Only players beyond the story team count (the two guests of the first rugby mini-match do
not), and the team is kept in your save.

With the **Special Recruits** option, the seven players of the milestones screen who join outside the story are
locations:
- Paul Peabody, from chapter 1: ask him 27 times to join (he waits in the main building, then near the sport clubs,
  then by the tennis courts);
- Shaun Staid, Boe Tyer, Char Shumaker, Jen Quibble and Scout Messenger: ask Celia to search for them by name. They
  only accept a team of level 16 (Staid), 21 (Tyer, Shumaker) or 26 (Quibble, Messenger): in logic from chapter 6, 8 and
  10;
- Erik Eagle, late in chapter 10 or after the end: go to the hospital hall with Bobby Shearer in your party.

With **Shop Checks** (1 to 8; 0 by default), the cheapest goods of six shops are checks: the school shop, the two sports
shops, the two stores and the sweet shop (from chapter 4). While you are in the shop, each of those goods is named after
the item it holds and the player it is for (you included); the description under the list is still the original good's.
Buy it once to send the check (you pay the usual price and do not keep that copy; if you buy several at once, you keep
the others); after that it is sold as usual, under its own name. Buy while the client is connected. Nothing needed to go
on is ever sold.

When you open a chest, the game says what it really holds, and for whom when the item is another player's. This is
done by the client: the chest has to be opened while it is connected.

With **Experience Multiplier** (`x1_25`, `x1_5`, `x2`, `x3`, `x4` or `x5`; `x1` by default), matches and challenges give
your players that much more experience, and they level up as usual. It works while the client is connected; parts of a
point are lost, and the end of match screen may still show the normal amount.

With **DeathLink**, every defeat is a death: a match lost (story, friendly or Top Match, with or without a Game Over)
or a challenge (mini-match) lost. Running away from a challenge does not count, nor do the defeats the story imposes
(the first half against Royal Academy or Zeus, the shots you cannot stop). When
someone else dies, the match you are playing (or the challenge) is lost at once (0-40), and this defeat sends no death
back. Anywhere else, what happens depends on the **Death Link Penalty** option:
- **points** (default): you lose 20% of your Motivation and Friendship Points, and BizHawk says how many;
- **title_screen**: the game goes back to the title screen, as after a Game Over (once the dialogue or cutscene on screen
  is over): choose Continue to go on from your last save.

## What items are shuffled?

The contents of the chests: drinks and food, equipment (kits, boots, gloves, bracelets, pendants), technique
manuals, formations, Motivation and Friendship Points, and the keys of the locked club rooms. The keys and the
Progressive Chapters are the progression items: a locked door checks its key in your bag every time you use it. Some keys are not in chests in the
original game (people give them, or nothing does): they are added to the pool when a room needs them.

With the experimental **Story Techniques** option, the six techniques the story teaches are items too: Axel Blaze's
Fire Tornado and Inazuma Drop, Kevin Dragonfly's Dragon Crash, Mark Evans' Majin The Hand and Triple Defence, Nathan
Swift's Fire Rooster. When the story teaches one before you receive it, the client takes it back; it comes back as
soon as you receive it. The story goes on without them.

## What does another world's item look like?

Nothing appears in the game: the chest gives its original item, which the client takes back, and BizHawk shows what
the chest held and for whom.

## Which version of the game?

The European releases, revision 0: English (game code YEEP), French (YEEF) and Spanish (YEES, experimental: not yet tested in game).
Names of items and places in Archipelago stay in English.

## Is there a tracker?

Yes: a PopTracker pack, built from your own ROM (see the README of the world's repository). It shows every room with
its minimap and a pin on each chest, where it stands in the room; it follows the area you are in and the story chapter you have reached.

## How do I play?

With the generic BizHawk Client of Archipelago: see the setup guide.
