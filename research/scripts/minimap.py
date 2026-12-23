"""Mini-cartes de l'écran du haut (`data_iz/map2d/<carte>_mn.pac_`), pour le pack PopTracker (issue #22).

    research/.venv/bin/python research/scripts/minimap.py render <dossier> [ROM]  # une image PNG par carte
    research/.venv/bin/python research/scripts/minimap.py calibrate [pas]         # carte en cours, BizHawk de recherche
    research/.venv/bin/python research/scripts/minimap.py pins [ROM] [--check DOSSIER]  # → tools/poptracker_pins.json

Format (C48) : LZ10, puis u32 nombre de blocs (3) et (début, taille) de chaque bloc : palette de 16 couleurs BGR555,
grille de 32 × 32 cases u16 (n° de dessin bits 0-9, miroir horizontal bit 10, vertical bit 11), dessins 8 × 8 en
4 bits par point.

`calibrate` téléporte Mark autour de sa position, repère la flèche rouge sur l'écran du haut et le défilement de la
mini-carte (comparaison avec l'image décodée), puis affiche les couples (position dans le jeu, pixel de l'image).
Réservé aux états de Claude.

`pins` place chaque coffre sur la mini-carte de sa carte (C70) : centre de sa boîte dans le script de carte, passé par
le repère que le script d'arrivée sur la carte donne au jeu (pixel = décalage + position × échelle / 2^24). Écrit des
nombres seulement (pixels, cadre utile de chaque mini-carte), lus par tools/build_poptracker.py ; `--check` dessine
chaque mini-carte avec ses points pour les vérifier à l'œil.
"""
from __future__ import annotations

import json
import struct
import sys
from pathlib import Path

import ndspy.lz10
import ndspy.rom
import numpy as np
from paths import REMOTE_DIR, ROM_FR
from PIL import Image, ImageChops, ImageDraw

TOP_SCREEN = (256, 192)
COMPARED_ROWS = range(26, 160)
"""Lignes de l'écran du haut comparées à la mini-carte : sous le nom du lieu, au-dessus du bandeau « Objectif »."""


