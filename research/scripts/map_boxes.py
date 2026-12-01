"""Sorties, portes et zones d'un script de carte (pour se téléporter au bon endroit).

    research/.venv/bin/python research/scripts/map_boxes.py mr01b02

0x4027 = sortie vers la carte en texte (x, y, z, largeur, hauteur, profondeur…) ; 0x4020 = boîte (type, x, y, z, …),
suivie d'un 0x4021 : (n,) = zone n des scripts de chapitre ; (4, n°, 0, …) = coffre ; avec un texte = porte.
"""
from __future__ import annotations

import functools
import sys

import ndspy.rom
from paths import ROM_FR
from ssd import parse, records


def exits(name: str) -> list[tuple[str, tuple[int, ...]]]:
    """Sorties (0x4027) de la carte : (carte d'arrivée, (x, y, z, largeur, hauteur, profondeur))."""
    code, texts = _script(name)
    return [(texts[ins.number][0].decode("latin-1"), ins.args[:6]) for ins in code
            if ins.opcode == 0x4027 and texts.get(ins.number)]


@functools.cache
def _rom() -> ndspy.rom.NintendoDSRom:
    return ndspy.rom.NintendoDSRom(ROM_FR.read_bytes())


def _script(name: str):
    data = _rom().getFileByName(f"data_iz/script/fr/{name}.mbld")
    code, end = parse(data)
    return code, records(data, end)


def main(name: str) -> None:
    code, texts = _script(name)
    for ins in code:
        if ins.opcode in (0x4020, 0x4021, 0x4027):
            labels = [t.decode("latin-1") for t in texts.get(ins.number, [])]
            print(f"{ins.opcode:#06x} n°{ins.number} {ins.args[:9]} {labels or ''}")


if __name__ == "__main__":
    main(sys.argv[1])
