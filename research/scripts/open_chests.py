"""Ouvre les coffres encore fermés de la carte en cours (ROM française, BizHawk de recherche, télécommande).

    python3 research/scripts/open_chests.py          # tous les coffres de la carte
    python3 research/scripts/open_chests.py list     # coffres de la carte : n° de boîte, position, ouvert ou non
    IE1_PLAYER_SLOT=10 python3 research/scripts/open_chests.py tous   # après la fin : aussi ceux du « chapitre 11 »
    IE1_ROM=en …                                     # ROM anglaise (adresses à − 0x560)

Pour chaque boîte « coffre » du script de carte (0x4020 suivie de 0x4021 (4, n° dans la carte, 0, chapitre), voir
map_boxes.py et C65) : se téléporter devant la boîte, regarder vers elle, appuyer sur A, et voir si un nouveau bit de la
table des coffres (0x020E0960, C28) s'allume. Un coffre n'est là qu'à partir de son chapitre. Ne marche que si le
personnage n° 0 est Mark (pas après la fin du jeu). On n'y touche que sur une carte où le joueur est entré à pied : les
portes à clé ont déjà été passées (une carte n'a jamais deux clés différentes pour ses coffres).
Réservé à une partie de Claude.
"""
from __future__ import annotations

import itertools
import math
import sys

from map_boxes import _script
from remote import send
from where import SHIFT, goto, where

OPENED = 0x0E0960 - SHIFT
STORY_FLAG = 0x0DC5E8 - SHIFT
TABLE_SIZE = 80


def opened() -> int:
    line = next(x for x in send([f"read {OPENED:06X} {TABLE_SIZE}"]).splitlines() if x.startswith("read"))
    return sum(int(b, 16).bit_count() for b in line.split(":", 1)[1].split())


STAND = 2608
"""Distance au centre de la boîte où se placer. Le 8e paramètre de la boîte est son angle (4096 = 1 radian : 6434 =
un quart de tour) : sans rotation on se place côté +Z en regardant en haut ; la rotation tourne ce côté (6434 : côté +X
en regardant à gauche). Trouvé en jeu sur les coffres 31, 32, 33, 34 et 81."""
QUARTER = 6434
DIRECTIONS = ((0, -1, "Up"), (1, -1, "Up+Right"), (1, 0, "Right"), (1, 1, "Down+Right"), (0, 1, "Down"),
              (-1, 1, "Down+Left"), (-1, 0, "Left"), (-1, -1, "Up+Left"))
"""Croix : (x, z) de chaque direction (haut = −z)."""


def approach(angle: int) -> tuple[int, int, list[str]]:
    """Où se placer par rapport au centre de la boîte (dx, dz) et vers où regarder : côté +Z tourné de l'angle de la
    boîte ; les deux directions de la croix les plus proches de celle qui va vers la boîte (coffres posés de biais)."""
    theta = angle / 4096
    dx, dz = STAND * math.sin(theta), STAND * math.cos(theta)
    ranked = sorted(DIRECTIONS, key=lambda d: -(d[0] * -dx + d[1] * -dz) / math.hypot(d[0], d[1]))
    return round(dx), round(dz), [name for _, _, name in ranked[:2]]


def chest_boxes(name: str) -> list[tuple[int, int, int, int, int, int]]:
    """(x, y, z, angle, n° du coffre dans la carte, chapitre d'apparition) de chaque boîte « coffre »."""
    code, _ = _script(name)
    boxes = []
    for previous, ins in itertools.pairwise(code):
        if previous.opcode == 0x4020 and ins.opcode == 0x4021 and ins.args and ins.args[0] == 4:
            boxes.append((previous.args[1], previous.args[2], previous.args[3], previous.args[7], ins.args[1],
                          ins.args[3]))
    return boxes


def open_all(every_chapter: bool = False) -> None:
    name = where()[0]
    line = next(x for x in send([f"read {STORY_FLAG:06X} 4"]).splitlines() if x.startswith("read"))
    current = int.from_bytes(bytes(int(b, 16) for b in line.split(":", 1)[1].split()), "little") // 1000
    boxes = [box for box in chest_boxes(name) if every_chapter or box[5] <= current]
    print(name, "chapitre", current, ":", len(boxes), "coffre(s) déjà là")
    for x, y, z, angle, number, chapter in boxes:
        dx, dz, directions = approach(angle)
        before = opened()
        for direction in directions:
            goto(x + dx, z + dz, y + 100)  # un peu au-dessus du sol de la boîte : le personnage s'y pose
            send(["wait 20", f"press {direction} 4", "wait 10", "press A 5", "wait 60"])
            if opened() > before:
                send(["wait 30", "press A 5", "wait 40", "press A 5", "wait 40", "press B 5", "wait 30"])
                print(f"  objet {number} (chapitre {chapter}) ouvert")
                break
            send(["press B 5", "wait 30", "press B 5", "wait 30"])
        else:
            print(f"  objet {number} (chapitre {chapter}) rien (déjà ouvert, ou pas encore là)")


if __name__ == "__main__":
    if sys.argv[1:] == ["list"]:
        current = where()[0]
        for box in chest_boxes(current):
            print(current, box)
    else:
        open_all(sys.argv[1:] == ["tous"])
