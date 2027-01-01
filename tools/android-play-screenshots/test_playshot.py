import contextlib
import hashlib
import io
import json
import struct
import tempfile
import threading
import unittest
import zlib
from pathlib import Path
from types import SimpleNamespace
from unittest import mock

import playshot

AAPT2 = '''Package name=com.example
    resource 0x7f0e0027 string/action_hold_reading
      () "Hold reading"
      (fr) "Figer la mesure"
      (pt-rBR) "Fixar leitura"
      (b+es+419) "Fijar lectura"
    resource 0x7f0e0028 string/quote
      () "Say \\"hi\\""
    resource 0x7f0f0001 plurals/ignored
      () "Hold reading"
'''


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
            def add(locale, name, data):
                group = Path(out, locale, "wear")
                group.mkdir(parents=True, exist_ok=True)
                group.joinpath(f"{name}.png").write_bytes(data)
                group.joinpath(f"{name}.json").write_text(json.dumps(
                    {"versionCode": "7", "visual_review": "pending", "sha256": hashlib.sha256(data).hexdigest()}))

            add("de-DE", "01-home", png(454, 454))
            add("de-DE", "02-list", png(454, 454, color=6))
            report = io.StringIO()
            with contextlib.redirect_stdout(report):
                self.assertEqual(1, playshot.cmd_check(SimpleNamespace(out=Path(out))))
            self.assertIn("FAIL de-DE/wear 02-list.png: must be a 24-bit RGB PNG", report.getvalue())
            Path(out, "de-DE/wear/02-list.png").unlink()
            Path(out, "de-DE/wear/02-list.json").unlink()
            add("fr-FR", "01-home", png(454, 454))
            add("fr-FR", "02-list", png(454, 454))
            Path(out, "fr-FR/wear/fr-FR").mkdir()
            report = io.StringIO()
            with contextlib.redirect_stdout(report):
                self.assertEqual(0, playshot.cmd_check(SimpleNamespace(out=Path(out))))
            self.assertIn("WARN de-DE/wear is missing 02-list", report.getvalue())
            self.assertIn("WARN fr-FR/wear has fr-FR", report.getvalue())
            Path(out, "de-DE/wear/01-home.png").write_bytes(png(454, 454) + b"edited")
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