def decode(data: bytes) -> Image.Image:
    raw = ndspy.lz10.decompress(data)
    count = struct.unpack_from("<I", raw, 0)[0]
    (palette_at, palette_size), (grid_at, grid_size), (tiles_at, _) = (struct.unpack_from("<2I", raw, 4 + 8 * i)
                                                                         for i in range(count))
    colours = [struct.unpack_from("<H", raw, palette_at + 2 * i)[0] for i in range(palette_size // 2)]
    rgb = [((c & 31) * 255 // 31, (c >> 5 & 31) * 255 // 31, (c >> 10 & 31) * 255 // 31) for c in colours]
    side = int((grid_size // 2) ** 0.5)
    image = Image.new("RGB", (side * 8, side * 8))
    pixels = image.load()
    for cell in range(grid_size // 2):
        entry = struct.unpack_from("<H", raw, grid_at + 2 * cell)[0]
        tile, mirror_x, mirror_y = entry & 0x3FF, entry >> 10 & 1, entry >> 11 & 1
        left, top = (cell % side) * 8, (cell // side) * 8
        for y in range(8):
            for x in range(8):
                byte = raw[tiles_at + tile * 32 + y * 4 + x // 2]
                pixels[left + (7 - x if mirror_x else x), top + (7 - y if mirror_y else y)] = \
                    rgb[byte >> 4 if x & 1 else byte & 15]
    return image


def minimaps(rom: ndspy.rom.NintendoDSRom) -> dict[str, Image.Image]:
    """Toutes les mini-cartes, par code de carte (la version de la langue de la ROM remplace la commune)."""
    found = {}
    languages = [f"data_iz/map2d/{name}" for name, _ in rom.filenames["data_iz/map2d"].folders]  # fr, en ou sp
    for folder in ("data_iz/map2d", *languages):
        for name in rom.filenames[folder].files:
            if name.endswith("_mn.pac_"):
                found[name[:-len("_mn.pac_")]] = decode(rom.getFileByName(f"{folder}/{name}"))
    return found


def arrow(screen: Image.Image) -> tuple[float, float] | None:
    """Centre de la flèche rouge de Mark sur l'écran du haut."""
    top = np.asarray(screen.convert("RGB"))[:TOP_SCREEN[1]].astype(int)
    red = (top[:, :, 0] > 200) & (top[:, :, 1] < 90) & (top[:, :, 2] < 90)
    ys, xs = np.nonzero(red)
    if len(xs) < 10:
        return None
    return (xs.min() + xs.max()) / 2, (ys.min() + ys.max()) / 2


def scroll(screen: Image.Image, minimap: Image.Image) -> tuple[int, int]:
    """Défilement (dx, dy) de la mini-carte à l'écran : celui où l'écran ressemble le plus à l'image."""
    top = np.asarray(screen.convert("RGB"))[COMPARED_ROWS.start:COMPARED_ROWS.stop].astype(int)
    full = np.asarray(minimap).astype(int)
    best, found = None, (0, 0)
    for dy in range(full.shape[0] - TOP_SCREEN[1] + 1):
        for dx in range(full.shape[1] - TOP_SCREEN[0] + 1):
            part = full[dy + COMPARED_ROWS.start:dy + COMPARED_ROWS.stop, dx:dx + TOP_SCREEN[0]]
            score = (np.abs(part - top).sum(axis=2) < 24).sum()
            if best is None or score > best:
                best, found = score, (dx, dy)
    return found


def calibrate(step: int) -> None:
    from remote import send
    from where import goto, where
    rom = ndspy.rom.NintendoDSRom(ROM_FR.read_bytes())
    name, x0, y0, z0 = where()
    minimap = minimaps(rom)[name]
    for dx, dz in ((0, 0), (step, 0), (-step, 0), (0, step), (0, -step)):
        goto(x0 + dx, z0 + dz, y0)
        send(["wait 10", "shot calibrate"])
        _, x, _, z = where()
        screen = Image.open(REMOTE_DIR / "calibrate.png")
        point = arrow(screen)
        if point is None:
            print(f"{name} {x} {z} : pas de flèche")
            continue
        sx, sy = scroll(screen, minimap)
        print(f"{name} {x} {z} -> {point[0] + sx:.1f} {point[1] + sy:.1f} (défilement {sx} {sy})")
    goto(x0, z0, y0)


PINS = Path(__file__).resolve().parents[2] / "tools/poptracker_pins.json"
SHARED_MINIMAPS = {"mr02b13": 83000450}
"""Cartes sans mini-carte à elles : script d'arrivée qui en pose une autre. Le haut de la tour montre celle de la tour
(mr02b02) avec un autre repère (script « 鉄塔上 »)."""


def content_box(image: Image.Image) -> tuple[int, int, int, int]:
    """Cadre utile d'une mini-carte : sans la bordure unie (couleur du coin haut gauche)."""
    rgb = image.convert("RGB")
    border = Image.new("RGB", rgb.size, rgb.getpixel((0, 0)))
    return ImageChops.difference(rgb, border).getbbox() or (0, 0, *rgb.size)


def pins(rom_path: Path, check: Path | None) -> None:
    from extract_rom_data import read_chest_positions, read_minimap_frames
    from ssd import read_pack
    rom = ndspy.rom.NintendoDSRom(rom_path.read_bytes())
    images = minimaps(rom)
    get = rom.getFileByName
    frames = read_minimap_frames(read_pack(get("data_iz/script/eve.pkh"), get("data_iz/script/eve.pkb")),
                                 read_pack(get("data_iz/script/fr/evet.pkh"), get("data_iz/script/fr/evet.pkb")))
    by_minimap: dict[str, tuple] = {}
    for number in sorted(frames):  # 1er script d'une mini-carte = la carte elle-même (les suivants : variantes)
        by_minimap.setdefault(frames[number][0], frames[number])
    maps, chests = {}, {}
    for number, places in sorted(read_chest_positions(rom).items()):
        for map_code, (x, z) in sorted(places.items()):
            frame = frames[SHARED_MINIMAPS[map_code]] if map_code in SHARED_MINIMAPS else by_minimap.get(map_code)
            if frame is None or frame[0] not in images:
                print(f"coffre {number} ({map_code}) : pas de mini-carte")
                continue
            minimap, ox, oz, sx, sz = frame
            maps[map_code] = {"minimap": minimap, "crop": list(content_box(images[minimap]))}
            chests.setdefault(str(number), {})[map_code] = [round(ox + x * sx / 2 ** 24, 1),
                                                             round(oz + z * sz / 2 ** 24, 1)]
    PINS.write_text(json.dumps({"maps": dict(sorted(maps.items())), "chests": chests}, indent=1) + "\n",
                    encoding="utf-8")
    print(f"{PINS} : {len(chests)} coffres sur {len(maps)} cartes")
    if check:
        check.mkdir(parents=True, exist_ok=True)
        for map_code, info in maps.items():
            image = images[info["minimap"]].convert("RGB").resize((512, 512), Image.NEAREST)
            draw = ImageDraw.Draw(image)
            draw.rectangle([2 * v for v in info["crop"]], outline=(0, 120, 255))
            for number, places in chests.items():
                if map_code in places:
                    px, py = (2 * v for v in places[map_code])
                    draw.ellipse((px - 7, py - 7, px + 7, py + 7), outline=(255, 0, 0), width=3)
                    draw.text((px + 9, py - 7), number, fill=(255, 0, 0))
            image.save(check / f"{map_code}.png")


def main(argv: list[str]) -> None:
    if argv[:1] == ["render"] and len(argv) in (2, 3):
        out = Path(argv[1])
        out.mkdir(parents=True, exist_ok=True)
        rom = Path(argv[2]) if len(argv) == 3 else ROM_FR
        found = minimaps(ndspy.rom.NintendoDSRom(rom.read_bytes()))
        for name, image in found.items():
            image.save(out / f"{name}.png")
        print(f"{len(found)} mini-cartes dans {out}")
    elif argv[:1] == ["pins"]:
        rest = argv[1:]
        check = Path(rest.pop(rest.index("--check") + 1)) if "--check" in rest else None
        rest = [a for a in rest if a != "--check"]
        pins(Path(rest[0]) if rest else ROM_FR, check)
    elif argv[:1] == ["calibrate"]:
        calibrate(int(argv[1]) if len(argv) > 1 else 8000)
    else:
        print(__doc__)


if __name__ == "__main__":
    main(sys.argv[1:])
