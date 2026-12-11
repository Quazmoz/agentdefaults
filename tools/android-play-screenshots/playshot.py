#!/usr/bin/env python3
"""Start Play-ready Android emulators and capture Play Store screenshots that pass Play's rules.

Written for small local models: one command per step, a fixed emulator serial
per section, and output whose first word is READY, PASS, WARN, REVIEW or FAIL.
Foldable screenshots use ../android-foldable-capture/capture.py on the
foldable_1_1 and foldable_4_3 emulators that `avd` starts here.

Rules: Play Console Help answer 9866151 and developer.android.com
google/play/requirements/screenshots-android-cli, both read 2026-12-11.
"""

import argparse
import hashlib
import json
import os
import platform
import re
import shutil
import struct
import subprocess
import sys
import tempfile
import time
import xml.etree.ElementTree as ET
from datetime import datetime, timezone
from pathlib import Path

# Section: AVD name (= official device profile), console port, system-image tags by preference.
# Ports stay at or below 5584 so adb finds the emulator without extra setup.
EMULATORS = {
    "phone": ("medium_phone", 5570, ("google_apis_playstore", "google_apis")),
    "tablet": ("medium_tablet", 5572, ("google_apis_playstore", "google_apis")),
    "wear": ("wearos_large_round", 5574, ("android-wear-signed", "android-wear")),
    "tv": ("tv_1080p", 5576, ("google-tv", "android-tv")),
    "foldable_1_1": ("foldable_1_1", 5578, ("google_apis_playstore", "google_apis")),
    "foldable_4_3": ("foldable_4_3", 5580, ("google_apis_playstore", "google_apis")),
}
# Section: shortest side min px, longest side max px, max long/short ratio (None: Play states none), count min, max.
RULES = {
    "phone": (320, 3840, 2.3, 2, 8),
    "tablet": (1080, 3840, 2.3, 4, 8),
    "wear": (384, 3840, 1.0, 1, 8),
    "tv": (320, 3840, None, 1, 8),
}
MAX_BYTES = 8_000_000
DEMO = ("settings put global sysui_demo_allowed 1; "
        + "; ".join(f"am broadcast -a com.android.systemui.demo -e command {extras} >/dev/null" for extras in (
            "exit", "enter", "clock -e hhmm 1200", "battery -e level 100 -e plugged false",
            "notifications -e visible false")))


def run(*args, timeout=60, stdin=None):
    done = subprocess.run([str(a) for a in args], capture_output=True, timeout=timeout, input=stdin)
    if done.returncode:
        detail = (done.stderr or done.stdout).decode(errors="replace").strip()
        raise ValueError(f"{Path(str(args[0])).name} {' '.join(map(str, args[1:]))}: {detail or 'failed'}")
    return done.stdout


def poll(probe, description, timeout=60):
    deadline = time.monotonic() + timeout
    while time.monotonic() < deadline:
        try:
            if probe():
                return
        except (ValueError, subprocess.TimeoutExpired):
            pass
        time.sleep(2)
    raise ValueError(f"Timed out waiting for {description}")


def sdk():
    for root in (os.environ.get("ANDROID_HOME"), os.environ.get("ANDROID_SDK_ROOT"),
                 Path.home() / "Library/Android/sdk", Path.home() / "Android/Sdk"):
        if root and (Path(root) / "platform-tools/adb").exists():
            return Path(root)
    raise ValueError("Android SDK not found. Ask the operator to install it or set ANDROID_HOME.")


def device(section):
    serial = f"emulator-{EMULATORS[section][1]}"
    adb = str(sdk() / "platform-tools/adb")
    return (lambda *args, **kwargs: run(adb, "-s", serial, *args, **kwargs)), serial


def system_image(root, tags):
    arm = platform.machine().lower() in ("arm64", "aarch64")
    found = []
    for path in (root / "system-images").glob("android-*/*/*"):
        api = re.fullmatch(r"android-(\d+)(?:\.(\d+))?", path.parts[-3])
        if api and path.parts[-2] in tags and (path / "package.xml").exists():
            host = ("arm64" in path.name) == arm
            found.append((host, int(api[1]), int(api[2] or 0), -tags.index(path.parts[-2]), path))
    if not found:
        raise ValueError(f"No installed system image tagged {' or '.join(tags)}. "
                         "Ask the operator to install one in Android Studio > SDK Manager.")
    return "system-images;" + ";".join(max(found)[-1].parts[-3:])


def avd_name(adb):
    return adb("emu", "avd", "name").decode().splitlines()[0].strip()