class CoverageTest(unittest.TestCase):
    def setUp(self):
        temporary = tempfile.TemporaryDirectory()
        self.addCleanup(temporary.cleanup)
        self.root = Path(temporary.name)
        self.screens = ["01-home", "02-tile", "03-recent", "04-checklist", "05-folders", "06-formatted",
                        "07-quick-access", "08-saved-timestamp"]
        self.plan = self.root / "capture-plan.json"
        self.plan.write_text(json.dumps({"wear": {"locales": ["en-US", "fr-FR", "ko-KR"],
                                                 "screens": self.screens, "tile": "02-tile"}}))

    def add(self, folder_locale, name, **metadata):
        group = self.root / folder_locale / "wear"
        group.mkdir(parents=True, exist_ok=True)
        data = png(454, 454)
        (group / f"{name}.png").write_bytes(data)
        (group / f"{name}.json").write_text(json.dumps({
            "locale": folder_locale, "section": "wear", "package": "com.example", "versionCode": "322",
            "tile": name == "02-tile", "sha256": hashlib.sha256(data).hexdigest(),
            "visual_review": "pending", **metadata,
        }))

    def check(self, plan=True):
        report = io.StringIO()
        with contextlib.redirect_stdout(report):
            code = playshot.cmd_check(SimpleNamespace(out=self.root, plan=self.plan if plan else None))
        return code, report.getvalue()

    def test_identical_partial_sets_and_absent_locale_fail_coverage(self):
        for locale in ("en-US", "fr-FR"):
            for name in self.screens[:2]:
                self.add(locale, name)
        code, report = self.check(plan=False)
        self.assertEqual(0, code)
        self.assertIn("WARN format-only check", report)
        code, report = self.check()
        self.assertEqual(1, code)
        self.assertIn("FAIL fr-FR/wear missing 03-recent", report)
        self.assertIn("FAIL ko-KR/wear missing 01-home, 02-tile", report)
        self.assertNotIn("PASS coverage", report)

    def test_complete_matrix_passes_then_extra_wrong_locale_tile_and_build_fail(self):
        for locale in ("en-US", "fr-FR", "ko-KR"):
            for name in self.screens:
                self.add(locale, name)
        self.add("unplanned", "01-home")  # unrelated folders are outside this plan
        code, report = self.check()
        self.assertEqual(0, code)
        self.assertIn("PASS coverage 3 planned locale/section sets, 24 screenshots", report)
        self.add("fr-FR", "01-home", locale="en-US")
        self.add("fr-FR", "02-tile", tile=False)
        self.add("en-US", "09-extra")
        (self.root / "ko-KR/wear/09-orphan.json").write_text("{}")
        (self.root / "en-US/wear/03-recent.json").write_text("[]")
        for name in self.screens:
            self.add("ko-KR", name, versionCode="321")
        code, report = self.check()
        self.assertEqual(1, code)
        for detail in ("unplanned 09-extra", "locale or section does not match", "planned Tile must be captured",
                       "mixes app builds", "09-orphan.json has no PNG", "invalid capture metadata"):
            self.assertIn(detail, report)

    def test_replay_rejects_short_flow_before_touching_emulator(self):
        path = self.root / "wear.flow"
        path.write_text("section wear\npackage com.example\nshot 01-home\n"
                        "tileshot 02-tile com.example.Tile\n")
        args = SimpleNamespace(out=self.root, plan=self.plan, flows=[path], targets=["wear"], locales=["fr-FR"])
        with mock.patch.object(playshot, "require") as require:
            with self.assertRaisesRegex(ValueError, "missing 03-recent"):
                playshot.cmd_run(args)
            require.assert_not_called()

    def test_saving_short_flow_preserves_existing_file(self):
        path = self.root / "wear.flow"
        path.write_text("previous flow")
        recorded = {"section": "wear", "locale": "en-US", "apk": None, "package": "com.example",
                    "steps": ["shot 01-home", "tileshot 02-tile com.example.Tile"]}
        with mock.patch.object(playshot, "device", return_value=(None, "emulator-5574")), \
                mock.patch.object(playshot, "recorded", return_value=recorded):
            with self.assertRaisesRegex(ValueError, "missing 03-recent"):
                playshot.cmd_flow(SimpleNamespace(target="wear", save=path, plan=self.plan))
        self.assertEqual("previous flow", path.read_text())

    def test_complete_flow_can_replay_a_requested_subset(self):
        path = self.root / "wear.flow"
        lines = ["tileshot 02-tile com.example.Tile" if name == "02-tile" else f"shot {name}"
                 for name in self.screens]
        path.write_text("section wear\npackage com.example\n" + "\n".join(lines))
        args = SimpleNamespace(out=self.root, plan=self.plan, flows=[path], targets=["wear"],
                               locales=["fr-FR"], theme="light", replace=False)
        report = io.StringIO()
        with mock.patch.object(playshot, "require"), mock.patch.object(playshot, "budget"), \
                mock.patch.object(playshot, "device", return_value=(None, "emulator-5574")), \
                mock.patch.object(playshot, "prepare") as prepare, mock.patch.object(playshot, "step") as step, \
                contextlib.redirect_stdout(report):
            self.assertEqual(0, playshot.cmd_run(args))
        prepare.assert_called_once_with(None, "wear", "com.example", "fr-FR", "light")
        self.assertEqual(lines, [call.args[1] for call in step.call_args_list])
        self.assertIn("PASS run wear.flow: 1 of 1 locales finished", report.getvalue())

    def test_dead_emulator_leaves_its_locales_to_the_others(self):
        path = self.root / "wear.flow"
        path.write_text("section wear\npackage com.example\n" + "\n".join(
            "tileshot 02-tile com.example.Tile" if name == "02-tile" else f"shot {name}" for name in self.screens))
        args = SimpleNamespace(out=self.root, plan=self.plan, flows=[path], targets=["wear", "wear-2"],
                               locales=["en-US", "fr-FR", "ko-KR"], theme="light", replace=False)
        died = threading.Event()

        def prepare(adb, *_):
            if adb == "wear-2":
                died.set()
                raise ValueError("device offline")
            died.wait(5)  # the healthy emulator is still busy when the other one dies

        report = io.StringIO()
        with mock.patch.object(playshot, "require"), mock.patch.object(playshot, "budget"), \
                mock.patch.object(playshot, "device", side_effect=lambda target: (target, target)), \
                mock.patch.object(playshot, "attached", return_value={"wear": "device", "wear-2": "offline"}), \
                mock.patch.object(playshot, "prepare", side_effect=prepare), mock.patch.object(playshot, "step"), \
                contextlib.redirect_stdout(report):
            self.assertEqual(0, playshot.cmd_run(args), report.getvalue())
        self.assertIn("3 of 3 locales finished", report.getvalue())

    def test_invalid_tile_and_unplanned_replay_locale_fail(self):
        flow = {"path": "wear.flow", "section": "wear",
                "steps": [(i, f"shot {name}") for i, name in enumerate(self.screens)]}
        with self.assertRaisesRegex(ValueError, "02-tile must use tileshot; unplanned locales de-DE"):
            playshot.check_flow(flow, playshot.read_plan(self.plan), ["de-DE"])
        changed = playshot.read_plan(self.plan)
        changed["wear"]["screens"][-1] = "01-duplicated-order"
        self.plan.write_text(json.dumps(changed))
        with self.assertRaisesRegex(ValueError, "different two-digit prefix"):
            playshot.read_plan(self.plan)
        self.plan.write_text('{"wear": {}, "wear": {}}')
        with self.assertRaisesRegex(ValueError, "duplicate field"):
            playshot.read_plan(self.plan)


