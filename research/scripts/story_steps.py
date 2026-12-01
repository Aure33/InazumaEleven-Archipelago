"""Résumé des scripts de contrôle de chapitre (`script/eve.pkb`, n° 9C010000) : pour chaque fonction, la carte
où elle s'applique, la valeur de StoryFlag exigée, la zone de déclenchement, la scène jouée et la nouvelle valeur.

    research/.venv/bin/python research/scripts/story_steps.py 1          # chapitre 1
    research/.venv/bin/python research/scripts/story_steps.py 1 --min 1060
    research/.venv/bin/python research/scripts/story_steps.py --markdown research/story_flow.md   # tous les chapitres

Lecture (issue #9, à confirmer en jeu) : `0x7011 (saut, texte)` = « si la carte en cours n'est pas <texte>, sauter » ;
`0x7003 (5, n)` = « si StoryFlag ≠ n, sauter » (variable 65540) ; `0x7003 (4, n)` ou `(n, 4)` = « si la zone de
déclenchement n'est pas n » (n = argument du `0x4021` qui suit la boîte `0x4020` dans le script de carte) ; `0x4047 (2, n)` = jouer la
scène n ; `0x7001 (6, n)` = StoryFlag ← n. StoryFlag est en mémoire à 0x020DC5E8 (u32, voir research/ram_map.md).
"""
from __future__ import annotations

import argparse
from collections import defaultdict
from pathlib import Path

import ndspy.rom
from extract_rom_data import FILES, read_matches, read_teams
from paths import ROM_FR
from rom_text import decode
from ssd import parse, read_pack, records

STORY_FLAG = 65540
CHAPTERS = range(1, 11)
OBJECTIVE_MARK = "もくてき".encode("shift_jis")  # texte de contrôle qui précède l'objectif affiché par une scène
# Noms affichés en haut de l'écran du haut (images, pas du texte dans la ROM : relevés en jeu, C23)
SCREEN_NAMES = {
    "mr01b01": "Porte principale", "mr01b51": "Porte principale", "mr01b03": "Terrain de base-ball",
    "mr01b04": "Foyer sportif", "mr01i01": "Bâtiment princip. rdc", "mr01i02": "Bâtiment princip. 1er",
    "mr01i11": "Local du club", "mr02b91": "Tour", "mr02b92": "Etage de la tour", "mr02i12": "Maison de Mark",
}
DEFAULT_MATCH = 274  # « Jeunes d'Inabikari », niveau 0 : lancé par presque toutes les scènes, sans doute une valeur par défaut
KINDS = {"zone": "zone", "arrivée": "arrivée", 4116: "parler au perso", 4115: "après un match", 4131: "?"}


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
        elif ins.opcode == 0x7006 and ins.types == (1, 5) and ins.args[1] == STORY_FLAG:
            current["flag_min"] = ins.args[0]  # « n ≤ StoryFlag »
        elif ins.opcode == 0x7006 and ins.types == (5, 1) and ins.args[0] == STORY_FLAG:
            current["flag_max"] = ins.args[1]  # « StoryFlag ≤ n »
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


def objectives() -> dict[int, str]:
    """N° de scène → objectif qu'elle affiche (texte qui suit « もくてき » dans ses textes)."""
    rom = ndspy.rom.NintendoDSRom(ROM_FR.read_bytes())
    get = rom.getFileByName
    out = {}
    for number, data in read_pack(get("data_iz/script/fr/evet.pkh"), get("data_iz/script/fr/evet.pkb")).items():
        texts = [text for key in sorted(records(data, 4)) for text in records(data, 4)[key]]
        for k, text in enumerate(texts[:-1]):
            if text == OBJECTIVE_MARK:
                out[number] = decode(texts[k + 1]).replace("\\n", " ")
    return out


def _order(flag: int | str) -> int:
    """Clé de tri : la valeur, ou le bas de la fourchette « a–b »."""
    if isinstance(flag, int):
        return flag
    low = flag.split("–")[0]
    return int(low) if low else 0


