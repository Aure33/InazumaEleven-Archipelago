"""Lit dans la ROM les données utiles au world et écrit leurs noms dans research/rom_names.md.

    research/.venv/bin/python research/scripts/extract_rom_data.py [ROM] [--out FICHIER] [--extract-dir DOSSIER]

Seuls les noms vont dans rom_names.md (versionné). Les tables brutes lues sont recopiées dans --extract-dir
(par défaut research/extracted/, ignoré par Git) pour les recherches suivantes.
Formats : voir research/rom_names.md, section « Formats ».
"""
from __future__ import annotations

import argparse
import hashlib
import itertools
import re
import struct
from collections.abc import Iterator
from dataclasses import dataclass
from pathlib import Path

import ndspy.fnt
import ndspy.rom
from paths import ROM_EN, ROM_FR
from rom_text import ACCENTS, SEEN_ACCENTS, cstring, decode
from ssd import Instruction, parse, read_pack, records

REPO = Path(__file__).resolve().parents[2]
DEFAULT_ROM = ROM_FR
EXPECTED_SHA1 = "7fd6dfbd3821b17e0f8dbbf0bcea151c659d2b52"  # FR YEEF rév. 0
# Version anglaise européenne : source des noms anglais officiels (mêmes tables, dossiers de langue « en »).
DEFAULT_ROM_EN = ROM_EN
EXPECTED_SHA1_EN = "d55169c0b93d26b4037379d3b81a61b5404945e5"  # EN YEEP rév. 0
EXPECTED_SHA1_ES = "1977bf71a45a9ab654427f359eb7fbaa62d97ebe"  # ES YEES rév. 0

FILES = {
    "item": "data_iz/logic/fr/item.dat",
    "treasure": "data_iz/script/treasurebox.dat",
    "games": "data_iz/logic/fr/games.dat",
    "team_pkh": "data_iz/logic/fr/team.pkh",
    "team_pkb": "data_iz/logic/fr/team.pkb",
    "milestones": "data_iz/logic/fr/JinmyakuData.dat",
    "units": "data_iz/logic/fr/unitbase.dat",
    "scriptinfo": "data_iz/SCRIPTINFO.TXT",
    "mapinfo": "data_iz/SCRIPTINFOMAP.TXT",
    "eve_pkh": "data_iz/script/eve.pkh",
    "eve_pkb": "data_iz/script/eve.pkb",
    "sortlist": "data_iz/logic/fr/itemsortlist.dat",
    "script_list": "data_iz/DEBUG_SCRIPT_LIST.txt",
    "evet_pkh": "data_iz/script/fr/evet.pkh",
    "evet_pkb": "data_iz/script/fr/evet.pkb",
    "world_map": "data_iz/logic/fr/gmapbase.dat",
    "command": "data_iz/logic/fr/command.dat",
    "command_str": "data_iz/logic/fr/command.STR",
}
COMMAND_SIZE = 28  # fiche de command.dat ; u16 n° 10 = case du nom, u16 n° 11 = case de la description
COMMAND_TEXT_SLOT = 32  # command.STR : cases de 32 octets (une description peut en occuper plusieurs)
MAP_SCRIPTS = re.compile(r"data_iz/script/fr/(mr\w{5})\.(mbld|mdjd)")
MAP_SCRIPTS_ANY = re.compile(r"data_iz/script/(fr|en)/mr\w{5}\.mbld")

# Commandes de script qui touchent l'inventaire, trouvées dans le code (aiguillage des opcodes 0x40xx de l'overlay 15
# à 0x0214AE78 : cas = opcode − 0x4001). Voir research/decisions.md (C9–C11).
OP_GIVE = (0x404B, 0x404C)  # ajoute (objet, quantité = 1) : fonction ARM9 0x020765D4
OP_CHECK = 0x409D  # compte un objet (sac + équipement) : 0x020766E8
OP_REMOVE = 0x40A5  # retire (objet, quantité) : 0x02076BA0
OP_DOOR = 0x4021  # objet de carte ; avec 23 arguments, le dernier = clé exigée (porte fermée à clé)
OP_FUNCTION = 0x3001  # déclaration : args[1] = n° de fonction 0x20xx, args[2:] = variables des paramètres
DEBUG_SCRIPTS = {90000000, 90000005, 90000006, 90000007, 99993333}  # EVENTINFO.TXT : débogage, tests
KEY_CATEGORIES = (0x0B, 0x0C)
OP_EXIT = 0x4027  # sortie de carte (destination = texte de l'instruction) ; 0x4021 = porte (avec ou sans clé)

# Zone de la carte générale (noms officiels de logic/fr/gmapbase.dat) d'après le nom japonais de développement.
AREA_KEYWORDS = {
    "鉄塔": "Tour", "河川敷": "Rivière", "住宅街": "Quartier résidentiel", "円堂家": "Quartier résidentiel",
    "駅前": "Gare", "商店街": "Commerces", "メイド喫茶": "Commerces", "帝国学園": "Royal Academy",
}
AREA_PREFIXES = {"mr01": "Raimon", "mr05d": "Centre Inabikari ? (hypothèse)"}
# Texte « … a été ajouté(e) à la carte » (scènes d'histoire) → zone.
UNLOCK_KEYWORDS = {"tour": "Tour", "rivière": "Rivière", "gare": "Gare", "rue commerçante": "Commerces",
                   "quartier résidentiel": "Quartier résidentiel"}