class NavigationTest(unittest.TestCase):
    def test_choose(self):
        found = [("Settings", 1, 2), ("Battery settings", 3, 4), ("Battery", 5, 6)]
        self.assertEqual(("Battery", 5, 6), playshot.choose(found, "battery"))
        self.assertEqual(("Battery settings", 3, 4), playshot.choose(found, "battery sett"))
        self.assertIsNone(playshot.choose(found, "Wi-Fi"))
        with self.assertRaises(ValueError):
            playshot.choose(found, "sett")

    def test_headings_are_not_buttons(self):
        buttons = [(40, 300, 414, 360)]
        self.assertTrue(playshot.on_button(buttons, 227, 330))
        self.assertFalse(playshot.on_button(buttons, 227, 250))  # a heading above the button
        self.assertIsNone(playshot.on_button([], 227, 250))  # nothing marked tappable: cannot tell
        found = [("Play now", 227, 250, False), ("Numbered pick", 227, 330, True)]
        self.assertIn('"Play now" 227 250  (text, not a button)', playshot.listing(found))
        self.assertIn('"Numbered pick" 227 330', str(playshot.not_a_button('"Play now" is text, not a button', found)))

    def test_launch_sends_launcher_action_and_category(self):
        calls = []

        def adb(*args, timeout=None):
            calls.append(args)
            return b"com.example/.MainActivity\n" if "resolve-activity" in args else b""

        with mock.patch.object(playshot, "poll"):
            playshot.launch(adb, "wear", "com.example")
        start = next(c for c in calls if c[:3] == ("shell", "am", "start"))
        # enforceIntentFilter activities refuse an explicit intent without these.
        self.assertIn("android.intent.action.MAIN", start)
        self.assertIn("android.intent.category.LAUNCHER", start)

    def test_swipe_distance(self):
        drags = []
        ctx = SimpleNamespace(adb=None)
        with mock.patch.object(playshot, "size", return_value=(400, 400)), \
                mock.patch.object(playshot, "drag", side_effect=lambda adb, *xy: drags.append(xy)):
            playshot.swipe(ctx, "up")
            playshot.swipe(ctx, "up 0.2")
            playshot.swipe(ctx, "left")
            for bad in ("up 0.05", "up far", "sideways"):
                with self.assertRaises(ValueError):
                    playshot.swipe(ctx, bad)
        self.assertEqual([(200, 320, 200, 80), (200, 240, 200, 160), (340, 200, 60, 200)],
                         [tuple(round(v) for v in d) for d in drags])

    def test_indonesian_and_hebrew_use_android_old_codes(self):
        self.assertEqual(["id", "in"], playshot.configs("id"))
        self.assertEqual(["iw-rIL", "b+iw+IL", "he-rIL", "b+he+IL", "iw", "he"], playshot.configs("iw-IL"))
        self.assertEqual(["pt-rBR", "b+pt+BR", "pt"], playshot.configs("pt-BR"))
        self.assertEqual(["no-rNO", "b+no+NO", "nb-rNO", "b+nb+NO", "no", "nb"], playshot.configs("no-NO"))
        self.assertEqual(["fil", "tl"], playshot.configs("fil"))
        self.assertEqual(["zh-rHK", "b+zh+HK", "b+zh+Hant+HK", "b+zh+Hant", "zh-rTW", "zh"], playshot.configs("zh-HK"))

    def test_any_play_language_maps_from_its_resource_folder(self):
        cases = {"values": "en-US", "values-da": "da-DK", "values-nb": "no-NO", "values-no": "no-NO",
                 "values-tl": "fil", "values-fil": "fil", "values-in": "id", "values-he": "iw-IL", "values-iw": "iw-IL",
                 "values-ar-rEG": "ar", "values-fr-rCA": "fr-CA", "values-fr": "fr-FR", "values-es": "es-ES",
                 "values-b+es+419": "es-419", "values-es-rUS": "es-US", "values-b+zh+Hans": "zh-CN",
                 "values-b+zh+Hant": "zh-TW", "values-zh-rHK": "zh-HK", "values-b+sr+Latn": "sr", "values-fa": "fa",
                 "values-sw": "sw", "values-ka": "ka-GE", "values-da-night": "da-DK"}
        self.assertEqual(cases, {folder: playshot.play_locale(folder)[0] for folder in cases})
        for folder in ("values-pt", "values-zh", "values-en-rNZ", "values-eo", "values-zu"):
            code, reason = playshot.play_locale(folder)
            self.assertIsNone(code, folder)
            self.assertTrue(reason)
        self.assertEqual((None, "no language qualifier"), playshot.play_locale("values-night"))

    def test_android_and_play_spell_some_languages_differently(self):
        self.assertEqual("nb-NO", playshot.android_locale("no-NO"))
        self.assertEqual("da-DK", playshot.android_locale("da-DK"))
        for reported, play in (("he-IL", "iw-IL"), ("nb-NO", "no-NO"), ("in", "id"), ("da-DK", "da-DK")):
            adb = lambda *a, r=reported: f"Locales for com.example for user 0 are [{r}]\n".encode()
            self.assertEqual(play, playshot.app_locale(adb, "com.example"))

    def test_strings_translate_default_labels(self):
        table = playshot.parse_strings(AAPT2)
        self.assertEqual({"action_hold_reading", "quote"}, set(table))
        self.assertEqual('Say "hi"', table["quote"][""])
        self.assertEqual(["Figer la mesure", "hold reading"], playshot.translations(table, "hold reading", "fr-FR"))
        self.assertEqual(["Fixar leitura", "Hold reading"], playshot.translations(table, "Hold reading", "pt-BR"))
        self.assertEqual(["Fijar lectura", "Hold reading"], playshot.translations(table, "Hold reading", "es-419"))
        self.assertEqual(["Hold reading"], playshot.translations(table, "Hold reading", "en-US"))
        self.assertEqual(["Not a string"], playshot.translations(table, "Not a string", "fr-FR"))
        self.assertEqual("Hold reading", playshot.meanings(table, "fr-FR")["figer la mesure"])

    def test_flow_file(self):
        with tempfile.TemporaryDirectory() as folder:
            path = Path(folder, "wear.flow")
            path.write_text("# comment\nsection wear\npackage com.example\nshot 01-home\ntap Hold reading\n"
                            "tileshot 02-tile com.example.Tile\n")
            flow = playshot.read_flow(path)
            self.assertEqual([(4, "shot 01-home"), (5, "tap Hold reading"), (6, "tileshot 02-tile com.example.Tile")],
                             flow["steps"])
            for bad in ("section wear\npackage x\nshot 01-a\nshot 01-a\n", "section wear\nshot 01-a\n",
                        "section watch\npackage x\nshot 01-a\n", "section wear\npackage x\nclick OK\nshot 01-a\n"):
                path.write_text(bad)
                with self.assertRaises(ValueError):
                    playshot.read_flow(path)

    def test_retaken_shot_saves_a_valid_flow(self):
        serial = f"emulator-{playshot.TARGETS['wear'][1]}"
        with (
            tempfile.TemporaryDirectory() as state,
            mock.patch.object(playshot, "STATE", Path(state)),
            mock.patch.object(playshot, "device", return_value=(None, serial)),
        ):
            playshot.record(serial, start={"section": "wear", "package": "com.example", "locale": "en-US",
                                                 "apk": None, "steps": []})
            for line in ("shot 05-timer", "tap Stop Timer", "tap2 Stop Timer", "shot 05-timer", "swipe up"):
                playshot.record(serial, line=line)
            save = Path(state, "wear.flow")
            playshot.cmd_flow(SimpleNamespace(target="wear", save=save))
            self.assertEqual([(4, "tap Stop Timer"), (5, "tap2 Stop Timer"), (6, "shot 05-timer")],
                             playshot.read_flow(save)["steps"])

    def test_out_must_not_end_in_a_section(self):
        with self.assertRaisesRegex(ValueError, "folder above it"):
            playshot.output(Path("/app/play-store/screenshots/wear"))
        self.assertEqual(Path("/app/play-store/screenshots"), playshot.output(Path("/app/play-store/screenshots")))


