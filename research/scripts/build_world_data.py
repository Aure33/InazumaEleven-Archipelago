"""Écrit worlds/inazuma_eleven/location_data.py (données du world) à partir des deux ROM de Claude.

    research/.venv/bin/python research/scripts/build_world_data.py

Coffres (n°, carte, contenu), noms anglais officiels des objets et des étapes (ROM `YEEP`), clés exigées par les
portes sur le chemin de chaque coffre. Le chapitre d'un coffre est le plus tardif de deux : celui où sa zone s'ouvre
(scènes « … a été ajouté(e) à la carte ») ou, pour les lieux que l'histoire seule fait visiter, le chapitre de cette
visite (`STORY_AREAS`, vu en jeu pendant l'issue #9) ; et celui à partir duquel le coffre est là (boîte du script de
carte, C65). Les noms de lieux sont des traductions de Claude (pas officiels :
les noms affichés en jeu sont des images).
"""
from __future__ import annotations

import hashlib
import struct
from collections import deque
from pathlib import Path

import ndspy.rom
from extract_rom_data import (
    EXPECTED_SHA1,
    EXPECTED_SHA1_EN,
    EXPECTED_SHA1_ES,
    FILES,
    MAP_SCRIPTS,
    _all_names,
    assign_areas,
    map_exits,
    read_area_unlocks,
    read_chest_chapters,
    read_chest_positions,
    read_items,
    read_map_chests,
    read_map_names,
    read_milestones,
    read_pack,
    read_place_names,
    read_script_chapters,
    read_treasure,
)
from paths import ROM_EN, ROM_ES, ROM_FR
from rom_text import cstring
from ssd import parse, records

REPO = Path(__file__).resolve().parents[2]
OUT = REPO / "worlds" / "inazuma_eleven" / "location_data.py"
START_MAP = "mr01i11"  # local du club : la partie commence là (état n00)
POST_GAME_CHAPTER = 11
"""Un coffre n'est là qu'à partir du chapitre écrit dans sa boîte (C65). Les 5 coffres du « chapitre 11 » sont là
après la fin (vus en jeu, C68) : chapitre 11 = « After the End » du world (options.POST_GAME_CHAPTER)."""

# Zones de la carte générale (gmapbase.dat, FR) → nom anglais officiel (même fichier de la ROM YEEP, même ordre).
# Lieux que seule l'histoire fait visiter : (zone anglaise, chapitre de la visite, peut-on y revenir ?).
STORY_AREAS = {
    "mr03": ("Royal Academy", 6, False),  # ch. 6, match contre la Royal Academy (ch06_10)
    "mr04": ("Zeus Stadium", 10, False),  # ch. 10, finale (ch10_06)
    "mr06": ("Wild Jr High", 3, False),  # ch. 3, match contre Wild (ch03_10)
    "mr05d": ("Flash Training Centre", 4, True),  # ch. 4, centre Inabikari (ch04_05) ; hypothèse : il reste ouvert
}
# Cartes de Raimon ouvertes plus tard que le collège (vu en jeu, issue #9).
MAP_CHAPTERS = {
    "mr01b07": 3, "mr01i27": 3, "mr01i29": 3, "mr01i28": 3,  # hôpital : Julia, ch. 3
    # Explorateur (crawl.py, C47) : fermées au ch. 1 (« Les autres clubs sont en plein entraînement »), ouvertes au ch. 3.
    "mr01i20": 3, "mr01i21": 3, "mr01i22": 3, "mr01i23": 3, "mr01i24": 3,
    # mr01i09 : refusée au ch. 1, ouverte au ch. 9 (pas essayé entre les deux) ; mr01i10, à côté, jamais atteinte.
    "mr01i09": 9, "mr01i10": 9,
    # Galerie marchande : entrée gardée par des passants au ch. 5 et au début du ch. 6 (StoryFlag 5010 à 6025), ouverte
    # à 6120 (« Aller au restaurant des arcades ! ») ; les pièces qu'on n'atteint que par elle suivent (C66, issue #90).
    "mr02b09": 6, "mr02b10": 6, "mr02i05": 6, "mr02i06": 6, "mr02i07": 6, "mr02i10": 6,
    # Confiserie : la pièce est ouverte plus tôt, mais la marchande n'y est qu'à partir du ch. 4 (C80).
    "mr01i18": 4,
}

