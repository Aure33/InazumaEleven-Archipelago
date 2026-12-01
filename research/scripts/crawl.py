"""Explorateur : depuis un état nommé, essaie chaque sortie et chaque porte, carte par carte, et note les cartes
atteintes. Sert à savoir quelles pièces sont ouvertes à un moment de l'histoire (chapitre des coffres, issue #18).

    research/.venv/bin/python research/scripts/crawl.py <état> [--keys] [--only mr01] [--out fichier.json]

--keys écrit les clés des portes (68–76) dans le sac après chaque chargement : on mesure alors ce que l'histoire
ouvre, pas les clés. Chaque essai recharge l'état puis suit le chemin déjà trouvé jusqu'à la carte de départ.
Réservé aux états de Claude, dans le BizHawk de recherche.
"""
from __future__ import annotations

import argparse
import json
from collections import deque

from map_boxes import _script
from remote import send
from where import goto, where

INVENTORY = 0x0CACEC
DOOR_KEYS = range(68, 77)
DIRECTIONS = {"Up": (0, 1), "Down": (0, -1), "Left": (1, 0), "Right": (-1, 0)}
"""Direction pressée -> (signe en X, signe en Z) du point de départ par rapport au centre de la boîte."""


def ways_out(name: str) -> list[tuple[str, tuple[int, int, int, int, int]]]:
    """(carte d'arrivée, (x, y, z, largeur, profondeur)) des sorties 0x4027 et des portes 0x4020 + 0x4021 (texte)."""
    code, texts = _script(name)
    found = []
    previous = None
    for ins in code:
        labels = [t.decode("latin-1") for t in texts.get(ins.number, []) if t.startswith(b"mr")]
        if ins.opcode == 0x4027 and labels:
            x, y, z, width, _, depth = ins.args[:6]
            found.append((labels[0], (x, y, z, width, depth)))
        elif ins.opcode == 0x4021 and labels and previous is not None and previous.opcode == 0x4020:
            _, x, y, z, width, _, depth = previous.args[:7]
            found.append((labels[0], (x, y, z, width, depth)))
        previous = ins
    return [(target, box) for target, box in found if target != name and not target.endswith("dt1")]


def load(state: str, keys: bool) -> None:
    orders = [f"load {state}", "wait 20"]
    if keys:
        orders += [f"write {INVENTORY + key:06X} 01" for key in DOOR_KEYS]
    send(orders)


def enter(target: str, box: tuple[int, int, int, int, int]) -> bool:
    """Marcher dans la boîte depuis chacun des 4 côtés, A à la fin ; vrai si la carte devient `target`."""
    start = where()[0]
    x, y, z, width, depth = box
    for direction, (sx, sz) in DIRECTIONS.items():
        goto(x + sx * (width + 4000), z + sz * (depth + 4000), y)
        send([f"press {direction} 80", "wait 20", "press A 10", "wait 160"])
        now = where()[0]
        if now == target:
            return True
        if now != start:
            return False  # une autre carte : le chemin n'est plus le bon
    return False


def follow(path: list[tuple[str, tuple[int, int, int, int, int]]]) -> bool:
    return all(enter(target, box) for target, box in path)


def crawl(state: str, keys: bool, only: str) -> dict[str, list[str]]:
    load(state, keys)
    start = where()[0]
    paths: dict[str, list] = {start: []}
    failed: dict[str, list[str]] = {}
    queue = deque([start])
    while queue:
        current = queue.popleft()
        for target, box in ways_out(current):
            if target in paths or not target.startswith(only):
                continue
            load(state, keys)
            ok = follow(paths[current]) and enter(target, box)
            print(f"{current} -> {target} : {'oui' if ok else 'non'}", flush=True)
            if ok:
                paths[target] = paths[current] + [(target, box)]
                queue.append(target)
            else:
                failed.setdefault(target, []).append(current)
    return {"start": [start], "reached": sorted(paths), "not_reached": sorted(set(failed) - set(paths))}


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("state")
    parser.add_argument("--keys", action="store_true")
    parser.add_argument("--only", default="mr")
    parser.add_argument("--out")
    args = parser.parse_args()
    result = crawl(args.state, args.keys, args.only)
    print(json.dumps(result, indent=1))
    if args.out:
        with open(args.out, "w") as file:
            json.dump(result, file, indent=1)


if __name__ == "__main__":
    main()