def focused(adb):
    match = re.search(r"mCurrentFocus=Window\{\S+ u\d+ ([\w.]+)/", adb("shell", "dumpsys", "window", "displays").decode())
    return match[1] if match else None


def version(adb, package):
    info = dict(re.findall(r"^\s+(versionName|versionCode)=(\S+)", adb("shell", "dumpsys", "package", package).decode(), re.M))
    if info.keys() != {"versionName", "versionCode"}:
        raise ValueError(f"{package} is not installed. Pass --apk.")
    return info


def png_header(data):
    if data[:8] != b"\x89PNG\r\n\x1a\n" or data[12:16] != b"IHDR":
        raise ValueError("not a PNG file")
    width, height, depth, color = struct.unpack(">IIBB", data[16:26])
    return width, height, depth == 8 and color == 2  # 24-bit RGB, no alpha


def problems(section, width, height, rgb, size):
    low, high, ratio, _, _ = RULES[section]
    found = [] if rgb else ["must be a 24-bit RGB PNG with no alpha"]
    if min(width, height) < low or max(width, height) > high:
        found.append(f"{width}x{height}: each side must be {low}-{high} px")
    if ratio == 1.0 and width != height:
        found.append(f"{width}x{height}: must be exactly 1:1")
    elif ratio and max(width, height) > ratio * min(width, height):
        found.append(f"{width}x{height}: long side is more than {ratio}x the short side")
    if size > MAX_BYTES:
        found.append(f"{size} bytes: over the 8 MB limit")
    return found


def labels(adb):
    dump = "/data/local/tmp/playshot-ui.xml"
    try:
        root = ET.fromstring(adb("shell", f"rm -f {dump}; uiautomator dump {dump} >/dev/null; cat {dump}", timeout=30))
    except (ValueError, ET.ParseError):
        raise ValueError("Could not read the screen; it may still be moving. Wait 2 seconds and run ui again.")
    for node in root.iter("node"):
        label = (node.get("text") or node.get("content-desc") or "").strip()
        bounds = re.findall(r"\d+", node.get("bounds", ""))
        if label and len(bounds) == 4:
            left, top, right, bottom = map(int, bounds)
            yield label, (left + right) // 2, (top + bottom) // 2


def match(found, text):
    want = text.casefold()
    return [hit for hit in found if hit[0].casefold() == want] or [hit for hit in found if want in hit[0].casefold()]


def cmd_avd(args):
    root = sdk()
    name, port, tags = EMULATORS[args.section]
    adb, serial = device(args.section)
    emulator = root / "emulator/emulator"
    if name not in run(emulator, "-list-avds").decode().split():
        run(root / "cmdline-tools/latest/bin/avdmanager", "create", "avd", "-n", name, "-d", name,
            "-k", system_image(root, tags), stdin=b"no\n", timeout=180)
    process = None
    if serial in run(root / "platform-tools/adb", "devices").decode().split():
        if avd_name(adb) != name:
            raise ValueError(f"{serial} is running {avd_name(adb)}, not {name}. Ask the operator to stop it.")
    else:
        log = open(Path(tempfile.gettempdir()) / f"playshot-{name}.log", "wb")
        process = subprocess.Popen([emulator, "-avd", name, "-port", str(port), "-no-snapshot-save", "-no-audio"],
                                   stdout=log, stderr=subprocess.STDOUT, start_new_session=True)

    def booted():
        if process and process.poll() is not None:
            raise RuntimeError(f"Emulator exited. Log: {log.name}")
        return adb("shell", "getprop", "sys.boot_completed", timeout=10).strip() == b"1"

    poll(booted, f"{name} to boot", 420)
    adb("shell", "wm user-rotation lock 0; input keyevent KEYCODE_WAKEUP; wm dismiss-keyguard; " + DEMO)
    print(f"READY {args.section} avd={name} serial={serial}")


