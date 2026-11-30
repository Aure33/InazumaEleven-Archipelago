"""Stylet par la souris : appuie dans la fenêtre de BizHawk à un point de l'écran du BAS (coordonnées DS 0–255, 0–191).

    python3 research/scripts/touch.py tap 243 20            # toucher 0,3 s (ex. icône du sac : ouvre le menu)
    python3 research/scripts/touch.py hold 128 30 1500      # maintenir 1,5 s (sur le terrain : marcher vers ce point)
    python3 research/scripts/touch.py drag 40 100 200 100 600

Sur le terrain, on marche en **glissant depuis le personnage** (vers le centre de l'écran du bas, environ (128, 85))
dans la direction voulue : `drag 128 85 128 20 1500` = monter 1,5 s. Un simple appui maintenu loin du personnage ne
le fait pas toujours bouger. A = parler / ouvrir une porte face à elle.

**Plus utilisé (D29)** : depuis le 2026-11-30, les ordres « touch » / « swipe » de la télécommande marchent dans le
BizHawk de recherche (la souris y écrasait la position, C37). Ce script reste pour mémoire : il prend la souris de
Windows ; il ne clique que si BizHawk est au premier plan et le laisse devant (wintouch.ps1 -Restore pour rendre la
fenêtre). Seulement quand l'utilisateur a dit qu'il n'est pas sur le PC (D27).
Repères mesurés le 2026-11-27 (BizHawk 2.11.1, zoom 2, écrans l'un sous l'autre) : zone client 512 × 813, barre de
menu de 21 pixels, écran du haut puis écran du bas (384 pixels chacun). À revoir si la fenêtre change de taille.
Revérifié sur le nouveau PC le 2026-11-28 (même config.ini, écran à 100 %). Un appui de 120 ms n'a pas suffi sur l'écran
titre : 300 ms par défaut.
"""
from __future__ import annotations

import subprocess
import sys
from pathlib import Path

SCALE = 2
MENU_BAR = 21
BOTTOM_SCREEN = MENU_BAR + 192 * SCALE
SCRIPT = Path(__file__).with_name("wintouch.ps1")


def client(x: int, y: int) -> tuple[int, int]:
    return x * SCALE + SCALE // 2, BOTTOM_SCREEN + y * SCALE + SCALE // 2


def press(x: int, y: int, ms: int, x2: int | None = None, y2: int | None = None) -> str:
    cx, cy = client(x, y)
    args = ["-X", str(cx), "-Y", str(cy), "-Ms", str(ms)]
    if x2 is not None and y2 is not None:
        cx2, cy2 = client(x2, y2)
        args += ["-X2", str(cx2), "-Y2", str(cy2)]
    script = subprocess.run(["wslpath", "-w", str(SCRIPT)], capture_output=True, text=True, check=True).stdout.strip()
    result = subprocess.run(["powershell.exe", "-NoProfile", "-ExecutionPolicy", "Bypass", "-File", script, *args],
                            check=False, capture_output=True, text=True, timeout=60)
    return (result.stdout + result.stderr).strip()


def main(argv: list[str]) -> None:
    if not argv or argv[0] not in ("tap", "hold", "drag"):
        raise SystemExit(__doc__)
    numbers = [int(value) for value in argv[1:]]
    if argv[0] == "tap":
        print(press(numbers[0], numbers[1], numbers[2] if len(numbers) > 2 else 300))
    elif argv[0] == "hold":
        print(press(numbers[0], numbers[1], numbers[2] if len(numbers) > 2 else 1000))
    else:
        print(press(numbers[0], numbers[1], numbers[4] if len(numbers) > 4 else 500, numbers[2], numbers[3]))


if __name__ == "__main__":
    main(sys.argv[1:])
