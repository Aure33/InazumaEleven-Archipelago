"""Ouvre les coffres encore fermés de la carte en cours (ROM française, BizHawk de recherche, télécommande).

    python3 research/scripts/open_chests.py          # tous les coffres de la carte
    python3 research/scripts/open_chests.py list     # coffres de la carte : n° de boîte, position, ouvert ou non

Pour chaque boîte « coffre » du script de carte (0x4020 suivie de 0x4021 (4, n° dans la carte, 0, chapitre), voir
map_boxes.py et C65) : se téléporter devant la boîte, regarder vers elle, appuyer sur A, et voir si un nouveau bit de la
table des coffres (0x020E0960, C28) s'allume. Un coffre n'est là qu'à partir de son chapitre. Ne marche que si le
personnage n° 0 est Mark (pas après la fin du jeu). On n'y touche que sur une carte où le joueur est entré à pied : les
portes à clé ont déjà été passées (une carte n'a jamais deux clés différentes pour ses coffres).
Réservé à une partie de Claude.
"""
from __future__ import annotations

import itertools
import sys

from map_boxes import _script
from remote import send
from where import goto, where

OPENED = 0x0E0960
TABLE_SIZE = 80


def opened() -> int:
    line = next(x for x in send([f"read {OPENED:06X} {TABLE_SIZE}"]).splitlines() if x.startswith("read"))
    return sum(int(b, 16).bit_count() for b in line.split(":", 1)[1].split())


STAND = 2608
"""Distance au centre de la boîte où se placer : côté +X (regarder à gauche) si la boîte est tournée en X (8e
paramètre non nul), sinon côté +Z (regarder en haut). Trouvé en jeu sur les coffres 31, 32 et 81."""


def chest_boxes(name: str) -> list[tuple[int, int, int, bool, int, int]]:
    """(x, y, z, tournée en X, n° du coffre dans la carte, chapitre d'apparition) de chaque boîte « coffre »."""
    code, _ = _script(name)
    boxes = []
    for previous, ins in itertools.pairwise(code):
        if previous.opcode == 0x4020 and ins.opcode == 0x4021 and ins.args and ins.args[0] == 4:
            boxes.append((previous.args[1], previous.args[2], previous.args[3], previous.args[7] != 0, ins.args[1],
                          ins.args[3]))
    return boxes


def open_all() -> None:
    name = where()[0]
    boxes = chest_boxes(name)
    print(name, len(boxes), "coffre(s)")
    for x, _, z, turned, number, chapter in boxes:
        before = opened()
        if turned:
            goto(x + STAND, z)
            direction = "Left"
        else:
            goto(x, z + STAND)
            direction = "Up"
        send(["wait 10", f"press {direction} 4", "wait 10", "press A 5", "wait 60"])
        if opened() > before:
            send(["press A 5", "wait 30", "press B 5", "wait 30"])
            print(f"  objet {number} (chapitre {chapter}) ouvert")
        else:
            send(["press B 5", "wait 20", "press B 5", "wait 20"])
            print(f"  objet {number} (chapitre {chapter}) rien (déjà ouvert, ou pas encore là)")


if __name__ == "__main__":
    if sys.argv[1:] == ["list"]:
        current = where()[0]
        for box in chest_boxes(current):
            print(current, box)
    else:
        open_all()
