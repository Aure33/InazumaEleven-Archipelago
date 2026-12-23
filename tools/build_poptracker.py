"""Build the PopTracker pack of the world from its own data, so the two never diverge (issue #22).

The pack shows every room that holds a chest as a card: the room's minimap from the game (top screen) with a pin on
each chest, where it stands in the room (tools/poptracker_pins.json, made from the ROM by
`research/scripts/minimap.py pins`), and a Story tab with the matches and milestones of each chapter. The minimaps come from the player's own
ROM: extract them first (they never go into the repository):
    research/.venv/bin/python research/scripts/minimap.py render build/tracker_assets/minimaps "<ROM>"
Then run with the Python of the Archipelago clone (it imports the world):
    ~/Coding/ArchipelagoRom/Archipelago/.venv/bin/python tools/build_poptracker.py [--deploy <PopTracker packs folder>]
Output: build/poptracker/inazuma_eleven/ and build/poptracker/inazuma_eleven.zip. Without the minimaps the cards get
a grey box of the same size instead, with the pins at the same places (the pack still works); with --require-minimaps
the build fails instead. tools/release_pack.sh publishes the complete pack on a stable release.

Logic: the same as rules.py, location by location (door keys), plus the story chapter the player has reached: the
world never locks a chapter, but a chest of chapter 5 cannot be opened before the story gets there. Autotracking uses
the Archipelago connection of PopTracker: received items and checked locations come from the server, slot_data gives
the goal chapter (later locations are hidden), and the client stores the current map and chapter in the server's data
storage (client.tracker_keys): the pack sets the chapter and opens the tab of the area.
"""
from __future__ import annotations

import itertools
import json
import math
import os
import shutil
import sys
from collections import defaultdict
from pathlib import Path

REPO = Path(__file__).resolve().parent.parent
ARCHIPELAGO = Path(os.environ.get("ARCHIPELAGO", Path.home() / "Coding/ArchipelagoRom/Archipelago"))
sys.path.insert(0, str(ARCHIPELAGO))

from PIL import Image, ImageDraw, ImageFont

from worlds.inazuma_eleven.chapters import LAST_LOCKED_CHAPTER, items_needed
from worlds.inazuma_eleven.client import tracker_keys
from worlds.inazuma_eleven.items import DOOR_KEYS, ITEM_NAME_TO_ID, PROGRESSIVE_CHAPTER, PROGRESSIVE_CHAPTER_ID
from worlds.inazuma_eleven.location_data import CHESTS, SHOPS, STORY_MILESTONES, ChestData
from worlds.inazuma_eleven.locations import (
    CHALLENGE_CHAPTER,
    CHALLENGES,
    FRIENDLY_GRADES,
    FRIENDLY_MATCHES,
    LAST_CHAPTER,
    LOCATION_NAME_TO_ID,
    MILESTONE_CHAPTERS,
    RECRUIT_CHAPTER,
    RECRUITS,
    SHOP_GOODS,
    SIDE_TOP_MATCHES,
    SPECIAL_RECRUIT_CHAPTERS,
    SPECIAL_RECRUITS,
    STORY_MATCHES,
    TOP_GRADES,
    TOP_MATCHES,
)
from worlds.inazuma_eleven.options import POST_GAME_CHAPTER

OUT = REPO / "build/poptracker/inazuma_eleven"
MINIMAPS = REPO / "build/tracker_assets/minimaps"
PINS = json.loads((REPO / "tools/poptracker_pins.json").read_text())
"""Per map: the minimap it shows and its useful frame (pixels); per chest and map: its pixel on that minimap."""
VERSION = json.loads((REPO / "worlds/inazuma_eleven/archipelago.json").read_text())["world_version"]
FONT = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
BACKGROUND, GOLD, WHITE = (24, 24, 30), (245, 215, 120), (235, 235, 235)

# Door keys (progression, rules.py): PopTracker code, colour of the generated icon, short label.
KEYS = {"Baseball club key": ("baseball", (200, 70, 60), "BB"), "Tennis club key": ("tennis", (120, 190, 60), "TE"),
        "Athletics club key": ("athletics", (230, 140, 40), "AT"), "Cycling club key": ("cycling", (60, 140, 220), "CY"),
        "Dojo key": ("dojo", (150, 100, 60), "DO"), "Swimming club key": ("swimming", (40, 180, 200), "SW"),
        "Gym key": ("gym", (170, 80, 190), "GY"), "Gym storeroom key": ("storeroom", (120, 90, 160), "GS"),
        "Tower hut key": ("towerhut", (110, 110, 120), "TH")}
