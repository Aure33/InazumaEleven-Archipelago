"""Petites commandes pour avancer dans l'histoire avec la télécommande (sans souris).

    python3 research/scripts/play.py adv [n] [capture]   # n appuis sur A, accéléré (Start ouvre « Quitter ? » sur le terrain)
    python3 research/scripts/play.py state               # carte, StoryFlag, position
    python3 research/scripts/play.py npcs                # personnages de la carte (n°, x, y, z)
    python3 research/scripts/play.py talk <n> [capture]  # se placer devant le personnage n et appuyer sur A
    python3 research/scripts/play.py talkid <n°>         # parler au personnage de n° donné (« perso n » des scripts)
    python3 research/scripts/play.py flag <valeur>       # écrire StoryFlag (sauter un match, voir research/decisions.md)
    python3 research/scripts/play.py exit <carte> [n]    # aller à la sortie vers <carte> (n-ième si plusieurs) et la prendre
    python3 research/scripts/play.py town <x> <y>        # porte principale → carte de la ville → toucher (x, y)
                                                         #   Rivière (32, 172), Tour (222, 172)
    python3 research/scripts/play.py stylet              # glissé en diagonale : passe l'écran « Sortez votre stylet ! »
    python3 research/scripts/play.py kickoff [capture]   # « Sortez votre stylet ! » → coup d'envoi (Suite, Suite, Début)
    python3 research/scripts/play.py goal                # mini-match « Marquer 1 but en premier ! » lancé : 1 but écrit
    python3 research/scripts/play.py win [tours]         # match lancé : garder le score à 21-0 jusqu'à la fin (C38)

Adresses : research/ram_map.md (StoryFlag 0x020DC5E8, personnages 0x02183988 + 0xD4 × n, carte 0x020D4808,
score 0x020FA68C, buts 0x020CACC6).
Réservé aux états de Claude, jamais à une partie de l'utilisateur.
"""
from __future__ import annotations

import struct
import sys

from remote import send
from where import goto, where

STORY_FLAG = 0x0DC5E8
CHARACTERS = 0x183988
CHARACTER_SIZE = 0xD4
MAX_CHARACTERS = 24
SCORE = (0x0FA68C, 0x0FA694, 0x0CACC6)  # score affiché (2 copies) et nombre de buts : nous, eux
TIMER = 0x0CAC40  # temps de match (1/30 s), 2 copies
SKIP_TO = 53700  # 29:50 : les mi-temps des matchs de l histoire durent 30 min (C38)


def read(offset: int, size: int) -> bytes:
    line = next(line for line in send([f"read {offset:06X} {size}"]).splitlines() if line.startswith("read"))
    return bytes(int(value, 16) for value in line.split(":", 1)[1].split())


def story_flag() -> int:
    return struct.unpack("<I", read(STORY_FLAG, 4))[0]


def characters() -> list[tuple[int, int, int, int]]:
    data = read(CHARACTERS, CHARACTER_SIZE * MAX_CHARACTERS)
    out = []
    for n in range(MAX_CHARACTERS):
        x, y, z = struct.unpack_from("<3i", data, CHARACTER_SIZE * n)
        if (x, y, z) != (0, 0, 0):
            out.append((n, x, y, z))
    return out


def advance(presses: int, shot: str | None) -> None:
    orders = ["speed 800"]
    for i in range(presses):
        # 1 appui sur 4 avec B : certains dialogues (icône éclair) ignorent A ; B dit « Non » aux questions
        orders += ["press B 10" if i % 4 == 3 else "press A 10", "wait 40"]
    orders += ["speed 100"] + ([f"shot {shot}"] if shot else [])
    send(orders)


def take_exit(target: str, index: int = 0) -> None:
    """Marcher dans la sortie (boîte 0x4027 du script de carte) vers <target>. Une sortie ne se déclenche qu'en y
    entrant à pied (C41) : départ juste devant la boîte, puis, si la carte n'a pas changé, depuis l'intérieur ;
    A à la fin pour les sorties qui le demandent (échelles)."""
    from map_boxes import exits

    name, _, y, _ = where()
    x, _, z, width, _, depth = [box for label, box in exits(name) if label == target][index]
    for margin in (6000, -2000):
        if abs(x) / max(width, 1) >= abs(z) / max(depth, 1):  # sortie sur un bord gauche / droit
            sign = 1 if x > 0 else -1
            goto(x - sign * (width + margin), z, y)
            direction = "Right" if sign > 0 else "Left"
        else:
            sign = 1 if z > 0 else -1
            goto(x, z - sign * (depth + margin), y)
            direction = "Down" if sign > 0 else "Up"
        send([f"press {direction} 90", "wait 30", "press A 10", "wait 150"])
        if where()[0] != name:
            return


def win(rounds: int) -> None:
    """Pendant un match : réécrire 21-0 toutes les 100 images (un but adverse remet notre score à 0) et choisir
    l'action de gauche des duels (après l'éclair : la technique), « Retour au match » (A) après un but, et avancer le
    chrono à 29:50 ; jusqu'à ce que StoryFlag ou la carte change.
    Jamais d'appui à droite : en bas à droite se trouve « Menu » (abandon → écran titre)."""
    start = (where()[0], story_flag())
    writes = [f"write {offset:06X} 15 00" for offset in SCORE]
    for _ in range(rounds):
        timer = struct.unpack("<I", read(TIMER, 4))[0]
        if timer < SKIP_TO:  # chrono avancé à la fin de la mi-temps
            send([f"write {TIMER:06X} " + " ".join(f"{b:02X}" for b in struct.pack("<II", SKIP_TO, SKIP_TO))])
        send(["speed 800"] + (writes + ["wait 100", "touch 128 178 6", "wait 20", "touch 50 178 6", "wait 20",
                                        "press A 10"]) * 10 + ["speed 100"])
        now = (where()[0], story_flag())
        print(f"carte {now[0]} · StoryFlag {now[1]}")
        if now != start:
            return


