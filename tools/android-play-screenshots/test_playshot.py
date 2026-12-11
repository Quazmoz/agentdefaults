import contextlib
import hashlib
import io
import json
import struct
import tempfile
import unittest
import zlib
from pathlib import Path
from types import SimpleNamespace

import playshot


def png(width, height, color=2):
    def chunk(kind, body):
        return struct.pack(">I", len(body)) + kind + body + struct.pack(">I", zlib.crc32(kind + body))
    row = b"\0" + bytes(width * (3 if color == 2 else 4))
    return (b"\x89PNG\r\n\x1a\n" + chunk(b"IHDR", struct.pack(">IIBBBBB", width, height, 8, color, 0, 0, 0))
            + chunk(b"IDAT", zlib.compress(row * height)) + chunk(b"IEND", b""))


class PlayRulesTest(unittest.TestCase):
    def test_rules(self):
        self.assertEqual([], playshot.problems("phone", 1080, 2400, True, 1))
        self.assertTrue(playshot.problems("phone", 1000, 2400, True, 1))  # 2.4:1
        self.assertTrue(playshot.problems("phone", 1080, 2400, False, 1))  # alpha
        self.assertTrue(playshot.problems("phone", 1080, 2400, True, 8_000_001))
        self.assertEqual([], playshot.problems("wear", 454, 454, True, 1))
        self.assertTrue(playshot.problems("wear", 454, 455, True, 1))
        self.assertTrue(playshot.problems("wear", 320, 320, True, 1))
        self.assertTrue(playshot.problems("tablet", 1000, 1600, True, 1))
        self.assertEqual([], playshot.problems("tv", 1920, 1080, True, 1))

    def test_check(self):
        with tempfile.TemporaryDirectory() as out:
            group = Path(out, "de-DE", "wear")
            group.mkdir(parents=True)
            for name, data in (("01-home", png(454, 454)), ("02-list", png(454, 454, color=6))):
                group.joinpath(f"{name}.png").write_bytes(data)
                group.joinpath(f"{name}.json").write_text(json.dumps(
                    {"versionCode": "7", "visual_review": "pending", "sha256": hashlib.sha256(data).hexdigest()}))
            report = io.StringIO()
            with contextlib.redirect_stdout(report):
                self.assertEqual(1, playshot.cmd_check(SimpleNamespace(out=Path(out))))
            self.assertIn("FAIL de-DE/wear 02-list.png: must be a 24-bit RGB PNG", report.getvalue())
            group.joinpath("02-list.png").unlink()
            group.joinpath("02-list.json").unlink()
            with contextlib.redirect_stdout(io.StringIO()):
                self.assertEqual(0, playshot.cmd_check(SimpleNamespace(out=Path(out))))
            group.joinpath("01-home.png").write_bytes(png(454, 454) + b"edited")
            with contextlib.redirect_stdout(io.StringIO()):
                self.assertEqual(1, playshot.cmd_check(SimpleNamespace(out=Path(out))))

    def test_newest_matching_image(self):
        with tempfile.TemporaryDirectory() as root:
            for path in ("android-34/android-wear/arm64-v8a", "android-36.1/android-wear-signed/arm64-v8a",
                         "android-36.1/android-wear-signed/x86_64", "android-37/google_apis/arm64-v8a"):
                Path(root, "system-images", path).mkdir(parents=True)
                Path(root, "system-images", path, "package.xml").touch()
            image = playshot.system_image(Path(root), ("android-wear-signed", "android-wear"))
            self.assertTrue(image.startswith("system-images;android-36.1;android-wear-signed;"))

    def test_tap_match(self):
        found = [("Settings", 1, 2), ("Battery settings", 3, 4), ("Battery", 5, 6)]
        self.assertEqual([("Battery", 5, 6)], playshot.match(found, "battery"))
        self.assertEqual(2, len(playshot.match(found, "sett")))


if __name__ == "__main__":
    unittest.main()