class LoopGuardTest(unittest.TestCase):
    def test_budget_stops_a_looping_model(self):
        with tempfile.TemporaryDirectory() as state, mock.patch.object(playshot, "STATE", Path(state)):
            for _ in range(15):
                playshot.spend("emulator-1", "wear")
            with self.assertRaises(playshot.Stop):
                playshot.spend("emulator-1", "wear")  # 15 commands without a screenshot: give up this screen
            playshot.spend("emulator-1", "wear")  # the next screen gets a fresh budget
            playshot.budget("emulator-1", "progress")
            for _ in range(4):
                playshot.budget("emulator-1", "fails")
            with self.assertRaises(playshot.Stop):
                playshot.spend("emulator-1", "wear")
            for _ in range(4):
                playshot.budget("emulator-1", "fails")
            with self.assertRaisesRegex(playshot.Stop, "report blocked now"):
                playshot.spend("emulator-1", "wear")
            with self.assertRaisesRegex(playshot.Stop, "Stop now"):
                playshot.spend("emulator-1", "wear")  # every later command too

    def test_repeating_the_command_that_stopped_is_refused(self):
        with tempfile.TemporaryDirectory() as state, mock.patch.object(playshot, "STATE", Path(state)):
            command = "do wear tap Hold reading"
            for _ in range(4):
                playshot.budget("emulator-1", "fails")
            with self.assertRaises(playshot.Stop):
                playshot.spend("emulator-1", "wear", command)
            for _ in range(3):
                with self.assertRaisesRegex(playshot.Stop, "already gave up"):
                    playshot.spend("emulator-1", "wear", command)
            self.assertEqual(1, playshot.budget("emulator-1")["stops"])
            playshot.spend("emulator-1", "wear", "do wear swipe up")  # a different step is allowed
            playshot.budget("emulator-1", "progress")  # the next shot clears the refused command
            playshot.spend("emulator-1", "wear", command)

    def test_cli_reports_fail_and_stop_on_stdout_with_nonzero_exit(self):
        with tempfile.TemporaryDirectory() as state, mock.patch.object(playshot, "STATE", Path(state)), \
                mock.patch.object(playshot.sys, "argv", ["playshot.py", "ui", "wear"]), \
                mock.patch.object(playshot, "require", side_effect=ValueError("emulator unavailable")):
            for status, code in [("FAIL emulator unavailable", 1)] * 4 + [("STOP 4 failures", 2)]:
                out = io.StringIO()
                with contextlib.redirect_stdout(out), self.assertRaises(SystemExit) as error:
                    playshot.main()
                self.assertEqual(code, error.exception.code)
                self.assertTrue(out.getvalue().startswith(status), out.getvalue())


if __name__ == "__main__":
    unittest.main()