def _screen() -> tuple[tuple[int, int, int], tuple[int, int, int]]:
    """Couleurs du bouton en bas à gauche et en bas à droite de l'écran du bas (capture « kick »)."""
    from paths import REMOTE_DIR
    from PIL import Image

    send(["shot kick"])
    with Image.open(REMOTE_DIR / "kick.png") as image:
        rgb = image.convert("RGB")
        return rgb.getpixel((40, 368)), rgb.getpixel((190, 368))


def kickoff(shot: str | None) -> None:
    """Début d'un match de l'histoire, selon l'écran : écran de formation (bouton « Infos » blanc) →
    « Suite » ; écran du coup d'envoi (« Début » bleu à gauche, « Menu » rouge à droite) → « Début » et ballon
    envoyé vers l'avant ; sinon un glissé (« Sortez votre stylet ! ») ou un appui sur A (dialogues)."""
    for i in range(150):
        left, right = _screen()
        if left[2] > left[0] + 40 and right[0] > right[2] + 30:
            send(["touch 64 176 6", "wait 200", "touch 128 30 6", "wait 120"] + ([f"shot {shot}"] if shot else []))
            return
        if min(left) > 200:
            send(["touch 228 176 6", "wait 200"])
        elif i % 3 == 0:  # écran « Sortez votre stylet ! » (un glissé sur un dialogue ne gêne pas)
            send(["swipe 60 170 200 40 15", "wait 120"])
        else:
            send(["press A 10", "wait 60"])
    raise SystemExit("Écran du coup d'envoi non trouvé")


def town(x: int, y: int) -> None:
    """Depuis la porte principale (mr01b01 / mr01b51) : boîte « Afficher la carte de la ville ? » au portail
    (0x4020 type 7, (10, 1, 0, 1)), Oui, puis toucher le lieu sur la carte de la ville."""
    goto(0, 108000, 2048)
    send(["press Down 20", "wait 20", "press A 10", "wait 90", "press A 10", "wait 150", f"touch {x} {y} 6", "wait 60",
          "press A 10", "wait 200"])


CHARACTER_ID = 0x80
"""u16 à +0x80 d'un personnage : son n° (= « perso n » de story_flow.md, la fiche du joueur pour les joueurs ; Nathan
Swift = 2)."""


def talk_id(person: int) -> None:
    """Parler au personnage dont le n° est `person` : se placer de chaque côté à sa hauteur, jusqu'à ce que StoryFlag
    change ou qu'un texte s'ouvre (les 4 côtés sont essayés si rien ne change)."""
    data = read(CHARACTERS, CHARACTER_SIZE * MAX_CHARACTERS)
    found = [n for n in range(MAX_CHARACTERS)
             if struct.unpack_from("<H", data, CHARACTER_SIZE * n + CHARACTER_ID)[0] == person
             and data[CHARACTER_SIZE * n:CHARACTER_SIZE * n + 12] != bytes(12)]
    if not found:
        raise SystemExit(f"personne n° {person} sur cette carte")
    x, y, z = struct.unpack_from("<3i", data, CHARACTER_SIZE * found[0])
    before = read(STORY_FLAG, 4)
    for dx, dz, direction in ((0, 2500, "Up"), (2500, 0, "Left"), (0, -2500, "Down"), (-2500, 0, "Right")):
        goto(x + dx, z + dz, y + 100)
        send(["speed 100", "wait 10", f"press {direction} 4", "press A 4", "wait 90"])
        advance(12, None)
        if read(STORY_FLAG, 4) != before:
            break
    print(f"personnage {found[0]} (n° {person}) : StoryFlag", struct.unpack("<I", read(STORY_FLAG, 4))[0])


def talk(n: int, shot: str | None) -> None:
    _, x, y, z = next(c for c in characters() if c[0] == n)
    goto(x, z + 2500, y)
    send(["speed 100", "press Up 8", "press A 4", "wait 90"] + ([f"shot {shot}"] if shot else []))


def main(argv: list[str]) -> None:
    if not argv:
        raise SystemExit(__doc__)
    command, rest = argv[0], argv[1:]
    if command == "adv":
        advance(int(rest[0]) if rest else 30, rest[1] if len(rest) > 1 else None)
    elif command == "npcs":
        for n, x, y, z in characters():
            print(n, x, y, z)
        return
    elif command == "talkid":
        talk_id(int(rest[0]))
    elif command == "talk":
        talk(int(rest[0]), rest[1] if len(rest) > 1 else None)
    elif command == "exit":
        take_exit(rest[0], int(rest[1]) if len(rest) > 1 else 0)
    elif command == "kickoff":
        kickoff(rest[0] if rest else None)
    elif command == "town":
        town(int(rest[0]), int(rest[1]))
    elif command == "stylet":
        send(["swipe 60 170 200 40 15", "wait 240"])
    elif command == "goal":
        send([f"write {offset:06X} 01 00" for offset in SCORE] + ["wait 200"])
    elif command == "win":
        win(int(rest[0]) if rest else 12)
        return
    elif command == "flag":
        send([f"write {STORY_FLAG:06X} " + " ".join(f"{b:02X}" for b in struct.pack("<I", int(rest[0])))])
    elif command != "state":
        raise SystemExit(__doc__)
    name, x, y, z = where()
    print(f"carte {name} · StoryFlag {story_flag()} · X {x} Y {y} Z {z}")


if __name__ == "__main__":
    main(sys.argv[1:])
