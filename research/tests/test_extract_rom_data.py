"""Tests des lecteurs de tables, sur des octets fabriqués (pas de ROM)."""
import struct
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts"))

from extract_rom_data import read_milestones, read_treasure


def treasure_table(entries: dict[int, list[tuple[int, int]]], count: int = 8) -> bytes:
    data = bytearray(struct.pack("<I", count) + bytes(12) + bytes(16 * count))
    for index, pairs in entries.items():
        for k, (item, quantity) in enumerate(pairs):
            struct.pack_into("<HH", data, 16 + index * 16 + 4 * k, item, quantity)
    return bytes(data)


def test_chest_number_is_entry_plus_one() -> None:
    data = treasure_table({0: [(1, 1)], 4: [(513, 900)]})
    assert read_treasure(data) == {1: [(1, 1)], 5: [(513, 900)]}


def test_unused_entries_are_skipped_and_four_pairs_read() -> None:
    data = treasure_table({1: [(0, 1)], 2: [(9, 1), (11, 2)]})
    assert read_treasure(data) == {3: [(9, 1), (11, 2)]}


def test_milestones_titles_and_objectives() -> None:
    title = b"Victoire sur Wild!"  # 18 octets : longueur déjà paire
    recruit = b"Erik Eagle a rejoint le club!\x00"  # 29 + 1 octet nul = 30
    body = (b"\xe6\x00\x00\x08"
            + struct.pack("<HHH", 2, 130, len(title)) + title
            + struct.pack("<HHH", 0, 1091, len(recruit)) + recruit)
    objectives = b"\x01\x1bIl faut %s points d'amiti\xba." + bytes([130, 6]) + b"Gagner" + b"\x00\x00"
    titles, found = read_milestones(body + objectives)
    assert titles == [(2, 130, "Victoire sur Wild!"), (0, 1091, "Erik Eagle a rejoint le club!")]
    assert found == [(1, "Il faut %s points d'amitié."), (130, "Gagner")]


def test_command_names_use_32_byte_text_slots() -> None:
    from extract_rom_data import read_command_names

    commands = bytearray(28 * 3)
    struct.pack_into("<HH", commands, 28 * 2 + 20, 4, 5)  # fiche 2 : nom en case 4, description en case 5
    text = bytearray(32 * 6)
    text[4 * 32:4 * 32 + 14] = b"Tornade de feu"
    assert read_command_names(bytes(commands), bytes(text)) == {2: "Tornade de feu"}