def scene_matches() -> dict[int, list[str]]:
    """N° de scène → matchs qu'elle lance (`0x4046 (n)` = fiche n de games.dat, d'après le texte « ゲーム番号n »)."""
    rom = ndspy.rom.NintendoDSRom(ROM_FR.read_bytes())
    get = rom.getFileByName
    teams = read_teams(get(FILES["team_pkh"]), get(FILES["team_pkb"]))
    opponent = {entry: teams.get(team, str(team)) for entry, team, _ in read_matches(get(FILES["games"]))}
    out: dict[int, list[str]] = {}
    for number, data in read_pack(get("data_iz/script/eve.pkh"), get("data_iz/script/eve.pkb")).items():
        try:
            code, _ = parse(data)
        except (ValueError, IndexError):
            continue
        found = sorted({ins.args[0] for ins in code if ins.opcode == 0x4046 and ins.args} - {DEFAULT_MATCH})
        if found:
            out[number] = [f"{n} {opponent.get(n, '?')}" for n in found]
    return out


def markdown() -> str:
    goals = objectives()
    matches = scene_matches()
    lines = ["# Déroulé de l'histoire (généré)", "",
             "Produit par `research/scripts/story_steps.py --markdown` à partir des scripts de chapitre",
             "(`script/eve.pkb` n° 9C010000) : chaque ligne = une scène, jouée sur la carte indiquée quand StoryFlag",
             "(`0x020DC5E8`) a la valeur indiquée. « zone n » = boîte `0x4020` suivie de `0x4021 (n)` dans le script de",
             "carte (il faut y entrer à pied) ; « Matchs lancés » = fiches de `games.dat` (`0x4046`, hors 274) ; « parler au perso n » = personnage n° n de la carte (tableau en",
             "`0x02183988`, voir `ram_map.md`). Objectif = texte affiché par la scène. Lecture vérifiée en jeu jusqu'à",
             "StoryFlag 1125 (C32) ; au-delà, à confirmer.", ""]
    for chapter in CHAPTERS:
        grouped: dict[tuple, list[str]] = defaultdict(list)
        for step in steps(chapter):
            if "scene" not in step:
                continue
            flag = step.get("flag") or (f"{step.get('flag_min', '')}–{step.get('flag_max', '')}"
                                        if "flag_min" in step or "flag_max" in step else 0)
            key = (flag, step["scene"], KINDS.get(step.get("kind"), step.get("kind")), step.get("trigger"),
                   step.get("next"))
            grouped[key].append(step.get("map", "?"))
        lines += [f"## Chapitre {chapter}", "", "| StoryFlag | Carte(s) | Déclencheur | Scène | Ensuite | Objectif affiché | Matchs lancés |",
                  "|---|---|---|---|---|---|---|"]
        for (flag, scene, kind, trigger, after), maps in sorted(grouped.items(), key=lambda kv: (_order(kv[0][0]), kv[0][1])):
            names = ", ".join(f"{m} ({SCREEN_NAMES[m]})" if m in SCREEN_NAMES else m for m in sorted(set(maps)))
            how = f"{kind} {trigger}" if trigger is not None else str(kind)
            goal = goals.get(scene, "").replace("|", "\\|")
            played = ", ".join(matches.get(scene, []))
            lines.append(f"| {flag or '—'} | {names} | {how} | {scene} | {after or ''} | {goal} | {played} |")
        lines.append("")
    return "\n".join(lines)


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("chapter", type=int, nargs="?")
    parser.add_argument("--min", type=int, default=0, help="n'afficher que StoryFlag ≥ cette valeur")
    parser.add_argument("--markdown", type=Path, help="écrire le déroulé de tous les chapitres dans ce fichier")
    args = parser.parse_args()
    if args.markdown:
        args.markdown.write_text(markdown(), encoding="utf-8")
        print(f"Écrit : {args.markdown}")
        return
    if args.chapter is None:
        parser.error("donner un chapitre ou --markdown")
    for step in steps(args.chapter):
        if step.get("flag", 0) >= args.min:
            print(step)


if __name__ == "__main__":
    main()