# Lieu en français : traduction (par Claude) du nom japonais de développement, ou déduction (porte à clé) quand
# la carte n'a pas de nom. Ce ne sont PAS des noms officiels.
MAP_LABELS = {
    "mr01b07": "hôpital d'Inazuma (dehors)", "mr01i27": "hôpital, 3e étage, chambre de Julia",
    "mr01i29": "hôpital, hall du rez-de-chaussée", "mr02b02": "tour", "mr02b03": "berge, côté pont du train",
    "mr02b04": "berge, côté sculpture Inazuma", "mr02b05": "quartier résidentiel", "mr02b07": "devant la gare",
    "mr02b08": "rue commerçante", "mr02b09": "rue commerçante, galerie couverte",
    "mr02b10": "rue commerçante, devant l'entrepôt", "mr02b11": "rue commerçante, devant le cabaret",
    "mr02b12": "rue commerçante, devant le terrain", "mr02b13": "haut de la tour", "mr02b91": "tour (soir)",
    "mr02b92": "haut de la tour (soir)", "mr02i01": "supérette", "mr02i02": "petit magasin de sport",
    "mr02i03": "pharmacie", "mr02i04": "magasin de maquettes", "mr02i05": "restaurant de nouilles",
    "mr02i06": "magasin de jeux vidéo", "mr02i07": "grand magasin de sport", "mr02i08": "café",
    "mr02i09": "salle informatique du café", "mr02i10": "entrepôt (dedans)", "mr02i11": "cabane de la tour (dedans)",
    "mr02i12": "maison de Mark, salon", "mr02i13": "supérette de la gare", "mr02i14": "pharmacie de la gare",
    "mr03b01": "Royal Academy, devant l'entrée", "mr03i01": "Royal Academy, couloir",
    "mr01i12": "club de base-ball (déduit de la porte)", "mr01i13": "club de tennis (déduit de la porte)",
    "mr01i14": "club d'athlétisme (déduit de la porte)", "mr01i15": "club de cyclisme (déduit de la porte)",
    "mr01i19": "gymnase (déduit de la porte)", "mr01i20": "dojo (déduit de la porte)",
    "mr01i25": "club de natation (déduit de la porte)", "mr01i30": "remise du gymnase (déduit de la porte)",
}
MAP_OBJECTS = re.compile(r"data_iz/script/(mr\w{5})obj\.dat")

# Catégorie = octet 33 d'une fiche d'objet. Libellés déduits des noms (hypothèses, sauf indication).
ITEM_CATEGORIES = {
    0x00: "points (512 友情ポイント « points d'amitié », 513 熱血ポイント : monnaie ?)",
    0x01: "soin (boisson)",
    0x02: "soin (nourriture)",
    0x03: "soin (nourriture, gros)",
    0x0B: "document",
    0x0C: "objet clé",
    0x0E: "formation",
    0x0F: "manuel de technique",
    0x11: "formation (0x11, autre type)",
    0x15: "maillot",
    0x16: "crampons",
    0x17: "gants",
    0x18: "bracelet",
    0x19: "pendentif",
}

# Groupes de matchs (numéro de fiche de games.dat), d'après les équipes adverses ; à vérifier en jeu.
MATCH_GROUPS = [
    (1, 14, "histoire"),
    (15, 19, "? (variantes de matchs d'histoire)"),
    (20, 33, "mini-match scénarisé"),
    (34, 53, "revanche (après-jeu)"),
    (54, 71, "équipe spéciale (après-jeu)"),
]

ITEM_SIZE = 48
UNIT_SIZE = 0x60
TEAM_SIZE = 320
TREASURE_HEADER = 16
TREASURE_SIZE = 16
MAP_OBJECT_HEADER = 16
MAP_OBJECT_SIZE = 56
MAP_OBJECT_CHEST = 3  # octet 1 d'une fiche d'objet de carte ; le n° de coffre est le u32 à +0x28
# Recrutements de JinmyakuData.dat : numéro − 67 = fiche du joueur dans unitbase.dat (vrai pour les 7 recrues).
RECRUIT_TO_UNIT = 67


@dataclass
class Item:
    id: int
    category: int
    name: str
    technique: int = 0  # manuel de technique : n° de la technique apprise (u16 à l'octet 34)


