"""Tests de la lecture des scripts SSD et des objets clés, sur des octets fabriqués (pas de ROM)."""
import struct
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts"))

from extract_rom_data import item_operations, locked_doors
from ssd import parse, records


def instruction(number: int, opcode: int, args: list[tuple[int, int]]) -> bytes:
    """args = [(type, valeur)…]"""
    types_size = (len(args) + 7) // 8 * 4
    types = bytearray(types_size)
    for k, (kind, _) in enumerate(args):
        types[k // 2] |= kind << (4 * (k % 2))
    body = bytes(types) + b"".join(struct.pack("<i", value) for _, value in args)
    return struct.pack("<HHHBB", number, 8 + len(body), opcode, len(args), 1) + body


def ssd(*instructions: bytes, tail: bytes = b"") -> bytes:
    code = b"".join(instructions)
    header = b"SSD\0" + struct.pack("<HHIIII", 1, 3, 0x20 + len(code) + len(tail), 0, len(code), 0) + bytes(8)
    return header + code + tail


def test_parse_reads_types_and_arguments() -> None:
    code, end = parse(ssd(instruction(1, 0x404B, [(1, 81)]), instruction(2, 0x6002, [(1, 0), (4, 1)])))
    assert [(i.number, i.opcode, i.types, i.args) for i in code] == [
        (1, 0x404B, (1,), (81,)), (2, 0x6002, (1, 4), (0, 1))]
    assert end == 0x20 + 16 + 20


def test_item_operations_direct_and_through_a_local_function() -> None:
    code, _ = parse(ssd(
        instruction(1, 0x3001, [(1, 21), (1, 0x2014), (1, 40), (1, 41)]),  # fonction 0x2014(40, 41)
        instruction(2, 0x404B, [(5, 40)]),  # donne son 1er paramètre
        instruction(3, 0x3001, [(1, 1), (1, 0x2000)]),
        instruction(4, 0x2014, [(1, 67), (1, 0)]),  # appel : donne la clé 67
        instruction(5, 0x409D, [(1, 90)]),
        instruction(6, 0x40A5, [(1, 84), (1, 1)]),
    ))
    assert item_operations(code) == [("donne", 67), ("vérifie", 90), ("retire", 84)]


def test_locked_door_and_its_destination_text() -> None:
    door_args = [(1, 6), (1, 9), (1, 8), (1, 0), (3, 11)] + [(1, 0)] * 17 + [(1, 71)]
    tail = struct.pack("<HHI", 1, 7, 20) + b"mr01i15\0".ljust(12, b"\0")
    data = ssd(instruction(1, 0x4021, door_args), tail=tail)
    code, end = parse(data)
    assert records(data, end) == {1: [b"mr01i15"]}
    assert locked_doors(code, records(data, end)) == [(1, 71, "mr01i15")]


def test_map_exits_and_areas() -> None:
    from extract_rom_data import assign_areas, map_exits

    exit_args = [(1, 8), (3, 3)]
    tail = (struct.pack("<HHI", 1, 12, 20) + b"mr02b07\0".ljust(12, b"\0")
            + struct.pack("<HHI", 2, 12, 20) + b"mr04i01\0".ljust(12, b"\0"))
    data = ssd(instruction(1, 0x4027, exit_args), instruction(2, 0x4027, exit_args), tail=tail)
    code, end = parse(data)
    assert map_exits(code, records(data, end), "mr04b01") == {"mr02b07": 0, "mr04i01": 0}
    graph = {"mr02b07": {"mr04b01": 0}, "mr04b01": {"mr02b07": 0, "mr04i01": 0}, "mr04i01": {"mr04b01": 0}}
    assert assign_areas(graph, {"mr02b07": "駅前"}) == {
        "mr02b07": "Gare", "mr04b01": "Gare (déduit des liens)", "mr04i01": "Gare (déduit des liens)"}