def cmd_app(args):
    adb, _ = device(args.section)
    package = args.package
    if args.apk:
        aapt2 = sorted((sdk() / "build-tools").glob("*/aapt2"), key=lambda p: [int(n) for n in re.findall(r"\d+", p.parent.name)])
        if not aapt2:
            raise ValueError("aapt2 not found in the SDK build-tools")
        from_apk = run(aapt2[-1], "dump", "packagename", args.apk).decode().strip()
        if package and package != from_apk:
            raise ValueError(f"The APK is {from_apk}, not {package}")
        package = from_apk
        if "Success" not in adb("install", "-r", "--no-incremental", args.apk, timeout=300).decode():
            raise ValueError(f"Install of {args.apk} failed")
    if not package:
        raise ValueError("Pass --apk or --package")
    info = version(adb, package)
    adb("shell", "cmd", "locale", "set-app-locales", package, "--locales", args.locale)
    adb("shell", "cmd", "uimode", "night", "yes" if args.theme == "dark" else "no")
    adb("shell", "am", "force-stop", package)
    category = "LEANBACK_LAUNCHER" if args.section == "tv" else "LAUNCHER"
    component = adb("shell", "cmd", "package", "resolve-activity", "--brief", "-a", "android.intent.action.MAIN",
                    "-c", f"android.intent.category.{category}", package).decode().strip().splitlines()[-1]
    if not component.startswith(package + "/"):
        raise ValueError(f"{package} has no {category} activity to open")
    adb("shell", "am", "start", "-W", "-n", component, timeout=60)
    poll(lambda: focused(adb) == package, f"{package} to open", 30)
    adb("shell", DEMO)
    print(f"READY {args.section} package={package} versionCode={info['versionCode']} "
          f"versionName={info['versionName']} locale={args.locale} theme={args.theme}")


def cmd_ui(args):
    adb, _ = device(args.section)
    print(f"SCREEN {args.section} focused={focused(adb)}")
    for label, x, y in labels(adb):
        print(json.dumps(label, ensure_ascii=False), x, y)


def cmd_tap(args):
    adb, _ = device(args.section)
    found = list(labels(adb))
    hits = match(found, args.text)
    if len(hits) != 1:
        listing = "\n".join(f"{json.dumps(l, ensure_ascii=False)} {x} {y}" for l, x, y in (hits or found))
        raise ValueError(f"{len(hits)} matches for {args.text!r}. Tap by position with: adb {args.section} shell input tap X Y\n{listing}")
    label, x, y = hits[0]
    adb("shell", "input", "tap", str(x), str(y))
    time.sleep(1.5)
    print(f"PASS tapped {json.dumps(label, ensure_ascii=False)} at {x} {y}")


def cmd_adb(args):
    adb, _ = device(args.section)
    sys.stdout.buffer.write(adb(*args.adb_args, timeout=120))


def cmd_shot(args):
    if not shutil.which("magick"):
        raise ValueError("ImageMagick 7 (magick) is required. Ask the operator to install it.")
    if args.tile and args.section != "wear":
        raise ValueError("--tile is only for wear")
    if not re.fullmatch(r"\d\d-[a-z0-9]+(?:-[a-z0-9]+)*", args.name):
        raise ValueError("Name must be two digits, a dash, then kebab-case, like 01-home")
    adb, serial = device(args.section)
    name = EMULATORS[args.section][0]
    if avd_name(adb) != name:
        raise ValueError(f"{serial} is not the {name} emulator. Run: avd {args.section}")
    expected = "com.google.android.wearable.sysui" if args.tile else args.package  # Tiles render in Wear system UI.
    front = focused(adb)
    if front != expected:
        raise ValueError(f"{expected} is not in front ({front} is). Close the dialog or reopen the screen.")
    locales = re.findall(r"\[([^\],\s]+)", adb("shell", "cmd", "locale", "get-app-locales", args.package).decode())
    if not locales:
        raise ValueError("App locale is not set. Run the app command with --locale first.")
    night = adb("shell", "cmd", "uimode", "night").decode().split(":")[-1].strip()
    info = version(adb, args.package)
    adb("shell", DEMO)
    time.sleep(1)
    frame = adb("exec-out", "screencap", "-p", timeout=30)
    width, height, _ = png_header(frame)
    directory = args.out / locales[0] / args.section
    path, meta = directory / f"{args.name}.png", directory / f"{args.name}.json"
    if (path.exists() or meta.exists()) and not args.replace:
        raise ValueError(f"{path} already exists. Pass --replace only to redo a shot from this run.")
    directory.mkdir(parents=True, exist_ok=True)
    with tempfile.TemporaryDirectory(dir=directory) as stage:
        native, final = Path(stage) / "native.png", Path(stage) / "final.png"
        native.write_bytes(frame)
        if run("magick", native, "-format", "%[opaque]", "info:").decode().strip().lower() != "true":
            raise ValueError("Capture has transparent pixels")
        run("magick", native, f"PNG24:{final}")  # Play wants 24-bit PNG; the frame is opaque RGBA.
        data = final.read_bytes()
        found = problems(args.section, *png_header(data), len(data))
        if found:
            raise ValueError("; ".join(found))
        if focused(adb) != front:
            raise ValueError("The screen changed during capture. Run shot again.")
        stage_meta = Path(stage) / "final.json"
        stage_meta.write_text(json.dumps({
            "package": args.package, **info, "section": args.section, "avd": name, "serial": serial,
            "api": adb("shell", "getprop", "ro.build.version.sdk").decode().strip(),
            "locale": locales[0], "night_mode": night, "focused": front, "tile": args.tile, "width": width, "height": height,
            "captured_at": datetime.now(timezone.utc).isoformat(timespec="seconds"),
            "sha256": hashlib.sha256(data).hexdigest(), "visual_review": "pending"}, indent=2) + "\n")
        final.replace(path)
        stage_meta.replace(meta)
    print(f"PASS {path} {width}x{height} versionCode={info['versionCode']}")


