import contextlib
import hashlib
import io
import json
import tempfile
import unittest
from pathlib import Path

import fillgaps


def run(*argv):
    out = io.StringIO()
    with contextlib.redirect_stdout(out):
        code = fillgaps.main([str(a) for a in argv])
    return code, out.getvalue()


def shot(folder, name, locale, section, data=b"png", tile=False, sidecar=True):
    folder.mkdir(parents=True, exist_ok=True)
    (folder / f"{name}.png").write_bytes(data)
    if sidecar:
        (folder / f"{name}.json").write_text(json.dumps({
            "locale": locale, "section": section, "tile": tile, "sha256": hashlib.sha256(data).hexdigest()}))


class FillGapsTest(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        root = Path(self.tmp.name)
        self.repo, self.work, self.stage = root / "App", root / "work/App", root / "work/App/stage"
        self.repo.mkdir()

    def tearDown(self):
        self.tmp.cleanup()

    def wear_set(self, *locales, names=("01-home", "02-list", "03-tile")):
        for locale in locales:
            for name in names:
                shot(self.repo / f"play-store/screenshots/{locale}/wear", name, locale, "wear", tile=name == "03-tile")

    def test_only_missing_languages_are_planned_and_placed_in_the_sets_own_folder(self):
        self.wear_set("en-US", "de-DE")
        self.wear_set("fr-FR", names=("01-home",))
        (self.repo / "play-store/screenshots/en-US/wear/raw").mkdir()  # not a set
        code, out = run("plan", "--repo", self.repo, "--section", "wear", "--work", self.work,
                        "--locales", "en-US", "de-DE", "fr-FR", "ru-RU")
        self.assertEqual(0, code, out)
        self.assertIn("PASS folder wear play-store/screenshots/{locale}/wear", out)
        self.assertIn("COMPLETE de-DE/wear", out)
        self.assertIn("PARTIAL fr-FR/wear lacks 02-list 03-tile", out)
        self.assertIn("MISSING ru-RU/wear", out)
        plan = json.loads((self.work / "wear-plan.json").read_text())
        self.assertEqual({"wear": {"locales": ["ru-RU"], "screens": ["01-home", "02-list", "03-tile"],
                                   "tile": "03-tile"}}, plan)

        for name in ("01-home", "02-list", "03-tile"):
            shot(self.stage / "ru-RU/wear", name, "ru-RU", "wear")
        code, out = run("place", self.work / "wear-place.json", "--stage", self.stage)
        self.assertEqual(0, code, out)
        target = self.repo / "play-store/screenshots/ru-RU/wear"
        self.assertEqual(["01-home.json", "01-home.png", "02-list.json", "02-list.png", "03-tile.json", "03-tile.png"],
                         sorted(p.name for p in target.iterdir()))
        listed = (self.work / "placed.txt").read_text().split()
        self.assertEqual(6, len(listed))
        self.assertTrue(all(p.startswith("play-store/screenshots/ru-RU/wear/") for p in listed))

        code, out = run("place", self.work / "wear-place.json", "--stage", self.stage)
        self.assertEqual(1, code)
        self.assertIn("already has screenshots; left alone", out)
        code, out = run("place", self.work / "wear-place.json", "--stage", self.stage, "--locales", "de-DE")
        self.assertIn("FAIL de-DE not missing", out)

    def test_section_first_layout_keeps_the_reference_file_names(self):
        for name in ("01_home", "02_list"):
            shot(self.repo / "play-store/screenshots/phone/en-US", name, "en-US", "phone", sidecar=False)
        code, out = run("plan", "--repo", self.repo, "--section", "phone", "--work", self.work,
                        "--locales", "en-US", "de-DE")
        self.assertEqual(0, code, out)
        self.assertIn("PASS screens 01-home 02-list", out)
        for name in ("01-home", "02-list"):
            shot(self.stage / "de-DE/phone", name, "de-DE", "phone")
        code, out = run("place", self.work / "phone-place.json", "--stage", self.stage)
        self.assertEqual(0, code, out)
        self.assertEqual(["01_home.png", "02_list.png"],
                         sorted(p.name for p in (self.repo / "play-store/screenshots/phone/de-DE").iterdir()))

    def test_a_changed_or_mislabelled_staged_image_is_not_placed(self):
        self.wear_set("en-US")
        run("plan", "--repo", self.repo, "--section", "wear", "--work", self.work, "--locales", "en-US", "ja-JP")
        for name in ("01-home", "02-list", "03-tile"):
            shot(self.stage / "ja-JP/wear", name, "ja-JP", "wear")
        (self.stage / "ja-JP/wear/02-list.png").write_bytes(b"edited")
        code, out = run("place", self.work / "wear-place.json", "--stage", self.stage)
        self.assertEqual(1, code)
        self.assertIn("does not match its .json", out)
        self.assertFalse((self.repo / "play-store/screenshots/ja-JP").exists())

    def test_unclear_folders_go_to_the_operator(self):
        for locale in ("en-US", "de-DE"):
            shot(self.repo / f"a/{locale}/wear", "01-home", locale, "wear")
            shot(self.repo / f"b/wear/{locale}", "01-home", locale, "wear")
        code, out = run("plan", "--repo", self.repo, "--section", "wear", "--work", self.work)
        self.assertEqual(1, code)
        self.assertIn("REVIEW wear sets with 2 languages each", out)
        code, out = run("plan", "--repo", self.repo, "--section", "wear", "--work", self.work,
                        "--folder", "b/wear/{locale}", "--locales", "en-US", "de-DE", "it-IT")
        self.assertIn("MISSING it-IT/wear", out)
        code, out = run("plan", "--repo", self.repo, "--section", "wear", "--work", self.work,
                        "--folder", "../{locale}/wear")
        self.assertIn("FAIL --folder must be a path inside the repository", out)

        shot(self.repo / "c/1.2.5-31/en-US/wear", "01-home", "en-US", "wear")
        shot(self.repo / "c/1.2.5-31/de-DE/wear", "01-home", "de-DE", "wear")
        shot(self.repo / "c/1.2.5-31/fr-FR/wear", "01-home", "fr-FR", "wear")
        code, out = run("plan", "--repo", self.repo, "--section", "wear", "--work", self.work)
        self.assertIn("REVIEW c/1.2.5-31/{locale}/wear is a versioned folder", out)

    def test_a_set_that_names_no_section_goes_to_the_operator(self):
        shot(self.repo / "play-store/screenshots/localized/en-US", "01-home", "en-US", "wear")
        code, out = run("plan", "--repo", self.repo, "--section", "wear", "--work", self.work)
        self.assertEqual(1, code)
        self.assertIn("names no section", out)

    def test_translations_of_the_detected_module_count_as_required(self):
        self.wear_set("en-US")
        module = self.repo / "watch"
        (module / "src/main").mkdir(parents=True)
        (module / "build.gradle.kts").write_text("plugins { alias(libs.plugins.android.application) }")
        (module / "src/main/AndroidManifest.xml").write_text('<uses-feature android:name="android.hardware.type.watch"/>')
        for folder in ("values", "values-de", "values-pt", "values-night"):
            (module / f"src/main/res/{folder}").mkdir(parents=True)
            (module / f"src/main/res/{folder}/strings.xml").write_text("<resources/>")
        code, out = run("plan", "--repo", self.repo, "--section", "wear", "--work", self.work)
        self.assertEqual(0, code, out)
        self.assertIn("PASS module watch", out)
        self.assertIn("REVIEW", out)  # values-pt: pt-BR or pt-PT
        self.assertIn("MISSING de-DE/wear", out)
        self.assertNotIn("pt-", out.split("PASS languages")[1])


if __name__ == "__main__":
    unittest.main()
