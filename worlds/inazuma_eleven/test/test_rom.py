import os
import tempfile
import unittest
import zipfile

from worlds.Files import AutoPatchRegister

from .. import ram
from ..client import InazumaElevenClient
from ..rom import PATCH_FILE_ENDING, InazumaElevenProcedurePatch, check_header
from . import InazumaElevenTestBase


def header(game_code: bytes = b"YEEP", revision: int = 0) -> bytearray:
    rom = bytearray(0x200)
    rom[:len(ram.TITLE)] = ram.TITLE
    rom[0x0C:0x10] = game_code
    rom[0x10:0x12] = ram.MAKER
    rom[ram.REVISION_OFFSET] = revision
    return rom


class TestRomCheck(unittest.TestCase):
    def test_the_english_release_passes(self) -> None:
        check_header(bytes(header(b"YEEP")))

    def test_the_french_release_passes(self) -> None:
        check_header(bytes(header(b"YEEF")))

    def test_the_spanish_release_passes(self) -> None:
        check_header(bytes(header(b"YEES")))

    def test_another_revision_is_refused(self) -> None:
        with self.assertRaises(ValueError):
            check_header(bytes(header(revision=1)))

    def test_another_release_is_refused(self) -> None:
        with self.assertRaises(ValueError):
            check_header(bytes(header(b"YEEJ")))

    def test_another_game_is_refused(self) -> None:
        rom = header()
        rom[:4] = b"DB K"
        with self.assertRaises(ValueError):
            check_header(bytes(rom))


class TestPatchFile(unittest.TestCase):
    def test_the_patch_file_opens_with_our_handler(self) -> None:
        self.assertIs(InazumaElevenProcedurePatch,
                      AutoPatchRegister.get_handler(f"AP_1_P1_Mark{PATCH_FILE_ENDING}"))

    def test_the_patch_changes_nothing(self) -> None:
        self.assertEqual([], InazumaElevenProcedurePatch.procedure)

    def test_the_bizhawk_client_opens_the_patch_file(self) -> None:
        from worlds._bizhawk.client import component
        self.assertEqual(PATCH_FILE_ENDING, InazumaElevenClient.patch_suffix)
        self.assertTrue(component.file_identifier(f"AP_1_P1_Mark{PATCH_FILE_ENDING}"))


class TestGenerationWritesThePatch(InazumaElevenTestBase):
    def test_one_patch_file_per_slot(self) -> None:
        with tempfile.TemporaryDirectory() as directory:
            self.world.generate_output(directory)
            files = os.listdir(directory)
            self.assertEqual(1, len(files))
            self.assertTrue(files[0].endswith(PATCH_FILE_ENDING))
            with zipfile.ZipFile(os.path.join(directory, files[0])) as patch:
                self.assertIn("archipelago.json", patch.namelist())