def cmd_check(args):
    groups = sorted(p for p in args.out.glob("*/*") if p.is_dir() and p.name in RULES)
    failures = pending = 0
    if not groups:
        print(f"FAIL no <locale>/<section> folders under {args.out}")
        return 1
    for group in groups:
        where = f"{group.parent.name}/{group.name}"
        images = sorted(group.glob("*.png"))
        _, _, _, low, high = RULES[group.name]
        errors, versions = [], set()
        for image in images:
            data = image.read_bytes()
            try:
                found = problems(group.name, *png_header(data), len(data))
            except ValueError as exc:
                found = [str(exc)]
            meta = image.with_suffix(".json")
            if meta.exists():
                record = json.loads(meta.read_text())
                versions.add(record.get("versionCode"))
                pending += record.get("visual_review") == "pending"
                if record.get("sha256") != hashlib.sha256(data).hexdigest():
                    found.append("image changed after capture; recapture it")
            else:
                found.append("no .json next to it; capture it with shot")
            errors += [f"{image.name}: {problem}" for problem in found]
        if not low <= len(images) <= high:
            errors.append(f"has {len(images)} images; Play needs {low}-{high}")
        if len(versions) > 1:
            errors.append(f"mixes versionCodes {sorted(map(str, versions))}; recapture the set from one build")
        for error in errors:
            print(f"FAIL {where} {error}")
        failures += len(errors)
        if not errors:
            print(f"PASS {where} {len(images)} images versionCode={next(iter(versions))}")
        if group.name == "phone" and len(images) < 4:
            print(f"WARN {where} Play promotion formats need 4+ phone screenshots")
    if pending:
        print(f"REVIEW {pending} images need a human to look at them before upload")
    return 1 if failures else 0


def cmd_stop(args):
    adb, serial = device(args.section)
    adb("emu", "kill")
    print(f"STOPPED {args.section} {serial}")


def main():
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    commands = parser.add_subparsers(dest="command", required=True)
    sections = dict(choices=EMULATORS)
    commands.add_parser("avd", help="create if needed, start and boot the section's emulator").add_argument("section", **sections)
    app = commands.add_parser("app", help="install (optional), set locale and theme, open the app")
    app.add_argument("section", **sections)
    app.add_argument("--apk", type=Path)
    app.add_argument("--package")
    app.add_argument("--locale", required=True, help="Play language code, e.g. en-US, de-DE, es-419")
    app.add_argument("--theme", required=True, choices=("light", "dark"))
    commands.add_parser("ui", help="list on-screen labels with tap positions").add_argument("section", **sections)
    tap = commands.add_parser("tap", help="tap the on-screen label that matches TEXT")
    tap.add_argument("section", **sections)
    tap.add_argument("text")
    passthrough = commands.add_parser("adb", help="run an adb command on the section's emulator")
    passthrough.add_argument("section", **sections)
    passthrough.add_argument("adb_args", nargs=argparse.REMAINDER)
    shot = commands.add_parser("shot", help="capture, convert, validate and save one screenshot")
    shot.add_argument("section", choices=RULES)
    shot.add_argument("package")
    shot.add_argument("name", help="order and screen, e.g. 01-home")
    shot.add_argument("--out", type=Path, required=True)
    shot.add_argument("--replace", action="store_true")
    shot.add_argument("--tile", action="store_true", help="wear only: the screen is the app's Tile, not its activity")
    commands.add_parser("check", help="check every <locale>/<section> set under OUT").add_argument("out", type=Path)
    commands.add_parser("stop", help="shut down the section's emulator").add_argument("section", **sections)
    args = parser.parse_args()
    try:
        sys.exit(globals()[f"cmd_{args.command}"](args) or 0)
    except (OSError, ValueError, RuntimeError, ET.ParseError, subprocess.SubprocessError) as exc:
        parser.exit(1, f"FAIL {exc}\n")


if __name__ == "__main__":
    main()
