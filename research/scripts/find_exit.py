"""Cartes qui ont une sortie vers une carte donnée (pour trouver le chemin).

    research/.venv/bin/python research/scripts/find_exit.py mr01i16
"""
from __future__ import annotations

import sys

import ndspy.rom
from map_boxes import exits
from paths import ROM_FR


def map_names() -> list[str]:
    rom = ndspy.rom.NintendoDSRom(ROM_FR.read_bytes())
    folder = rom.filenames["data_iz/script/fr"]
    return sorted(name[:-5] for name in folder.files if name.endswith(".mbld"))


def main(target: str) -> None:
    for name in map_names():
        for label, box in exits(name):
            if label == target:
                print(name, box)


if __name__ == "__main__":
    main(sys.argv[1])