assert set(KEYS) == DOOR_KEYS, "every door key of the world needs an icon here"

# One tab per group of rooms, chosen by the start of the map code (the same prefixes open the tab when following the
# player).
BOARDS = (("Raimon Outside", ("mr01b",)), ("Raimon Buildings", ("mr01i",)), ("Inazuma Town", ("mr02",)),
          ("Away", ("mr03", "mr04", "mr05", "mr06")))
COLUMNS, CARD_W, THUMB_W, THUMB_H, TITLE_H, GAP = 4, 360, 340, 260, 28, 14
PIN = 18
STORY_COLUMNS, STORY_W, STORY_H = 2, 620, 296
SHOP_W, SHOP_H = 560, 64


def font(size: int) -> ImageFont.FreeTypeFont | ImageFont.ImageFont:
    try:
        return ImageFont.truetype(FONT, size)
    except OSError:
        return ImageFont.load_default()


def place_of(data: ChestData) -> str:
    return data.name.split(" - ", 1)[0]


def thumbnail(map_code: str) -> tuple[Image.Image, tuple[int, int], float]:
    """The room's minimap cut to its useful frame and scaled to fit the card (a grey box of the same size without the
    extracted images), with the frame's corner and the scale, to put the pins on it."""
    info = PINS["maps"][map_code]
    left, top, right, bottom = info["crop"]
    scale = min(THUMB_W / (right - left), THUMB_H / (bottom - top), 2)
    size = (max(1, round((right - left) * scale)), max(1, round((bottom - top) * scale)))
    path = MINIMAPS / f"{info['minimap']}.png"
    if path.exists():
        image = Image.open(path).convert("RGB").crop((left, top, right, bottom))
        image = image.resize(size, Image.NEAREST if scale >= 1 else Image.LANCZOS)
    else:
        image = Image.new("RGB", size, (60, 60, 70))
        draw = ImageDraw.Draw(image)
        for i, line in enumerate(("Minimap: build the", "pack from your ROM")):
            draw.text((size[0] // 2, size[1] // 2 + (i * 2 - 1) * 9), line, font=font(13), fill=WHITE, anchor="mm")
    return image, (left, top), scale


def spread(points: dict[str, tuple[float, float]], bounds: tuple[int, int, int, int]) -> dict[str, tuple[int, int]]:
    """Push apart the pins of chests that stand side by side, so each one can be clicked; keep them in the card."""
    spots = {name: [x, y] for name, (x, y) in points.items()}
    for _ in range(60):
        moved = False
        for a, b in itertools.combinations(sorted(spots), 2):
            (ax, ay), (bx, by) = spots[a], spots[b]
            dx, dy = bx - ax, by - ay
            distance = math.hypot(dx, dy)
            if distance < PIN + 2:
                if distance < 0.01:
                    dx, dy, distance = 1.0, 0.0, 1.0
                push = (PIN + 2 - distance) / 2
                spots[a] = [ax - dx / distance * push, ay - dy / distance * push]
                spots[b] = [bx + dx / distance * push, by + dy / distance * push]
                moved = True
        for spot in spots.values():
            spot[0] = min(max(spot[0], bounds[0] + PIN / 2), bounds[2] - PIN / 2)
            spot[1] = min(max(spot[1], bounds[1] + PIN / 2), bounds[3] - PIN / 2)
        if not moved:
            break
    return {name: (round(x), round(y)) for name, (x, y) in spots.items()}


def board_of(map_code: str) -> str:
    return next(title for title, prefixes in BOARDS if map_code.startswith(prefixes))


def map_id(title: str) -> str:
    return title.lower().replace(" ", "_")


def build_board(title: str, rooms: dict[str, list[ChestData]]) -> tuple[Image.Image, dict[str, tuple[int, int]]]:
    """Cards of the rooms in columns (each card goes to the shortest column), and the pin spot of every chest."""
    cards = []
    for map_code, chests in sorted(rooms.items(), key=lambda item: (min(d.chapter for d in item[1]), item[0])):
        thumb, corner, scale = thumbnail(map_code)
        cards.append((map_code, chests, (thumb, corner, scale), TITLE_H + thumb.height + 10))
    heights = [GAP] * COLUMNS
    placed = []
    for card in cards:
        column = heights.index(min(heights))
        placed.append((card, GAP + column * (CARD_W + GAP), heights[column]))
        heights[column] += card[3] + GAP
    canvas = Image.new("RGB", (GAP + COLUMNS * (CARD_W + GAP), max(heights)), BACKGROUND)
    draw = ImageDraw.Draw(canvas)
    spots: dict[str, tuple[int, int]] = {}
    for (map_code, chests, (thumb, corner, scale), height), x, y in placed:
        draw.rounded_rectangle((x, y, x + CARD_W, y + height), radius=8, outline=(90, 90, 110), width=2)
        chapter = min(d.chapter for d in chests)
        size = 17
        while size > 11 and draw.textlength(place_of(chests[0]), font=font(size)) > CARD_W - 70:
            size -= 1
        draw.text((x + 10, y + 6 + (17 - size) // 2), place_of(chests[0]), font=font(size), fill=GOLD)
        draw.text((x + CARD_W - 10, y + 7), f"Ch. {chapter}", font=font(14), fill=WHITE, anchor="ra")
        left, top = x + (CARD_W - thumb.width) // 2, y + TITLE_H
        canvas.paste(thumb, (left, top))
        points = {}
        for data in chests:
            px, py = PINS["chests"][str(data.number)][map_code]
            points[data.name] = (left + (px - corner[0]) * scale, top + (py - corner[1]) * scale)
        spots.update(spread(points, (x + 2, top, x + CARD_W - 2, top + thumb.height)))
    return canvas, spots


def story_board() -> Image.Image:
    rows = -(-POST_GAME_CHAPTER // STORY_COLUMNS)
    image = Image.new("RGB", (STORY_COLUMNS * STORY_W, rows * STORY_H), BACKGROUND)
    draw = ImageDraw.Draw(image)
    for chapter in range(1, POST_GAME_CHAPTER + 1):
        x, y = ((chapter - 1) % STORY_COLUMNS) * STORY_W, ((chapter - 1) // STORY_COLUMNS) * STORY_H
        draw.rounded_rectangle((x + 6, y + 6, x + STORY_W - 6, y + STORY_H - 6), radius=10, outline=(200, 160, 60),
                               width=3)
        title = "After the End" if chapter == POST_GAME_CHAPTER else f"Chapter {chapter}"
        draw.text((x + 18, y + 12), title, font=font(22), fill=GOLD)
        draw.text((x + 18, y + 52), "Matches", font=font(15), fill=WHITE)
        draw.text((x + 18, y + 100), "Milestones", font=font(15), fill=WHITE)
        draw.text((x + 18, y + 148), "Friendlies", font=font(15), fill=WHITE)
        if chapter == CHALLENGE_CHAPTER:
            draw.text((x + 18, y + 196), "Challenges", font=font(15), fill=WHITE)
        if chapter == RECRUIT_CHAPTER:
            draw.text((x + 18, y + 244), "Recruits", font=font(15), fill=WHITE)
    # The free twelfth card: the governor's route after the end (shown with the goal inazuma_08).
    x, y = (POST_GAME_CHAPTER % STORY_COLUMNS) * STORY_W, (POST_GAME_CHAPTER // STORY_COLUMNS) * STORY_H
    draw.rounded_rectangle((x + 6, y + 6, x + STORY_W - 6, y + STORY_H - 6), radius=10, outline=(200, 160, 60),
                           width=3)
    draw.text((x + 18, y + 12), "Top Matches", font=font(22), fill=GOLD)
    for row, label in enumerate(("Other way", "A (to goal)", "A (other)", "S (to goal)", "S (other)")):
        draw.text((x + 18, y + 52 + row * 48), label, font=font(15), fill=WHITE)
    return image


def story_spot(chapter: int, row: int, index: int) -> tuple[int, int]:
    x, y = ((chapter - 1) % STORY_COLUMNS) * STORY_W, ((chapter - 1) // STORY_COLUMNS) * STORY_H
    return x + 130 + index * 36, y + 60 + row * 48


def shop_board() -> Image.Image:
    """One line per shop: its goods, cheapest first, from left to right."""
    image = Image.new("RGB", (SHOP_W, len(SHOPS) * SHOP_H), BACKGROUND)
    draw = ImageDraw.Draw(image)
    for row, shop in enumerate(SHOPS):
        y = row * SHOP_H
        draw.rounded_rectangle((6, y + 6, SHOP_W - 6, y + SHOP_H - 6), radius=10, outline=(200, 160, 60), width=3)
        draw.text((18, y + SHOP_H // 2), shop.name, font=font(18), fill=GOLD, anchor="lm")
    return image


def item_icon(colour: tuple[int, int, int], label: str, size: int = 26) -> Image.Image:
    image = Image.new("RGBA", (64, 64), (0, 0, 0, 0))
    draw = ImageDraw.Draw(image)
    draw.rounded_rectangle((3, 3, 61, 61), radius=12, fill=colour, outline=(255, 255, 255), width=3)
    draw.text((32, 33), label, font=font(size), fill=(255, 255, 255), anchor="mm")
    return image


def location(name: str, chapter: int, keys: tuple[str, ...], map_name: str, spot: tuple[int, int],
             option: str | None = None) -> dict:
    """`option`: rule on the code that slot_data sets when the location is in the slot (an optional kind)."""
    rule = ",".join([f"chapter:{chapter}"] + [KEYS[key][0] for key in keys])
    visible = ",".join([f"goalch:{chapter}"] + ([option] if option else []))
    return {"name": name, "access_rules": [rule], "visibility_rules": [visible],
            "sections": [{"name": "Item", "item_count": 1}],
            "map_locations": [{"map": map_name, "x": spot[0], "y": spot[1]}]}


def build() -> None:
    if OUT.exists():
        shutil.rmtree(OUT)
    (OUT / "images/maps").mkdir(parents=True)
    (OUT / "images/items").mkdir(parents=True)
    if not MINIMAPS.is_dir():
        print(f"{MINIMAPS} is missing: the cards get a grey box (run research/scripts/minimap.py render first).")

    rooms_by_board: dict[str, dict[str, list[ChestData]]] = defaultdict(lambda: defaultdict(list))
    for data in CHESTS:
        rooms_by_board[board_of(data.map)][data.map].append(data)
    maps, locations, mapping = [], [], {}
    for title, _ in BOARDS:
        canvas, spots = build_board(title, rooms_by_board[title])
        canvas.save(OUT / f"images/maps/{map_id(title)}.png")
        maps.append({"name": map_id(title), "location_size": PIN, "location_border_thickness": 3,
                     "img": f"images/maps/{map_id(title)}.png"})
        for room in rooms_by_board[title].values():
            for data in room:
                locations.append(location(data.name, data.chapter, data.keys, map_id(title), spots[data.name]))

    story_board().save(OUT / "images/maps/story.png")
    maps.append({"name": "story", "location_size": 28, "location_border_thickness": 3, "img": "images/maps/story.png"})
    story: dict[int, list[list[str]]] = defaultdict(lambda: [[], [], [], [], []])
    for name, (_, step) in sorted(STORY_MATCHES.items(), key=lambda item: item[1][0]):
        story[step.chapter][0].append(name)
    for number, title in STORY_MILESTONES:
        # The end of the game (255) is a location only when the goal comes after it (inazuma_08).
        story[POST_GAME_CHAPTER if number == 255 else MILESTONE_CHAPTERS[number]][1].append(title)
    story[POST_GAME_CHAPTER][0] += list(TOP_MATCHES)
    for name, match in FRIENDLY_MATCHES.items():
        story[match.chapter][2].append(name)
    for name, grade in FRIENDLY_GRADES.items():  # after the wins, on the same row: rank A pins, then rank S pins
        story[grade.chapter][2].append(name)
    story[CHALLENGE_CHAPTER][3] += list(CHALLENGES)
    story[RECRUIT_CHAPTER][4] += list(RECRUITS)
    for name, number in SPECIAL_RECRUITS.items():  # with the milestones: they are on the game's milestones screen
        story[SPECIAL_RECRUIT_CHAPTERS[number]][1].append(name)
    for chapter, rows in story.items():
        for row, names in enumerate(rows):
            for index, name in enumerate(names):
                # A challenge or recruit tier shows when slot_data includes at least that many tiers.
                option = ("topmain" if name in TOP_MATCHES
                          else "special" if name in SPECIAL_RECRUITS
                          else f"grades:{1 if FRIENDLY_GRADES[name].letter == 'A' else 2}" if name in FRIENDLY_GRADES
                          else {2: "friendly", 3: f"challenges:{index + 1}", 4: f"recruits:{index + 1}"}.get(row))
                locations.append(location(name, chapter, (), "story", story_spot(chapter, row, index), option))
    to_goal, other = set(TOP_MATCHES.values()), set(SIDE_TOP_MATCHES.values())
    rows = [(list(SIDE_TOP_MATCHES), "topside")]
    for letter, level in (("A", 1), ("S", 2)):
        for nodes, branch in ((to_goal, "topmain"), (other, "topside")):
            rows.append(([name for name, grade in TOP_GRADES.items() if grade.letter == letter and grade.node in nodes],
                         f"grades:{level},{branch}"))
    for row, (names, option) in enumerate(rows):
        for index, name in enumerate(names):  # the card after the last chapter's: same grid, one cell further
            locations.append(location(name, POST_GAME_CHAPTER, (), "story",
                                      story_spot(POST_GAME_CHAPTER + 1, row, index), option))
    shop_board().save(OUT / "images/maps/shops.png")
    maps.append({"name": "shops", "location_size": 28, "location_border_thickness": 3, "img": "images/maps/shops.png"})
    rows_of_shops = {shop.number: row for row, shop in enumerate(SHOPS)}
    for name, good in SHOP_GOODS.items():  # a good shows when slot_data includes at least its rank + 1 goods
        spot = (250 + good.rank * 38, rows_of_shops[good.shop] * SHOP_H + SHOP_H // 2)
        locations.append(location(name, good.chapter, (), "shops", spot, f"shops:{good.rank + 1}"))
    for entry in locations:
        mapping[LOCATION_NAME_TO_ID[entry["name"]]] = f"@{entry['name']}/Item"
    assert set(mapping) == set(LOCATION_NAME_TO_ID.values()), "every location of the world must be in the pack"
    assert all(entry["map_locations"] for entry in locations), "every location needs a pin"

    for name, (code, colour, label) in KEYS.items():
        item_icon(colour, label).save(OUT / f"images/items/{code}.png")
    item_icon((200, 160, 60), "Ch", 24).save(OUT / "images/items/chapter.png")
    item_icon((70, 150, 110), "+Ch", 22).save(OUT / "images/items/progchapter.png")
    item_icon((90, 90, 100), "Map", 20).save(OUT / "images/items/followmap.png")
    Image.new("RGBA", (8, 8), (0, 0, 0, 0)).save(OUT / "images/items/switch.png")
    # A one-stage progressive item that loops: a left click turns the key on and off (a toggle only turns off with a
    # right click), and the autotracking still sets it with .Active.
    items = [{"name": name, "type": "progressive", "codes": code, "allow_disabled": True, "loop": True,
              "stages": [{"name": name, "codes": code, "img": f"images/items/{code}.png"}]}
             for name, (code, _, _) in KEYS.items()]
    items += [
        {"name": "Story chapter reached", "type": "consumable", "codes": "chapter", "img": "images/items/chapter.png",
         "min_quantity": 1, "max_quantity": POST_GAME_CHAPTER, "initial_quantity": 1},
        {"name": PROGRESSIVE_CHAPTER, "type": "consumable", "codes": "progchapter",
         "img": "images/items/progchapter.png", "max_quantity": items_needed(LAST_LOCKED_CHAPTER),
         "initial_quantity": 0},
        {"name": "Goal chapter", "type": "consumable", "codes": "goalch", "img": "images/items/switch.png",
         "max_quantity": POST_GAME_CHAPTER, "initial_quantity": LAST_CHAPTER},
        {"name": "Friendly matches in the slot", "type": "toggle", "codes": "friendly", "img": "images/items/switch.png"},
        {"name": "Top Matches: Inazuma 08 branch in the slot", "type": "toggle", "codes": "topmain",
         "img": "images/items/switch.png"},
        {"name": "Top Matches: Fallen Zeus branch in the slot", "type": "toggle", "codes": "topside",
         "img": "images/items/switch.png"},
        {"name": "Friendly match ranks in the slot", "type": "consumable", "codes": "grades",
         "img": "images/items/switch.png", "max_quantity": 2, "initial_quantity": 0},
        {"name": "Challenge tiers in the slot", "type": "consumable", "codes": "challenges",
         "img": "images/items/switch.png", "max_quantity": len(CHALLENGES), "initial_quantity": 0},
        {"name": "Special recruits in the slot", "type": "toggle", "codes": "special",
         "img": "images/items/switch.png"},
        {"name": "Recruit tiers in the slot", "type": "consumable", "codes": "recruits",
         "img": "images/items/switch.png", "max_quantity": len(RECRUITS), "initial_quantity": 0},
        {"name": "Goods per shop in the slot", "type": "consumable", "codes": "shops",
         "img": "images/items/switch.png", "max_quantity": max(len(shop.goods) for shop in SHOPS),
         "initial_quantity": 0},
        {"name": "Map (open the tab of the area you are in)", "type": "toggle", "codes": "followmap",
         "img": "images/items/followmap.png", "initial_active_state": True},
    ]

    tabs = [{"title": "Story", "content": {"type": "map", "maps": ["story"]}}]
    tabs += [{"title": title, "content": {"type": "map", "maps": [map_id(title)]}} for title, _ in BOARDS]
    tabs.append({"title": "Shops", "content": {"type": "map", "maps": ["shops"]}})
    grid = [["chapter", "progchapter"] + [code for code, _, _ in KEYS.values()] + ["followmap"]]
    files = {
        "manifest.json": {
            "name": "Inazuma Eleven Archipelago",
            "game_name": "Inazuma Eleven",
            "package_uid": "ap_inazuma_eleven",
            "package_version": VERSION,
            "platform": "nds",
            "author": "Aure33",
            "min_poptracker_version": "0.25.4",
            "variants": {"standard": {"display_name": "Map Tracker", "flags": ["ap"]}},
        },
        "items/items.json": items,
        "maps/maps.json": maps,
        "locations/locations.json": locations,
        "layouts/tracker.json": {
            "tracker_default": {"type": "dock", "content": [
                {"type": "itemgrid", "dock": "top", "item_size": 48, "rows": grid},
                {"type": "tabbed", "tabs": tabs},
            ]},
            "tracker_broadcast": {"type": "itemgrid", "item_size": 48, "rows": grid},
        },
    }
    for path, content in files.items():
        (OUT / path).parent.mkdir(parents=True, exist_ok=True)
        (OUT / path).write_text(json.dumps(content, indent=2) + "\n", encoding="utf-8")

    keys = tracker_keys(0, 0)
    item_lines = [f"    [{ITEM_NAME_TO_ID[name]}] = \"{code}\"," for name, (code, _, _) in KEYS.items()]
    location_lines = [f"    [{ap_id}] = {json.dumps(path, ensure_ascii=False)}," for ap_id, path in sorted(mapping.items())]
    tab_lines = [f"    [\"{prefix}\"] = \"{title}\"," for title, prefixes in BOARDS for prefix in prefixes]
    scripts = {
        "scripts/init.lua": """Tracker:AddItems("items/items.json")
Tracker:AddMaps("maps/maps.json")
Tracker:AddLocations("locations/locations.json")
Tracker:AddLayouts("layouts/tracker.json")
ScriptHost:LoadScript("scripts/autotracking.lua")
""",
        "scripts/mapping.lua": "-- Generated by tools/build_poptracker.py: do not edit by hand.\nITEM_MAPPING = {\n"
                              + "\n".join(item_lines) + "\n}\nLOCATION_MAPPING = {\n" + "\n".join(location_lines)
                              + "\n}\nMAP_TABS = {\n" + "\n".join(tab_lines) + "\n}\n"
                              + f"CHAPTER_ITEM_ID = {PROGRESSIVE_CHAPTER_ID}\n"
                              + f"MAP_KEY_PREFIX = \"{keys['map'][:-len('0_0')]}\"\n"
                              + f"CHAPTER_KEY_PREFIX = \"{keys['chapter'][:-len('0_0')]}\"\n",
        "scripts/autotracking.lua": """ScriptHost:LoadScript("scripts/mapping.lua")

local map_key = nil
local chapter_key = nil

local function set_count(code, count)
    local item = Tracker:FindObjectForCode(code)
    if item then item.AcquiredCount = count end
end

function onClear(slot_data)
    for _, code in pairs(ITEM_MAPPING) do
        local item = Tracker:FindObjectForCode(code)
        if item then item.Active = false end
    end
    for _, path in pairs(LOCATION_MAPPING) do
        local section = Tracker:FindObjectForCode(path)
        if section then section.AvailableChestCount = section.ChestCount end
    end
    if slot_data["goal_chapter"] ~= nil then set_count("goalch", slot_data["goal_chapter"]) end
    local friendly = Tracker:FindObjectForCode("friendly")
    if friendly then friendly.Active = slot_data["friendly_matches"] == 1 end
    -- The governor's route: each branch is in the slot when it leads to the goal, or with friendly matches.
    local goal_nodes = {}
    for _, node in pairs(slot_data["goal_top_matches"] or {}) do goal_nodes[node] = true end
    local main = Tracker:FindObjectForCode("topmain")
    if main then main.Active = slot_data["friendly_matches"] == 1 or goal_nodes[9] == true end
    local side = Tracker:FindObjectForCode("topside")
    if side then side.Active = slot_data["friendly_matches"] == 1 or goal_nodes[19] == true end
    set_count("grades", slot_data["friendly_match_grades"] or 0)
    set_count("challenges", slot_data["challenge_wins"] or 0)
    set_count("recruits", slot_data["recruits"] or 0)
    set_count("shops", slot_data["shop_checks"] or 0)
    local special = Tracker:FindObjectForCode("special")
    if special then special.Active = slot_data["special_recruits"] == 1 end
    set_count("chapter", 1)
    set_count("progchapter", 0)
    -- Current map and chapter, stored by the client.
    local suffix = Archipelago.TeamNumber .. "_" .. Archipelago.PlayerNumber
    map_key = MAP_KEY_PREFIX .. suffix
    chapter_key = CHAPTER_KEY_PREFIX .. suffix
    Archipelago:SetNotify({map_key, chapter_key})
    Archipelago:Get({map_key, chapter_key})
end

function onStorage(key, value)
    if key == chapter_key and type(value) == "number" then
        set_count("chapter", value)
    elseif key == map_key and type(value) == "string" then
        local follow = Tracker:FindObjectForCode("followmap")
        if follow and not follow.Active then return end
        local tab = MAP_TABS[string.sub(value, 1, 5)] or MAP_TABS[string.sub(value, 1, 4)]
        if tab then Tracker:UiHint("ActivateTab", tab) end
    end
end

function onItem(index, item_id, item_name, player_number)
    if item_id == CHAPTER_ITEM_ID then
        local chapters = Tracker:FindObjectForCode("progchapter")
        if chapters then chapters.AcquiredCount = chapters.AcquiredCount + 1 end
        return
    end
    local code = ITEM_MAPPING[item_id]
    if not code then return end
    local item = Tracker:FindObjectForCode(code)
    if item then item.Active = true end
end

function onLocation(location_id, location_name)
    local path = LOCATION_MAPPING[location_id]
    if not path then return end
    local section = Tracker:FindObjectForCode(path)
    if section then section.AvailableChestCount = section.AvailableChestCount - 1 end
end

Archipelago:AddClearHandler("clear handler", onClear)
Archipelago:AddItemHandler("item handler", onItem)
Archipelago:AddLocationHandler("location handler", onLocation)
Archipelago:AddSetReplyHandler("storage handler", function(key, value, old_value) onStorage(key, value) end)
Archipelago:AddRetrievedHandler("storage retrieved handler", onStorage)
""",
    }
    (OUT / "scripts").mkdir()
    for path, content in scripts.items():
        (OUT / path).write_text(content, encoding="utf-8")

    archive = shutil.make_archive(str(OUT), "zip", OUT)
    print(f"Pack: {OUT} ({len(maps)} maps, {len(mapping)} locations); archive: {archive}")


if __name__ == "__main__":
    missing = sorted({info["minimap"] for info in PINS["maps"].values()
                      if not (MINIMAPS / f"{info['minimap']}.png").exists()})
    if "--require-minimaps" in sys.argv[1:] and missing:
        sys.exit(f"Minimaps missing in {MINIMAPS}: {', '.join(missing)}")
    build()
    if "--deploy" in sys.argv[1:]:
        target = Path(sys.argv[sys.argv.index("--deploy") + 1]) / "inazuma_eleven"
        if target.exists():
            shutil.rmtree(target)
        shutil.copytree(OUT, target)
        print(f"Copied to: {target}")