# Deux pièces ont le même nom officiel (« Gym ») : l'extérieur prend le nom de sa zone dans le réseau des
# connaissances, « Raimon Gym Area » (même table de l'ARM9, entrée 83), sans « Raimon ».
SAME_NAME_PLACES = {"mr01b06": "Gym Area"}
# Sortes d'objets du world (catégorie = octet 33 d'une fiche d'item.dat, research/rom_names.md).
# Points (catégorie 0) : un coffre en donne un montant ; l'objet du world porte le montant (« 900 Motivation Points »).
POINTS = {513: "Motivation Points", 512: "Friendship Points"}  # 0x020CB100 / 0x020CB104 (research/decisions.md, C44)
KINDS = {0x00: "points", 0x01: "heal", 0x02: "heal", 0x03: "heal", 0x0B: "document", 0x0C: "key", 0x0E: "formation",
         0x0F: "manual", 0x11: "formation", 0x15: "kit", 0x16: "boots", 0x17: "gloves", 0x18: "bracelet",
         0x19: "pendant"}


# Boutiques (C80) : n° de shop.dat -> (carte de la pièce, nom anglais). Le n° est celui de l'instruction 0x4089 du
# script du vendeur ; « Au manuscrit » (14), ouvert par un script général, est laissé de côté.
SHOP_ROOMS = {1: ("mr01i01", "School Shop"), 2: ("mr02i02", "Sports Shop"), 3: ("mr02i07", "Big Sports Shop"),
              5: ("mr02i01", "Shopping Area Store"), 8: ("mr01i18", "Sweet Shop"), 11: ("mr02i13", "Station Store")}
SHOP_SIZE = 64  # 32 n° d'objet (u16), 0 = fin
ITEM_RECORD = 48  # item.dat : nom sur 32 octets, prix (u16) à l'octet 36
SHOP_GOODS = 8  # articles retenus par boutique, les moins chers d'abord (la plus petite liste en a 8)
SHOP_UNLOCK = 41  # item.dat : 0 = en vente dès le départ, sinon l'article arrive plus tard (collège seulement, C80)


def shop_goods(rom: ndspy.rom.NintendoDSRom, rom_en: ndspy.rom.NintendoDSRom, rom_es: ndspy.rom.NintendoDSRom,
               shop: int) -> list[tuple]:
    """(n° d'objet, prix, nom FR en octets du jeu, nom EN, nom ES) des articles les moins chers d'une boutique."""
    ids = struct.unpack_from("<32H", rom.getFileByName("data_iz/logic/fr/shop.dat"), shop * SHOP_SIZE)
    fr, en, es = (r.getFileByName(f"data_iz/logic/{lang}/item.dat")
                  for r, lang in ((rom, "fr"), (rom_en, "en"), (rom_es, "sp")))
    assert rom_es.getFileByName("data_iz/logic/sp/shop.dat") == rom.getFileByName("data_iz/logic/fr/shop.dat")

    def name(data: bytes, item: int) -> bytes:
        return bytes(data[item * ITEM_RECORD:item * ITEM_RECORD + 32]).split(b"\0", 1)[0]

    goods = [(item, struct.unpack_from("<H", fr, item * ITEM_RECORD + 36)[0], name(fr, item), name(en, item), name(es, item))
             for item in ids if item and not fr[item * ITEM_RECORD + SHOP_UNLOCK]]
    return sorted(goods, key=lambda good: good[1])[:SHOP_GOODS]


def sha1_of(path: Path) -> str:
    return hashlib.sha1(path.read_bytes()).hexdigest()


def keys_by_map(exits: dict[str, dict[str, int]]) -> dict[str, frozenset[int]]:
    """Clés à avoir pour atteindre chaque carte depuis le local du club (le moins de clés possible)."""
    best: dict[str, frozenset[int]] = {START_MAP: frozenset()}
    queue = deque([START_MAP])
    while queue:
        current = queue.popleft()
        for target, key in exits.get(current, {}).items():
            need = best[current] | ({key} if key else set())
            if target not in best or len(need) < len(best[target]):
                best[target] = frozenset(need)
                queue.append(target)
    return best


