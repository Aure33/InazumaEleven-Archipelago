"""Test du décodeur de mini-cartes (C48), sur un fichier fabriqué (pas de ROM)."""
import struct
import sys
from pathlib import Path

import ndspy.lz10

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts"))

from minimap import decode


def minimap_file() -> bytes:
    palette = struct.pack("<16H", 0, 0x001F, 0x03E0, *([0x7C00] * 13))  # noir, rouge, vert, bleu…
    grid = [0] * 1024
    grid[1] = 1 | 1 << 10  # case (1, 0) : dessin 1, miroir horizontal
    tiles = bytes(32) + bytes([0x21] + [0] * 31)  # dessin 1 : points (0, 0) = couleur 1, (1, 0) = couleur 2
    blocks = [palette, struct.pack("<1024H", *grid), tiles]
    header_size = 4 + 8 * len(blocks) + 4
    offsets, at = [], header_size
    for block in blocks:
        offsets += [at, len(block)]
        at += len(block)
    raw = struct.pack("<I", len(blocks)) + struct.pack(f"<{len(offsets)}I", *offsets) + bytes(4) + b"".join(blocks)
    return ndspy.lz10.compress(raw)


def test_decode_places_tiles_with_mirror() -> None:
    image = decode(minimap_file())
    assert image.size == (256, 256)
    assert image.getpixel((0, 0)) == (0, 0, 0)
    assert image.getpixel((15, 0)) == (255, 0, 0)  # (0, 0) du dessin, retourné : 8 + 7
    assert image.getpixel((14, 0)) == (0, 255, 0)
