"""Résumé des scripts de contrôle de chapitre (`script/eve.pkb`, n° 9C010000) : pour chaque fonction, la carte
où elle s'applique, la valeur de StoryFlag exigée, la zone de déclenchement, la scène jouée et la nouvelle valeur.

    research/.venv/bin/python research/scripts/story_steps.py 1          # chapitre 1
    research/.venv/bin/python research/scripts/story_steps.py 1 --min 1060

Lecture (issue #9, à confirmer en jeu) : `0x7011 (saut, texte)` = « si la carte en cours n'est pas <texte>, sauter » ;
`0x7003 (5, n)` = « si StoryFlag ≠ n, sauter » (variable 65540) ; `0x7003 (4, n)` ou `(n, 4)` = « si la zone de
déclenchement n'est pas n » (n = argument du `0x4021` qui suit la boîte `0x4020` dans le script de carte) ; `0x4047 (2, n)` = jouer la
scène n ; `0x7001 (6, n)` = StoryFlag ← n. StoryFlag est en mémoire à 0x020DC5E8 (u16, voir research/ram_map.md).
"""
from __future__ import annotations

import argparse

import ndspy.rom
from paths import ROM_FR
from ssd import parse, read_pack, records

STORY_FLAG = 65540


def steps(chapter: int) -> list[dict]:
    rom = ndspy.rom.NintendoDSRom(ROM_FR.read_bytes())
    get = rom.getFileByName
    number = 91000000 + chapter * 10000
    code, _ = parse(read_pack(get("data_iz/script/eve.pkh"), get("data_iz/script/eve.pkb"))[number])
    texts = records(read_pack(get("data_iz/script/fr/evet.pkh"), get("data_iz/script/fr/evet.pkb"))[number], 4)
    out: list[dict] = []
    current: dict = {}
    for ins in code:
        if ins.opcode == 0x3001:
            if current.get("scene") or current.get("text"):
                out.append(current)
            # 4118 = fonction appelée par une zone de déclenchement, 4119 = à l'arrivée sur la carte (hypothèse)
            current = {"function": ins.args[0], "kind": {4118: "zone", 4119: "arrivée"}.get(ins.args[1], ins.args[1])}
        elif ins.opcode == 0x7011 and len(ins.types) == 2 and ins.types[1] == 3:
            current["map"] = b"".join(texts.get(ins.number, [b"?"])).decode("latin-1")
        elif ins.opcode == 0x7003 and ins.types == (5, 1) and ins.args[0] == STORY_FLAG:
            current["flag"] = ins.args[1]
        elif ins.opcode == 0x7003 and ins.types in ((4, 1), (1, 4)):
            current["trigger"] = ins.args[1] if ins.types == (4, 1) else ins.args[0]
        elif ins.opcode == 0x4047:
            current["scene"] = ins.args[1]
        elif ins.opcode == 0x7001 and ins.types == (6, 1) and ins.args[0] == STORY_FLAG:
            current["next"] = ins.args[1]
        elif ins.opcode == 0x301D:
            current["text"] = b"".join(texts.get(ins.number, [b""])).decode("latin-1")[:60]
    if current.get("scene") or current.get("text"):
        out.append(current)
    return out


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("chapter", type=int)
    parser.add_argument("--min", type=int, default=0, help="n'afficher que StoryFlag ≥ cette valeur")
    args = parser.parse_args()
    for step in steps(args.chapter):
        if step.get("flag", 0) >= args.min:
            print(step)


if __name__ == "__main__":
    main()