def build() -> str:
    for path, expected in ((ROM_FR, EXPECTED_SHA1), (ROM_EN, EXPECTED_SHA1_EN), (ROM_ES, EXPECTED_SHA1_ES)):
        if sha1_of(path) != expected:
            raise SystemExit(f"ROM inattendue : {path}")
    rom = ndspy.rom.NintendoDSRom(ROM_FR.read_bytes())
    en = ndspy.rom.NintendoDSRom(ROM_EN.read_bytes())
    es = ndspy.rom.NintendoDSRom(ROM_ES.read_bytes())

    def get(key: str) -> bytes:
        return rom.getFileByName(FILES[key])

    def get_en(key: str) -> bytes:
        return en.getFileByName(FILES[key].replace("/fr/", "/en/"))

    items = read_items(get("item"))
    items_en = {i: item.name for i, item in read_items(get_en("item")).items()}
    chests = read_treasure(get("treasure"))
    chest_maps = read_map_chests(rom)
    appears = read_chest_chapters(rom)
    positions = read_chest_positions(rom)
    exits: dict[str, dict[str, int]] = {}
    for path in _all_names(rom):
        match = MAP_SCRIPTS.fullmatch(path)
        if match and match.group(2) == "mbld":
            data = rom.getFileByName(path)
            code, end = parse(data)
            exits[match.group(1)] = map_exits(code, records(data, end), match.group(1))
    areas = assign_areas(exits, read_map_names(get("mapinfo")))
    chapters = read_script_chapters(get("script_list"))
    unlocks = read_area_unlocks(read_pack(get("evet_pkh"), get("evet_pkb")), chapters)
    unlocks.setdefault("Raimon", (1, 0))
    world_map = [cstring(get("world_map"), k * 32, 32) for k in range(1, 8)]
    world_map_en = [cstring(get_en("world_map"), k * 32, 32) for k in range(1, 8)]
    area_en = dict(zip(world_map, world_map_en))
    keys = keys_by_map(exits)
    places = read_place_names(en, b"Front Gate") | SAME_NAME_PLACES  # noms officiels anglais (C54)

    def place(map_code: str) -> tuple[str, str, int, bool]:
        """(zone anglaise, lieu anglais, chapitre, peut-on y revenir) d'une carte."""
        for prefix, (area, chapter, revisit) in STORY_AREAS.items():
            if map_code.startswith(prefix):
                return area, places.get(map_code, f"{area} {map_code}"), chapter, revisit
        area_fr = areas.get(map_code, "?").split(" (")[0]
        area = area_en.get(area_fr, area_fr)
        chapter = max(unlocks.get(area_fr, (1, 0))[0] or 1, MAP_CHAPTERS.get(map_code, 1))
        return area, places.get(map_code, f"{area} {map_code}"), chapter, True

    used_names: set[str] = set()
    item_names: dict[int, str] = {}
    for number in sorted(items):
        name = items_en.get(number, "").strip()
        if not name or items[number].category not in KINDS or number in POINTS or not name.isascii():
            continue  # points (à part) et cases réservées (« システム予約 »)
        if name in used_names:  # deux objets du même nom : le n° les sépare
            name = f"{name} #{number}"
        used_names.add(name)
        item_names[number] = name

    chest_lines = []
    location_names: set[str] = set()
    points: dict[str, tuple[str, int]] = {}
    for number, content in sorted(chests.items()):
        maps = sorted(chest_maps.get(number, []))
        # Un coffre placé sur plusieurs cartes (porte principale de jour / de soir) : la première carte ouverte.
        map_code = min(maps, key=lambda m: (place(m)[2], m))
        area, label, chapter, revisit = place(map_code)
        chapter = max(chapter, appears[number])
        need = sorted(keys.get(map_code, frozenset()))
        for item, quantity in content:
            if item in POINTS:
                item_name, quantity_text = f"{quantity} {POINTS[item]}", ""
                points[item_name] = (POINTS[item], quantity)
            else:
                item_name, quantity_text = item_names[item], f" x{quantity}" if quantity > 1 else ""
            name = f"{label} - {item_name}{quantity_text}"
            if name in location_names:
                name = f"{name} ({number})"
            location_names.add(name)
            chest_lines.append(
                f"    ChestData({name!r}, {number}, {map_code!r}, {area!r}, {chapter}, {revisit}, "
                f"{item_name!r}, {quantity}, {tuple(item_names[k] for k in need)!r}),")

    shop_lines = []
    for shop, (map_code, title) in SHOP_ROOMS.items():
        shop_lines.append(f"    ShopData({shop}, {map_code!r}, {title!r}, {place(map_code)[2]}, (")
        shop_lines += [f"        {good!r}," for good in shop_goods(rom, en, es, shop)]
        shop_lines.append("    )),")

    titles_en = {number: title for _, number, title in read_milestones(get_en("milestones"))[0]}
    titles = read_milestones(get("milestones"))[0]
    story = [(number, titles_en[number]) for kind, number, _ in titles if kind == 2]
    recruits = [(number, titles_en[number]) for kind, number, _ in titles if kind == 0]

    item_lines = [f"    {name!r}: ({number}, {KINDS[items[number].category]!r})," for number, name in item_names.items()]
    lines = [
        '"""Game data of the world, generated by research/scripts/build_world_data.py from the ROM: do not edit by hand.',
        "",
        "Item, milestone and place names are the official English names of the EU ROM (YEEP); place names are the ones",
        "shown above the minimap (research/decisions.md, C54).",
        '"""',
        "from typing import NamedTuple",
        "",
        "",
        "class ChestData(NamedTuple):",
        "    name: str",
        "    number: int",
        '    """Chest number: its bit in the opened-chest table (research/ram_map.md, Coffres)."""',
        "    map: str",
        "    area: str",
        "    chapter: int",
        '    """Story chapter from which the chest can be reached: its room is open and the chest is there (each chest',
        '    appears from a chapter written in the map script, research/decisions.md C65)."""',
        "    revisit: bool",
        '    """False for places only the story visits (one chance): they never hold progression items."""',
        "    item: str",
        '    """Original contents, put in the item pool."""',
        "    quantity: int",
        "    keys: tuple[str, ...]",
        '    """Key items checked by the locked doors on the way (research/decisions.md, C27)."""',
        "",
        "",
        "class ShopData(NamedTuple):",
        "    number: int",
        '    """Number of the shop in shop.dat."""',
        "    map: str",
        "    name: str",
        "    chapter: int",
        '    """Story chapter from which its room is open."""',
        "    goods: tuple[tuple[int, int, bytes, bytes, bytes], ...]",
        '    """(item number, price, French, English and Spanish name) of its cheapest goods, names as the game stores them."""',
        "",
        "",
        "ITEMS: dict[str, tuple[int, str]] = {",
        '    # name: (item number, which is also its slot in the inventory, kind)',
        *item_lines,
        "}",
        "",
        "POINTS: dict[str, tuple[str, int]] = {",
        '    # name: (Motivation Points or Friendship Points, amount added)',
        *[f"    {name!r}: {value!r}," for name, value in sorted(points.items(), key=lambda kv: (kv[1][0], kv[1][1]))],
        "}",
        "",
        "CHESTS: tuple[ChestData, ...] = (",
        *chest_lines,
        ")",
        "",
        "CHEST_POSITIONS: dict[int, dict[str, tuple[int, int]]] = {",
        "    # chest number: {map: (x, z)}, same frame as the player's position (research/decisions.md, C30, C65)",
        *[f"    {number}: {dict(sorted(positions[number].items()))!r},"
          for number in sorted(chests) if number in positions],
        "}",
        "",
        "SHOPS: tuple[ShopData, ...] = (",
        *shop_lines,
        ")",
        "",
        "STORY_MILESTONES: tuple[tuple[int, str], ...] = (",
        '    # (number, title): done when the milestone counter is >= number (research/decisions.md, C43)',
        *[f"    ({number}, {title!r})," for number, title in sorted(story)],
        ")",
        "",
        "RECRUIT_MILESTONES: tuple[tuple[int, str], ...] = (",
        '    # (number, title): number - 67 = player record, also the bit in the roster table (C43)',
        *[f"    ({number}, {title!r})," for number, title in recruits],
        ")",
        "",
    ]
    return "\n".join(lines)


def main() -> None:
    OUT.parent.mkdir(parents=True, exist_ok=True)
    OUT.write_text(build(), encoding="utf-8")
    print(f"écrit {OUT.relative_to(REPO)}")


if __name__ == "__main__":
    main()
