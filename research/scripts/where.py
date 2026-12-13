"""Position du joueur dans la carte en cours, et téléportation (voir research/ram_map.md, C30).

    python3 research/scripts/where.py                 # carte, X Y Z
    python3 research/scripts/where.py goto -38175 62000        # se placer en (X, Z), même hauteur
    python3 research/scripts/where.py goto -38175 62000 -2936  # avec la hauteur Y

Réservé aux états de Claude (7, 8, 9…) : écrire la position ne se fait jamais dans une partie du joueur.
"""
from __future__ import annotations

import os
import struct
import sys

from remote import send

SHIFT = {"en": 0x560, "es": 0x120}.get(os.environ.get("IE1_ROM", ""), 0)
"""IE1_ROM=en : ROM anglaise YEEP, adresses à − 0x560 (C51, C68) ; es : ROM espagnole YEES, à − 0x120 (C82)."""
PLAYER_SLOT = int(os.environ.get("IE1_PLAYER_SLOT", "0"))
"""N° du personnage qu'on déplace : 0 = Mark pendant l'histoire ; après la fin, Mark est plus loin dans le tableau (le
personnage de fiche n° 10, suivi des fiches 30, 2 et 0 : n° 10 dans la partie FR, 5 dans la partie EN, C68)."""
POSITION = 0x183988 - SHIFT + 0xD4 * PLAYER_SLOT  # offset Main RAM : X, Y, Z (s32), puis une 2e copie identique
CURRENT_MAP = 0x0D4808 - SHIFT


def _bytes(line: str) -> bytes:
    return bytes(int(value, 16) for value in line.split(":", 1)[1].split())


def where() -> tuple[str, int, int, int]:
    lines = [line for line in send([f"read {CURRENT_MAP:06X} 8", f"read {POSITION:06X} 12"]).splitlines()
             if line.startswith("read")]
    name = _bytes(lines[0]).split(b"\0", 1)[0].decode("ascii", "replace")
    x, y, z = struct.unpack("<3i", _bytes(lines[1]))
    return name, x, y, z


def goto(x: int, z: int, y: int | None = None) -> None:
    if y is None:
        y = where()[2]
    data = struct.pack("<3i", x, y, z) * 2
    send([f"write {POSITION:06X} " + " ".join(f"{b:02X}" for b in data), "wait 10"])


def main(argv: list[str]) -> None:
    if argv and argv[0] == "goto" and len(argv) in (3, 4):
        goto(*(int(value) for value in argv[1:]))
    elif argv:
        raise SystemExit(__doc__)
    print("carte {} : X {} Y {} Z {}".format(*where()))


if __name__ == "__main__":
    main(sys.argv[1:])