def read_items(data: bytes) -> dict[int, Item]:
    items: dict[int, Item] = {}
    for i in range(1, len(data) // ITEM_SIZE):
        base = i * ITEM_SIZE
        name = cstring(data, base, 32)
        if name:
            category = data[base + 33]
            technique = struct.unpack_from("<H", data, base + 34)[0] if category == 0x0F else 0
            items[i] = Item(i, category, name, technique)
    return items


def read_treasure(data: bytes) -> dict[int, list[tuple[int, int]]]:
    """N° de coffre → [(objet, quantité)…] des coffres qui contiennent quelque chose.

    Le coffre n° n lit la case n − 1 (code ARM9 à 0x02053B28) ; une case = 4 paires u16 objet, u16 quantité.
    Le coffre n° 0 prend son contenu ailleurs (même fonction).
    """
    count = struct.unpack_from("<I", data, 0)[0]
    chests = {}
    for i in range(count):
        words = struct.unpack_from("<8H", data, TREASURE_HEADER + i * TREASURE_SIZE)
        content = [(words[k], words[k + 1]) for k in range(0, 8, 2) if words[k]]
        if content:
            chests[i + 1] = content
    return chests


PLACE_NAME_COUNT = 73
"""Noms de pièces affichés en haut de la mini-carte (C54) : 73 pointeurs consécutifs dans l'ARM9, à partir de celui du
nom de la porte principale."""
LABELLED_MAP = re.compile(r"mr0[1-4][bi](0\d|[1-4]\d)|mr06b01")
"""Cartes qui ont un nom, dans l'ordre trié des codes : pas les variantes (b51, b91, i99…), ni le terrain de la Royal
Academy (mr03i02, compté à part ci-dessous), ni les salles du centre d'entraînement (mr05)."""
UNLABELLED_MAPS = {"mr03i02"}
MAP_VARIANTS = {"mr01b51": "mr01b01", "mr01b52": "mr01b01", "mr02b91": "mr02b02", "mr02b92": "mr02b13"}
"""Variantes d'une carte (porte principale, tour : autre moment de la journée) : même nom que la carte de base."""


def read_place_names(rom: ndspy.rom.NintendoDSRom, known: bytes, index: int = 0) -> dict[str, str]:
    """Code de carte → nom de la pièce, tiré de la table de l'ARM9 (C54). `known` = le nom n° `index` de la table dans
    cette version (b"Front Gate", 0 en anglais ; b"Foyer sportif", 3 en français) : il sert à trouver la table."""
    arm9 = rom.loadArm9()
    code, base = bytes(arm9.save(compress=False)), arm9.ramAddress
    text = code.find(known + b"\0")
    pointer = struct.pack("<I", base + text)
    table = next(o for o in range(0, len(code) - 3, 4) if code[o:o + 4] == pointer) - 4 * index
    names = []
    for k in range(PLACE_NAME_COUNT):
        address = struct.unpack_from("<I", code, table + 4 * k)[0] - base
        names.append(decode(code[address:address + 64]))
    maps = sorted({path.split("/")[-1][:7] for path in _all_names(rom) if MAP_SCRIPTS_ANY.fullmatch(path)})
    labelled = [m for m in maps if LABELLED_MAP.fullmatch(m) and m not in UNLABELLED_MAPS]
    if len(labelled) != PLACE_NAME_COUNT:
        raise ValueError(f"{len(labelled)} cartes à nommer pour {PLACE_NAME_COUNT} noms")
    found = dict(zip(labelled, names))
    return found | {variant: found[base_map] for variant, base_map in MAP_VARIANTS.items()}


def read_map_chests(rom: ndspy.rom.NintendoDSRom) -> dict[int, list[str]]:
    """N° de coffre → cartes qui le placent (fichiers script/mrXXyYYobj.dat, fiches de type 3)."""
    chests: dict[int, list[str]] = {}
    for path in sorted(_all_names(rom)):
        match = MAP_OBJECTS.fullmatch(path)
        if not match:
            continue
        data = rom.getFileByName(path)
        count = struct.unpack_from("<I", data, 0)[0]
        for k in range(count):
            base = MAP_OBJECT_HEADER + k * MAP_OBJECT_SIZE
            if data[base + 1] == MAP_OBJECT_CHEST:
                number = struct.unpack_from("<I", data, base + 0x28)[0]
                chests.setdefault(number, []).append(match.group(1))
    return chests


CHEST_BOX = 4
"""1er paramètre du 0x4021 qui suit la boîte (0x4020) d'un coffre : (4, n° dans la carte, 0, chapitre)."""


def chest_boxes(rom: ndspy.rom.NintendoDSRom) -> Iterator[tuple[int, str, Instruction, Instruction]]:
    """(n° de coffre, carte, boîte 0x4020 (7, x, y, z, …), 0x4021 (4, n° dans la carte, 0, chapitre)) de chaque coffre
    posé dans un script de carte (C65). Le n° dans la carte (octet 0 de la fiche de type 3 de mrXXyYYobj.dat) relie la
    fiche à la boîte."""
    names = set(_all_names(rom))
    for path in sorted(names):
        match = MAP_OBJECTS.fullmatch(path)
        if not match:
            continue
        data = rom.getFileByName(path)
        in_map = {}
        for k in range(struct.unpack_from("<I", data, 0)[0]):
            base = MAP_OBJECT_HEADER + k * MAP_OBJECT_SIZE
            if data[base + 1] == MAP_OBJECT_CHEST:
                in_map[data[base]] = struct.unpack_from("<I", data, base + 0x28)[0]
        script = f"data_iz/script/fr/{match.group(1)}.mbld"
        if not in_map or script not in names:
            continue
        code, _ = parse(rom.getFileByName(script))
        for box, ins in itertools.pairwise(code):
            if box.opcode == 0x4020 and ins.opcode == 0x4021 and ins.args and ins.args[0] == CHEST_BOX:
                number = in_map.get(ins.args[1])
                if number is not None:
                    yield number, match.group(1), box, ins


def read_chest_chapters(rom: ndspy.rom.NintendoDSRom) -> dict[int, int]:
    """N° de coffre → chapitre à partir duquel il est là (issue #87, research/decisions.md C65). Un coffre placé sur
    plusieurs cartes a partout le même chapitre ; sinon on garde le plus petit."""
    chapters: dict[int, int] = {}
    for number, _, _, ins in chest_boxes(rom):
        chapters[number] = min(chapters.get(number, ins.args[3]), ins.args[3])
    return chapters


def read_chest_positions(rom: ndspy.rom.NintendoDSRom) -> dict[int, dict[str, tuple[int, int]]]:
    """N° de coffre → {carte : (x, z)} : centre de sa boîte, dans le repère des positions du jeu (where.py)."""
    positions: dict[int, dict[str, tuple[int, int]]] = {}
    for number, map_code, box, _ in chest_boxes(rom):
        positions.setdefault(number, {})[map_code] = (box.args[1], box.args[3])
    return positions


OP_MINIMAP = 0x4037
"""Mini-carte de l'écran du haut (C70) : (1, texte nom du fichier, texte nom du lieu, décalage X, décalage Z,
échelle X, échelle Z, ?) ; pixel = décalage + position × échelle / 2^24 (code 0x021092E0 de l'overlay 0)."""
MAP_EVENTS = range(83000000, 83001000)
"""Scripts d'arrivée sur une carte (un par carte et par variante, dans l'ordre des cartes) : ils posent la mini-carte."""


def read_minimap_frames(eve: dict[int, bytes], evet: dict[int, bytes]) -> dict[int, tuple[str, int, int, int, int]]:
    """N° du script d'arrivée → (mini-carte, décalage X, décalage Z, échelle X, échelle Z)."""
    frames = {}
    for number in sorted(n for n in eve if n in MAP_EVENTS):
        texts = records(evet.get(number, b"\0\0\0\0"), 4)
        for ins in parse(eve[number])[0]:
            if ins.opcode == OP_MINIMAP and texts.get(ins.number):
                frames.setdefault(number, (texts[ins.number][0].decode("latin-1").removesuffix("_mn"),
                                           *ins.args[3:7]))
    return frames


def item_operations(code: list[Instruction]) -> list[tuple[str, int]]:
    """(« donne » / « vérifie » / « retire », objet) des constantes d'un script, y compris par une fonction locale
    (opcode 0x20xx) qui passe son paramètre à une commande d'inventaire."""
    kinds = {**{op: "donne" for op in OP_GIVE}, OP_CHECK: "vérifie", OP_REMOVE: "retire"}
    functions: dict[int, set[tuple[str, int]]] = {}
    current = None
    params: tuple[int, ...] = ()
    for ins in code:
        if ins.opcode == OP_FUNCTION:
            current = ins.args[1] if len(ins.args) >= 2 and 0x2000 <= ins.args[1] < 0x2100 else None
            params = ins.args[2:]
            if current is not None:
                functions[current] = set()
        elif current is not None and ins.opcode in kinds:
            for kind, value in zip(ins.types, ins.args):
                if kind == 5 and value in params:
                    functions[current].add((kinds[ins.opcode], params.index(value)))
    found = []
    for ins in code:
        if ins.opcode in kinds and ins.types and ins.types[0] == 1:
            found.append((kinds[ins.opcode], ins.args[0]))
        for kind, position in functions.get(ins.opcode, ()):
            if position < len(ins.types) and ins.types[position] == 1:
                found.append((kind, ins.args[position]))
    return found


def locked_doors(code: list[Instruction], texts: dict[int, list[bytes]]) -> list[tuple[int, int, str]]:
    """(n° d'instruction, clé, carte de destination) des portes fermées à clé d'un script de carte."""
    doors = []
    for ins in code:
        if ins.opcode == OP_DOOR and len(ins.args) == 23 and ins.args[22]:
            names = [t.decode("ascii", "replace") for t in texts.get(ins.number, []) if t.startswith(b"mr")]
            doors.append((ins.number, ins.args[22], names[0] if names else "?"))
    return doors


def map_exits(code: list[Instruction], texts: dict[int, list[bytes]], name: str) -> dict[str, int]:
    """Cartes voisines d'un script de carte → clé exigée (0 = aucune)."""
    exits: dict[str, int] = {}
    for ins in code:
        if ins.opcode not in (OP_EXIT, OP_DOOR) or 3 not in ins.types:
            continue
        key = ins.args[22] if ins.opcode == OP_DOOR and len(ins.args) == 23 else 0
        for text in texts.get(ins.number, []):
            target = text.decode("ascii", "replace")
            if target.startswith("mr") and not target.endswith("dt1") and target != name:
                exits[target] = min(exits.get(target, key), key) if target in exits else key
    return exits


def assign_areas(maps: dict[str, dict[str, int]], dev_names: dict[str, str]) -> dict[str, str]:
    """Zone de chaque carte : mot-clé du nom de développement, sinon préfixe, sinon zone d'une carte voisine."""
    areas: dict[str, str] = {}
    for name in maps:
        dev = dev_names.get(name, "")
        keyword = next((area for word, area in AREA_KEYWORDS.items() if word in dev), None)
        prefix = next((area for start, area in AREA_PREFIXES.items() if name.startswith(start)), None)
        if keyword or prefix:
            areas[name] = keyword or prefix
    changed = True
    while changed:
        changed = False
        for name, exits in sorted(maps.items()):
            if name in areas:
                continue
            for target in sorted(exits):
                if target in areas:
                    areas[name] = areas[target].split(" (déduit")[0] + " (déduit des liens)"
                    changed = True
                    break
    return areas


def read_area_unlocks(event_texts: dict[int, bytes], chapters: dict[int, int]) -> dict[str, tuple[int, int]]:
    """Zone → (chapitre, scène) d'après les messages « … a été ajouté(e) à la carte »."""
    unlocks: dict[str, tuple[int, int]] = {}
    for number, data in sorted(event_texts.items()):
        for texts in records(data, 4).values():
            for raw in texts:
                text = decode(raw).replace("\\n", " ").lower()
                if "ajouté" not in text or "à la carte" not in text:
                    continue
                for word, area in UNLOCK_KEYWORDS.items():
                    if word in text and area not in unlocks:
                        unlocks[area] = (chapters.get(number, 0), number)
    return unlocks


def read_script_chapters(text: bytes) -> dict[int, int]:
    """N° de script → chapitre, d'après DEBUG_SCRIPT_LIST.txt (« -chap05- » puis un n° par ligne)."""
    chapters = {}
    chapter = 0
    for line in text.decode("shift_jis", errors="replace").splitlines():
        line = line.strip()
        match = re.fullmatch(r"-chap(\d+)-", line)
        if match:
            chapter = int(match.group(1))
        elif line.isdigit():
            chapters[int(line)] = chapter
    return chapters


def _all_names(rom: ndspy.rom.NintendoDSRom) -> list[str]:
    names = []

    def walk(folder: ndspy.fnt.Folder, prefix: str) -> None:
        names.extend(prefix + name for name in folder.files)
        for name, sub in folder.folders:
            walk(sub, f"{prefix}{name}/")

    walk(rom.filenames, "")
    return names


def read_map_names(text: bytes) -> dict[str, str]:
    """Code de carte → nom japonais de développement (SCRIPTINFOMAP.TXT : « mr01b07.mbld, 稲妻町 病院 »)."""
    names = {}
    for line in text.decode("shift_jis", errors="replace").splitlines():
        match = re.match(r"(mr\w{5})\.mbld,\s*(.+)", line.strip())
        if match:
            names[match.group(1)] = match.group(2).strip()
    return names


def read_teams(pkh: bytes, pkb: bytes) -> dict[int, str]:
    count = len(pkb) // TEAM_SIZE
    ids = struct.unpack_from(f"<{count}I", pkh, 0x30)
    return {team_id: cstring(pkb, k * TEAM_SIZE, 32) for k, team_id in enumerate(ids)}


def read_matches(data: bytes) -> list[tuple[int, int, int]]:
    """(fiche, équipe adverse, octet haut du 2e mot = niveau ?) des fiches non vides."""
    matches = []
    for i in range(len(data) // ITEM_SIZE):
        words = struct.unpack_from("<24H", data, i * ITEM_SIZE)
        if words[0]:
            matches.append((i, words[0], words[1] >> 8))
    return matches


def read_units(data: bytes) -> dict[int, str]:
    return {i: cstring(data, i * UNIT_SIZE, 32) for i in range(len(data) // UNIT_SIZE)}


_TEXT_BYTES = set(range(0x20, 0x7F)) | set(ACCENTS) | {0x0A}


def _objectives_start(data: bytes) -> int:
    """Début des objectifs : le 1er enregistrement n° 1 (u8 numéro, u8 longueur, texte) suivi d'un autre."""
    def text_at(pos: int) -> int:
        length = data[pos + 1] if pos + 1 < len(data) else 0
        body = data[pos + 2:pos + 2 + length]
        return length if length >= 4 and len(body) == length and all(c in _TEXT_BYTES for c in body) else 0

    for pos in range(4, len(data) - 2):
        first = text_at(pos) if data[pos] == 1 else 0
        if first and text_at(pos + 2 + first):
            return pos
    raise ValueError("objectifs introuvables dans JinmyakuData.dat")


def read_milestones(data: bytes) -> tuple[list[tuple[int, int, str]], list[tuple[int, str]]]:
    """Étapes (type, numéro, titre) et objectifs (numéro, texte) de JinmyakuData.dat.

    Titres : u16 type, u16 numéro, u16 longueur (paire), texte. Type 2 = étape d'histoire (numéro 101–255),
    type 0 = recrutement (numéro − RECRUIT_TO_UNIT = fiche du joueur dans unitbase.dat).
    Objectifs, en fin de fichier : u8 numéro, u8 longueur, texte.
    """
    objectives_start = _objectives_start(data)
    titles = []
    i = 4
    while i < objectives_start - 2:
        length = struct.unpack_from("<H", data, i)[0]
        body = data[i + 2:i + 2 + length].rstrip(b"\0")
        if (4 <= length <= 64 and len(body) >= length - 1 and all(c in _TEXT_BYTES for c in body)
                and sum(chr(c).isalpha() for c in body) > 3):
            kind, number = struct.unpack_from("<HH", data, i - 4)
            titles.append((kind, number, decode(body)))
            i += 2 + length
        else:
            i += 2
    objectives = []
    i = objectives_start
    while i + 2 <= len(data) and data[i + 1]:
        objectives.append((data[i], decode(data[i + 2:i + 2 + data[i + 1]])))
        i += 2 + data[i + 1]
    return titles, objectives


def read_command_names(data: bytes, text: bytes) -> dict[int, str]:
    """N° de fiche de command.dat (= code des techniques de SCRIPTINFO.TXT) → nom français."""
    names = {}
    for k in range(1, len(data) // COMMAND_SIZE):
        slot = struct.unpack_from("<H", data, k * COMMAND_SIZE + 20)[0]
        name = cstring(text, slot * COMMAND_TEXT_SLOT, COMMAND_TEXT_SLOT) if slot else ""
        if name:
            names[k] = name
    return names


def read_technique_names(text: bytes) -> dict[int, str]:
    """Code → nom anglais interne, d'après les lignes « 0143, act100020.ssd, Fire Tornado » de SCRIPTINFO.TXT."""
    names: dict[int, str] = {}
    for match in re.finditer(rb"^(\d{4}), act\d+\.ssd, ([ -~]+?)\r?$", text, re.MULTILINE):
        names.setdefault(int(match.group(1)), match.group(2).decode("ascii"))
    return names


def md(value: str) -> str:
    return value.replace("|", "\\|").replace("\n", " ")


def match_group(number: int) -> str:
    return next((label for low, high, label in MATCH_GROUPS if low <= number <= high), "?")


def build_markdown(rom: ndspy.rom.NintendoDSRom, sha1: str, en: ndspy.rom.NintendoDSRom | None = None,
                   en_sha1: str = "") -> str:
    def get(key: str) -> bytes:
        return rom.getFileByName(FILES[key])

    def get_en(key: str) -> bytes:
        assert en is not None
        return en.getFileByName(FILES[key].replace("/fr/", "/en/"))

    if en is not None:
        items_en = {i: item.name for i, item in read_items(get_en("item")).items()}
        teams_en = read_teams(get_en("team_pkh"), get_en("team_pkb"))
        titles_en_list, _ = read_milestones(get_en("milestones"))
        titles_en = {number: title for _, number, title in titles_en_list}
        commands_en = read_command_names(get_en("command"), get_en("command_str"))
        world_map_en = [cstring(get_en("world_map"), k * 32, 32) for k in range(1, 8)]
    else:
        items_en, teams_en, titles_en, commands_en = {}, {}, {}, {}
        world_map_en = ["—"] * 7

    def en_of(table: dict[int, str], key: int) -> str:
        return md(table.get(key, "—"))

    items = read_items(get("item"))
    chests = read_treasure(get("treasure"))
    chest_maps = read_map_chests(rom)
    map_names = read_map_names(get("mapinfo"))
    chapters = read_script_chapters(get("script_list"))
    menu_items = set(struct.unpack_from(f"<{len(get('sortlist')) // 2}H", get("sortlist")))
    uses: dict[int, dict[str, set[str]]] = {}

    def add_use(item: int, kind: str, where: str) -> None:
        uses.setdefault(item, {}).setdefault(kind, set()).add(where)

    for number, data in sorted(read_pack(get("eve_pkh"), get("eve_pkb")).items()):
        if number in DEBUG_SCRIPTS:
            continue
        chapter = chapters.get(number)
        label = f"script {number:08d}" + (f" (ch. {chapter})" if chapter else "")
        for kind, item in item_operations(parse(data)[0]):
            add_use(item, kind, label)
    doors = []
    exits: dict[str, dict[str, int]] = {}
    for path in _all_names(rom):
        match = MAP_SCRIPTS.fullmatch(path)
        if not match:
            continue
        data = rom.getFileByName(path)
        code, end = parse(data)
        for kind, item in item_operations(code):
            add_use(item, kind, f"carte {match.group(1)}")
        if match.group(2) == "mbld":
            exits[match.group(1)] = map_exits(code, records(data, end), match.group(1))
        for number, key, target in locked_doors(code, records(data, end)):
            doors.append((match.group(1), number, key, target))
            add_use(key, "vérifie", f"porte {match.group(1)} → {target}")
    for number, content in chests.items():
        for item_id, _ in content:
            add_use(item_id, "donne", f"coffre {number} ({', '.join(chest_maps.get(number, ['?']))})")
    areas = assign_areas(exits, map_names)
    unlocks = read_area_unlocks(read_pack(get("evet_pkh"), get("evet_pkb")), chapters)
    unlocks.setdefault("Raimon", (1, 0))
    world_map = [cstring(get("world_map"), k * 32, 32) for k in range(1, 8)]

    def area_chapter(map_code: str) -> str:
        area = areas.get(map_code, "?").split(" (")[0]
        return str(unlocks[area][0]) if area in unlocks else "?"

    teams = read_teams(get("team_pkh"), get("team_pkb"))
    matches = read_matches(get("games"))
    units = read_units(get("units"))
    titles, objectives = read_milestones(get("milestones"))
    techniques = read_technique_names(get("scriptinfo"))
    commands = read_command_names(get("command"), get("command_str"))
    objective_by_number = dict(objectives)

    lines = [
        "# Noms tirés de la ROM",
        "",
        "Fichier produit par `research/scripts/extract_rom_data.py` : **ne pas le modifier à la main**, relancer le",
        f"script. ROM : FR `YEEF` rév. 0, SHA-1 `{sha1}`. Seuls les noms sont ici ; les tables brutes restent dans",
        "`research/extracted/` (ignoré par Git).",
        "",
        f"Noms anglais officiels (colonnes « EN ») : version anglaise européenne `YEEP` rév. 0, SHA-1 `{en_sha1 or '—'}`,",
        "mêmes tables dans les dossiers `en` (issue #31). Son code est différent (ARM9 et overlays) : les adresses",
        "mémoire de la version française ne valent pas pour elle.",
        "",
        "## Encodage du texte",
        "",
        "ASCII, plus les lettres accentuées sur un octet de `0xB1` à `0xCF` (Latin-1 minuscule décalé, `÷` sauté),",
        "plus des symboles et des restes japonais en Shift-JIS sur deux octets. Détail dans",
        "`research/scripts/rom_text.py`.",
        "",
        "| Octet | Lettre | Vue dans le jeu |",
        "|---|---|---|",
    ]
    for byte, letter in sorted(ACCENTS.items()):
        lines.append(f"| `0x{byte:02X}` | {letter} | {'oui' if letter in SEEN_ACCENTS else 'déduite'} |")

    lines += [
        "",
        "## Formats",
        "",
        "| Fichier | Format |",
        "|---|---|",
        f"| `{FILES['item']}` | fiches de {ITEM_SIZE} octets, n° = identifiant de l'objet ; nom sur 32 octets, catégorie à l'octet 33 |",
        f"| `{FILES['treasure']}` | u32 nombre de cases (1024) + 12 octets, puis cases de {TREASURE_SIZE} octets : 4 × (u16 objet, u16 quantité). Le coffre n° n lit la case n − 1 |",
        f"| `data_iz/script/mrXXyYYobj.dat` | u32 nombre + 12 octets, puis fiches de {MAP_OBJECT_SIZE} octets : octet 0 = n° dans la carte, octet 1 = type ({MAP_OBJECT_CHEST} = coffre), position en 3 floats à +0x10 (parfois nulle), u32 n° de coffre à +0x28 |",
        f"| `{FILES['games']}` | fiches de {ITEM_SIZE} octets ; u16 n° 0 = équipe adverse ; octet haut du u16 n° 1 = niveau ? |",
        f"| `{FILES['team_pkh']}` / `team.pkb` | `.pkh` : liste de u32 (n° d'équipe) dès `0x30` ; `.pkb` : fiches de {TEAM_SIZE} octets dans le même ordre, nom sur 32 octets |",
        f"| `{FILES['milestones']}` | titres : u16 type, u16 numéro, u16 longueur (paire), texte ; objectifs en fin de fichier : u8 numéro, u8 longueur, texte |",
        f"| `{FILES['units']}` | fiches de {UNIT_SIZE} octets, n° = identifiant du joueur ; nom complet sur 32 octets, puis nom court |",
        "",
        f"## Étapes de l'histoire ({len(titles)})",
        "",
        "Dans l'ordre du fichier. Type 2 = étape (son numéro sert aussi à l'objectif affiché avant) ; type 0 =",
        "recrutement (numéro − 67 = fiche du joueur dans `unitbase.dat` ; vérifié sur les 7 noms).",
        "",
        "| # | Type | Numéro | Titre (FR) | Titre (EN) | Objectif avant l'étape (FR) / joueur |",
        "|---|---|---|---|---|---|",
    ]
    for n, (kind, number, title) in enumerate(titles, 1):
        if kind == 2:
            extra = objective_by_number.get(number, "")
        else:
            unit = number - RECRUIT_TO_UNIT
            extra = f"fiche joueur {unit} : {units.get(unit, '?')}"
        lines.append(f"| {n} | {kind} | {number} | {md(title)} | {en_of(titles_en, number)} | {md(extra)} |")

    lines += ["", "Autres textes d'objectifs (conditions et recrutements) :", ""]
    for number, text in objectives:
        if number < 101:
            lines.append(f"- {number} : {md(text)}")

    lines += [
        "",
        f"## Matchs ({len(matches)} fiches non vides de `games.dat`)",
        "",
        "| Fiche | Groupe (hypothèse) | Équipe adverse (FR / EN) | Niveau ? |",
        "|---|---|---|---|",
    ]
    for number, team, level in matches:
        lines.append(f"| {number} | {match_group(number)} | {team} {md(teams.get(team, '?'))} / "
                     f"{en_of(teams_en, team)} | {level} |")

    lines += ["", f"## Équipes ({len(teams)})", "", "| N° | Nom (FR) | Nom (EN) |", "|---|---|---|"]
    lines += [f"| {team_id} | {md(name)} | {en_of(teams_en, team_id)} |" for team_id, name in teams.items()]

    behind: dict[str, list[str]] = {}
    for number in sorted(chests):
        for map_code in chest_maps.get(number, []):
            behind.setdefault(map_code, []).append(str(number))
    lines += [
        "",
        "## Zones de la carte générale",
        "",
        f"Noms officiels (`{FILES['world_map']}`, n° 1 à 7) : {', '.join(world_map)}. Chapitre d'ouverture d'après les",
        "scènes qui affichent « … a été ajouté(e) à la carte » (chapitre de la scène dans `DEBUG_SCRIPT_LIST.txt`).",
        "",
        "| Zone | Zone (EN) | Ouverte au chapitre | Scène |",
        "|---|---|---|---|",
    ]
    for area, area_en in zip(world_map, world_map_en):
        chapter, scene = unlocks.get(area, (0, 0))
        when = "départ" if area == "Raimon" else (str(chapter) if chapter else "? (visite d'histoire ?)")
        lines.append(f"| {area} | {md(area_en)} | {when} | {f'{scene:08d}' if scene else '—'} |")

    lines += [
        "",
        f"## Cartes ({len(exits)})",
        "",
        "Liens lus dans les scripts de carte (`script/fr/mrXXyYY.mbld` : sorties `0x4027` et portes `0x4021`, 🔒 =",
        "clé exigée). Seules les cartes `mr01` à `mr06` existent dans la ROM (les `mr07`–`mr18` de",
        "`SCRIPTINFOMAP.TXT` n'ont aucun fichier). Zone `mr04` / `mr06` déduite des liens (derrière la gare). **Lieu** :",
        "nom officiel affiché au-dessus de la mini-carte (table de l'ARM9, C54) ; entre crochets, traduction de Claude pour",
        "les cartes sans nom (terrain de la Royal Academy, centre d'entraînement, cartes de test).",
        "",
        "| Carte | Zone | Nom de développement (JP) | Lieu (FR) | Lieu (EN) | Mène à | Coffres |",
        "|---|---|---|---|---|---|---|",
    ]
    places_fr = read_place_names(rom, b"Foyer sportif", 3)
    places_en = read_place_names(en, b"Front Gate") if en else {}
    for map_code, targets in sorted(exits.items()):
        links = ", ".join(f"{t} 🔒{k}" if k else t for t, k in sorted(targets.items()))
        label_fr = places_fr.get(map_code) or f"[{MAP_LABELS.get(map_code, '?')}]"
        lines.append(f"| {map_code} | {md(areas.get(map_code, '?'))} | {md(map_names.get(map_code, '—'))} | "
                     f"{md(label_fr)} | {md(places_en.get(map_code, '—'))} | {links} | "
                     f"{', '.join(behind.get(map_code, [])) or '—'} |")

    unplaced = sorted(set(chests) - set(chest_maps))
    lines += [
        "",
        f"## Coffres ({len(chests)})",
        "",
        "Coffres placés par les cartes (`mrXXyYYobj.dat`, fiche de type 3) et contenu lu dans `treasurebox.dat`. Les",
        f"{len(chest_maps)} numéros placés sur les cartes sont exactement les {len(chests)} coffres non vides ; les autres",
        "cases ne servent pas. Les numéros vont par blocs de 10 par carte. « Ch. » = chapitre d'ouverture de la zone",
        "(hypothèse : une pièce peut ne s'ouvrir que plus tard, ou être fermée à clé, voir « Cartes »).",
        "",
        "| Coffre | Carte(s) | Zone | Lieu (FR, non officiel) | Ch. | Objet | Nom (FR) | Nom (EN) | Catégorie | Quantité |",
        "|---|---|---|---|---|---|---|---|---|---|",
    ]
    for number, content in sorted(chests.items()):
        maps = chest_maps.get(number, [])
        map_label = ", ".join(maps) if maps else "?"
        first = maps[0] if maps else ""
        label = places_fr.get(first) or f"[{MAP_LABELS.get(first, '?')}]"
        place = f"{md(areas.get(first, '?'))} | {md(label)} | {area_chapter(first)}"
        for item_id, quantity in content:
            item = items.get(item_id)
            name = item.name if item else "?"
            category = ITEM_CATEGORIES.get(item.category, hex(item.category)) if item else "?"
            lines.append(f"| {number} | {map_label} | {place} | {item_id} | {md(name)} | {en_of(items_en, item_id)} | "
                         f"{category} | {quantity} |")
    if unplaced:
        lines += ["", f"Coffres non vides placés par aucune carte : {unplaced}."]
    shared = {n: m for n, m in sorted(chest_maps.items()) if n in chests and len({x[:5] for x in m}) > 1}
    if shared:
        lines += ["", "Coffres placés sur des cartes de groupes différents (anomalie à vérifier en jeu) : "
                  + "; ".join(f"{n} ({', '.join(m)})" for n, m in shared.items()) + "."]
    lonely = sorted(set(chest_maps) - set(chests))
    if lonely:
        lines += ["", f"Numéros placés sur une carte mais vides dans la table : {lonely}."]

    key_items = [item for item in items.values() if item.category in KEY_CATEGORIES]
    lines += [
        "",
        f"## Objets clés et documents ({len(key_items)})",
        "",
        "Qui donne, vérifie ou retire chaque objet, d'après les scripts (constantes seulement ; scripts de débogage",
        "exclus) et les coffres. « Menu » = présent dans `itemsortlist.dat` (liste d'affichage du menu) : un objet",
        "absent du menu et que rien ne donne est sans doute du contenu abandonné (à vérifier en jeu).",
        "",
        "| N° | Nom (FR) | Nom (EN) | Menu | Donné par | Vérifié par | Retiré par |",
        "|---|---|---|---|---|---|---|",
    ]

    def cell(item_id: int, kind: str) -> str:
        where = sorted(uses.get(item_id, {}).get(kind, ()))
        if len(where) > 4:
            return md("; ".join(where[:3]) + f" ; … ({len(where)} en tout)")
        return md("; ".join(where)) or "—"

    for item in key_items:
        lines.append(f"| {item.id} | {md(item.name)} | {en_of(items_en, item.id)} | {'oui' if item.id in menu_items else 'non'} | "
                     f"{cell(item.id, 'donne')} | {cell(item.id, 'vérifie')} | {cell(item.id, 'retire')} |")

    lines += [
        "",
        f"## Portes fermées à clé ({len(doors)})",
        "",
        f"Objets de carte `0x{OP_DOOR:04X}` à 23 arguments dont le dernier est un objet ; destination = texte de",
        "l'instruction. Que la porte s'ouvre seulement avec la clé dans l'inventaire reste à vérifier en jeu (issue #13).",
        "",
        "| Carte | Instruction | Clé (FR / EN) | Mène à | Coffres de la destination |",
        "|---|---|---|---|---|",
    ]
    for map_code, number, key, target in doors:
        name = items[key].name if key in items else "?"
        lines.append(f"| {map_code} | {number} | {key} {md(name)} / {en_of(items_en, key)} | {target} | {', '.join(behind.get(target, [])) or '—'} |")

    lines += ["", f"## Objets ({len(items)})", ""]
    for category, label in ITEM_CATEGORIES.items():
        group = [item for item in items.values() if item.category == category]
        if not group:
            continue
        lines += [f"### {label} (`0x{category:02X}`, {len(group)})", "", "| N° | Nom (FR) | Nom (EN) |", "|---|---|---|"]
        lines += [f"| {item.id} | {md(item.name)} | {en_of(items_en, item.id)} |" for item in group]
        lines.append("")
    others = [item for item in items.values() if item.category not in ITEM_CATEGORIES]
    if others:
        lines += ["### Autres catégories", "", "| N° | Catégorie | Nom |", "|---|---|---|"]
        lines += [f"| {item.id} | `0x{item.category:02X}` | {md(item.name)} |" for item in others]
        lines.append("")

    lines += [
        f"## Techniques et capacités ({len(commands)})",
        "",
        f"`{FILES['command']}` (fiches de {COMMAND_SIZE} octets) et `command.STR` (cases de {COMMAND_TEXT_SLOT} octets). Le n° de",
        "fiche est le code des techniques de `data_iz/SCRIPTINFO.TXT` (0143 Fire Tornado = « Tornade de feu ») : le",
        "nom interne anglais vient de cette liste de développement, ce n'est pas forcément le nom anglais officiel.",
        "« Manuel » = objet « manuel de technique » qui apprend cette technique (u16 à l'octet 34 de sa fiche).",
        "",
        "| N° | Nom (FR) | Nom (EN) | Nom interne (EN, dév.) | Manuel |",
        "|---|---|---|---|---|",
    ]
    manuals: dict[int, list[int]] = {}
    for item in items.values():
        if item.category == 0x0F:
            manuals.setdefault(item.technique, []).append(item.id)
    for number, name in sorted(commands.items()):
        manual = ", ".join(str(i) for i in manuals.get(number, [])) or "—"
        lines.append(f"| {number} | {md(name)} | {en_of(commands_en, number)} | {md(techniques.get(number, '—'))} | "
                     f"{manual} |")
    orphans = sorted(f"{i} ({t})" for t, ids in manuals.items() if t not in commands for i in ids)
    if orphans:
        lines += ["", f"Manuels dont la technique n'a pas de nom : {', '.join(orphans)}."]
    return "\n".join(lines) + "\n"


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("rom", nargs="?", type=Path, default=DEFAULT_ROM)
    parser.add_argument("--en", type=Path, default=DEFAULT_ROM_EN, help="ROM anglaise YEEP (noms EN)")
    parser.add_argument("--out", type=Path, default=REPO / "research" / "rom_names.md")
    parser.add_argument("--extract-dir", type=Path, default=REPO / "research" / "extracted")
    args = parser.parse_args()

    raw = args.rom.read_bytes()
    sha1 = hashlib.sha1(raw).hexdigest()
    if sha1 != EXPECTED_SHA1:
        raise SystemExit(f"ROM inattendue (SHA-1 {sha1}) : ce script ne connaît que FR YEEF rév. 0 ({EXPECTED_SHA1}).")
    rom = ndspy.rom.NintendoDSRom(raw)

    for path in FILES.values():
        target = args.extract_dir / path
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_bytes(rom.getFileByName(path))

    en = None
    en_sha1 = ""
    if args.en.exists():
        raw_en = args.en.read_bytes()
        en_sha1 = hashlib.sha1(raw_en).hexdigest()
        if en_sha1 != EXPECTED_SHA1_EN:
            raise SystemExit(f"ROM anglaise inattendue (SHA-1 {en_sha1}) : attendue EN YEEP rév. 0 ({EXPECTED_SHA1_EN}).")
        en = ndspy.rom.NintendoDSRom(raw_en)
    else:
        print(f"Pas de ROM anglaise ({args.en}) : colonnes EN vides.")
    args.out.write_text(build_markdown(rom, sha1, en, en_sha1), encoding="utf-8")
    print(f"Écrit : {args.out} ; tables brutes dans {args.extract_dir}")


if __name__ == "__main__":
    main()
