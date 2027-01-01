#!/usr/bin/env python3
"""Start Play-ready Android emulators and capture Play Store screenshots that pass Play's rules.

Built for small local models. Every result line starts with READY, PASS, WARN,
REVIEW, FAIL or STOP. Capture the first locale by hand (app, ui, do, shot); the
tool records each step that worked. Save the recording with `flow`, then `run`
replays it for every other locale, on one or more emulators at once.

`tap` takes a label in the app's default language and translates it with the
app's own strings, scrolling to find it. `do`, `ui`, `shot` and `adb` print STOP
when an emulator goes 15 commands or 4 failures without a new screenshot.
Pass the same capture plan to `flow`, `run` and `check` to verify every
required screen in every requested locale.

Flow file, one step per line (# starts a comment):
  section wear                                     phone, tablet, wear or tv
  apk /full/path/app-debug.apk                     or: package com.example.app
  tap Hold reading                                 tap a label (default-language text)
  tap2 Stop Timer                                  tap a label twice, for "tap again to confirm" buttons
  tapxy 227 300 | swipe up | swipe down | swipe left | swipe right
  back | home | key DPAD_DOWN | link https://example.com/x | wait 2
  expect Label                                     fail unless Label is on screen
  open                                             restart the app (also: do TARGET open)
  shot 01-home                                     capture
  tileshot 07-tile com.example.tile.MyTileService  show and capture a Wear Tile

Foldable screenshots use ../android-foldable-capture/capture.py on the
foldable_1_1 and foldable_4_3 emulators that `avd` starts here.

Rules: Play Console Help answer 9866151 and developer.android.com
google/play/requirements/screenshots-android-cli, both read 2026-12-11.
"""

import argparse
import functools
import hashlib
import json
import os
import platform
import queue
import re
import shlex
import shutil
import struct
import subprocess
import sys
import tempfile
import threading
import time
import xml.etree.ElementTree as ET
from datetime import datetime, timezone
from pathlib import Path
from types import SimpleNamespace

# Section: AVD name (= official device profile), system-image tags by preference.
SECTIONS = {
    "phone": ("medium_phone", ("google_apis_playstore", "google_apis")),
    "tablet": ("medium_tablet", ("google_apis_playstore", "google_apis")),
    "wear": ("wearos_large_round", ("android-wear-signed", "android-wear")),
    "tv": ("tv_1080p", ("google-tv", "android-tv")),
    "foldable_1_1": ("foldable_1_1", ("google_apis_playstore", "google_apis")),
    "foldable_4_3": ("foldable_4_3", ("google_apis_playstore", "google_apis")),
}
# Target: section, console port. Ports stay at or below 5584 so adb finds the emulator without
# extra setup, and 5554-5558 stay free for Android Studio. Every instance runs -read-only,
# which is what lets several of them share one AVD.
TARGETS = {
    "phone": ("phone", 5570), "phone-2": ("phone", 5560),
    "tablet": ("tablet", 5572),
    "wear": ("wear", 5574), "wear-2": ("wear", 5562), "wear-3": ("wear", 5564), "wear-4": ("wear", 5566),
    "tv": ("tv", 5576),
    "foldable_1_1": ("foldable_1_1", 5578), "foldable_4_3": ("foldable_4_3", 5580),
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
TILE_HOST = "com.google.android.wearable.sysui"  # Wear draws Tiles and the watch face in this window.
NAME = re.compile(r"\d\d-[a-z0-9]+(?:-[a-z0-9]+)*")
LOCALE = re.compile(r"[a-z]{2,3}(?:-[A-Za-z0-9]{2,8})*")
# Every store listing language Play accepts: Play Console Help answer 9844778, read 2026-12-17.
PLAY_LOCALES = frozenset("""
af am ar az-AZ be bg bn-BD ca cs-CZ da-DK de-DE el-GR en-AU en-CA en-GB en-IN en-SG en-US en-ZA es-419 es-ES
es-US et eu-ES fa fa-AE fa-AF fa-IR fi-FI fil fr-CA fr-FR gl-ES gu hi-IN hr hu-HU hy-AM id is-IS it-IT iw-IL
ja-JP ka-GE kk km-KH kn-IN ko-KR ky-KG lo-LA lt lv mk-MK ml-IN mn-MN mr-IN ms ms-MY my-MM ne-NP nl-NL no-NO pa
pl-PL pt-BR pt-PT rm ro ru-RU si-LK sk sl sq sr sv-SE sw ta-IN te-IN th tr-TR uk ur vi zh-CN zh-HK zh-TW
""".split())
# Play's listing for a resource folder with no region, when the language has several listings.
PLAY_DEFAULT = {"en": "en-US", "es": "es-ES", "fr": "fr-FR", "fa": "fa", "ms": "ms"}
# Android and Play spell some languages differently: Play code language <-> Android language.
PLAY_LANGUAGE = {"he": "iw", "in": "id", "nb": "no", "tl": "fil"}
ANDROID_LANGUAGE = {"no": "nb"}  # set-app-locales needs nb: Android resolves Norwegian strings from values-nb
ZH_SCRIPT = {"Hans": "zh-CN", "Hant": "zh-TW"}
BUDGET = {"steps": 15, "fails": 4, "stops": 3}
STEPS = ("tap", "tap2", "tapxy", "swipe", "back", "home", "key", "link", "wait", "expect", "open")
FLOW_ONLY = ("shot", "tileshot")
ERRORS = (OSError, ValueError, RuntimeError, ET.ParseError, subprocess.SubprocessError)
STATE = Path(tempfile.gettempdir())
PRINT = threading.Lock()


class Stop(Exception):
    """A budget ran out: the caller must stop retrying."""


def say(*parts):
    with PRINT:
        print(*parts, flush=True)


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


def device(target):
    serial = f"emulator-{TARGETS[target][1]}"
    adb = str(sdk() / "platform-tools/adb")
    return (lambda *args, **kwargs: run(adb, "-s", serial, *args, **kwargs)), serial


def attached():
    lines = run(sdk() / "platform-tools/adb", "devices").decode().splitlines()[1:]
    return dict(line.split()[:2] for line in lines if len(line.split()) >= 2)


def avd_name(adb):
    return adb("emu", "avd", "name").decode().splitlines()[0].strip()


def require(target):
    adb, serial = device(target)
    name = SECTIONS[TARGETS[target][0]][0]
    if attached().get(serial) != "device" or avd_name(adb) != name:
        raise ValueError(f"{target} ({name} on {serial}) is not running. Run: avd {target}")
    return adb, serial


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


def focused(adb):
    match = re.search(r"mCurrentFocus=Window\{\S+ u\d+ ([\w.]+)/", adb("shell", "dumpsys", "window", "displays").decode())
    return match[1] if match else None


def front(adb):
    """The focused app, after answering any "isn't responding" dialog with Wait; busy emulators show them."""
    for _ in range(3):
        window = re.search(r"mCurrentFocus=Window\{\S+ u\d+ ([^}]*)\}", adb("shell", "dumpsys", "window", "displays").decode())
        if not window or "Not Responding" not in window[1]:
            break
        wait = choose(screen(adb)[0], "Wait")
        adb("shell", "input", *(("tap", str(wait[1]), str(wait[2])) if wait else ("keyevent", "BACK")))
        time.sleep(2)
    return focused(adb)


def version(adb, package):
    info = dict(re.findall(r"^\s+(versionName|versionCode)=(\S+)", adb("shell", "dumpsys", "package", package).decode(), re.M))
    if info.keys() != {"versionName", "versionCode"}:
        raise ValueError(f"{package} is not installed. Pass --apk.")
    return info


def app_locale(adb, package):
    """The app's locale as a Play code, so folders match the plan (Android reports he-IL for iw-IL)."""
    found = re.findall(r"\[([^\],\s]+)", adb("shell", "cmd", "locale", "get-app-locales", package).decode())
    if not found:
        raise ValueError("App locale is not set. Run the app command with --locale first.")
    lang, _, rest = found[0].partition("-")
    return "-".join([PLAY_LANGUAGE.get(lang, lang)] + ([rest] if rest else []))


def android_locale(locale):
    lang, _, rest = locale.partition("-")
    return "-".join([ANDROID_LANGUAGE.get(lang, lang)] + ([rest] if rest else []))


def play_locale(folder):
    """Android resource folder such as values-da or values-b+zh+Hant -> (Play code, None) or (None, reason)."""
    if folder == "values":
        return "en-US", None
    qualifiers = folder.split("-")[1:]
    if qualifiers and qualifiers[0].startswith("b+"):
        lang, *subtags = qualifiers[0][2:].split("+")
    elif qualifiers and re.fullmatch(r"[a-z]{2,3}", qualifiers[0]):
        lang = qualifiers[0]
        subtags = [qualifiers[1][1:]] if len(qualifiers) > 1 and re.fullmatch(r"r[A-Z]{2}", qualifiers[1]) else []
    else:
        return None, "no language qualifier"
    lang = PLAY_LANGUAGE.get(lang, lang)
    script = next((tag for tag in subtags if len(tag) == 4), None)
    region = next((tag for tag in subtags if len(tag) in (2, 3) and tag != script), None)
    if lang == "zh" and region not in ("CN", "HK", "TW"):
        region = ZH_SCRIPT.get(script, "")[3:] or None
    choices = sorted(code for code in PLAY_LOCALES if code.partition("-")[0] == lang)
    if region and f"{lang}-{region}" in PLAY_LOCALES:
        return f"{lang}-{region}", None
    if not choices:
        return None, f"Play has no store listing language for {lang}"
    if len(choices) == 1:
        return choices[0], None
    if not region and lang in PLAY_DEFAULT:
        return PLAY_DEFAULT[lang], None
    return None, f"{'region ' + region + ' is not a Play listing; ' if region else ''}choose one of {', '.join(choices)}"


def png_header(data):
    if len(data) < 26 or data[:8] != b"\x89PNG\r\n\x1a\n" or data[12:16] != b"IHDR":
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


# --- The app's own strings, so labels written in the default language work in every locale.

def aapt2():
    tools = sorted((sdk() / "build-tools").glob("*/aapt2"), key=lambda p: [int(n) for n in re.findall(r"\d+", p.parent.name)])
    if not tools:
        raise ValueError("aapt2 not found in the SDK build-tools")
    return tools[-1]


def parse_strings(text):
    """`aapt2 dump resources` output -> {string name: {config: text}}; config "" is the default language."""
    table, name = {}, None
    for line in text.splitlines():
        head = re.match(r"\s*resource 0x[0-9a-f]+ (\w+)/(\S+)", line)
        if head:
            name = head[2] if head[1] == "string" else None
            if name:
                table[name] = {}
            continue
        value = re.match(r'\s+\(([^)]*)\) "(.*)"$', line)
        if name and value:
            table[name][value[1]] = value[2].replace('\\"', '"').replace("\\'", "'").replace("\\n", "\n")
    return table


@functools.lru_cache(maxsize=None)
def load_table(path):
    return json.loads(Path(path).read_text())


def device_strings(adb, package):
    """String table of the APK installed on the emulator, cached by the APK's hash."""
    paths = [line[8:] for line in adb("shell", "pm", "path", package).decode().split() if line.startswith("package:")]
    apk = next((path for path in paths if path.endswith("/base.apk")), paths[0] if paths else None)
    if not apk:
        raise ValueError(f"{package} is not installed")
    cache = STATE / f"playshot-strings-{adb('shell', 'sha256sum', apk).decode().split()[0][:24]}.json"
    if not cache.exists():
        with tempfile.TemporaryDirectory(dir=STATE) as stage:
            local = Path(stage) / "app.apk"
            adb("pull", apk, local, timeout=300)
            table = parse_strings(run(aapt2(), "dump", "resources", local, timeout=300).decode(errors="replace"))
            (Path(stage) / "table.json").write_text(json.dumps(table, ensure_ascii=False))
            (Path(stage) / "table.json").replace(cache)
    return load_table(str(cache))


OLD_CODES = {"id": "in", "in": "id", "he": "iw", "iw": "he", "no": "nb", "nb": "no", "fil": "tl", "tl": "fil"}
ZH_FALLBACK = {"CN": ["b+zh+Hans"], "TW": ["b+zh+Hant"], "HK": ["b+zh+Hant+HK", "b+zh+Hant", "zh-rTW"]}


def configs(locale):
    """Resource configs that hold strings for a Play code, most specific first."""
    lang, _, region = locale.partition("-")
    codes = dict.fromkeys([lang, OLD_CODES.get(lang, lang)])
    found = [c for code in codes for c in ([f"{code}-r{region}", f"b+{code}+{region}"] if region else [])]
    return found + (ZH_FALLBACK.get(region, []) if lang == "zh" else []) + list(codes)


def pick(values, locale):
    return next((values[config] for config in configs(locale) if config in values), values.get(""))


def translations(table, label, locale):
    """The label in the app's current language first, then as written."""
    want = label.strip().casefold()
    found = [pick(values, locale) for values in table.values() if values.get("", "").strip().casefold() == want]
    return list(dict.fromkeys([text for text in found if text] + [label]))


def meanings(table, locale):
    """Text in the app's current language -> the same string in the default language."""
    return {pick(values, locale).strip().casefold(): values[""]
            for values in table.values() if values.get("") and pick(values, locale)}


def table_for(ctx):
    if ctx.table is None:
        try:
            ctx.table = device_strings(ctx.adb, ctx.package)
        except ERRORS:
            ctx.table = {}
    return ctx.table


# --- Reading and driving the screen.

def screen(adb):
    """On-screen labels as (label, x, y, on a button?), whether anything scrolls, and the tappable areas."""
    dump = "/data/local/tmp/playshot-ui.xml"
    try:
        root = ET.fromstring(adb("shell", f"rm -f {dump}; uiautomator dump {dump} >/dev/null; cat {dump}", timeout=30))
    except (ValueError, ET.ParseError):
        raise ValueError("Could not read the screen; it may still be moving. Run do TARGET wait 2, then try again.")
    found, buttons = [], []
    for node in root.iter("node"):
        bounds = re.findall(r"\d+", node.get("bounds", ""))
        if len(bounds) != 4:
            continue
        left, top, right, bottom = map(int, bounds)
        if "true" in (node.get("clickable"), node.get("long-clickable")):
            buttons.append((left, top, right, bottom))
        label = (node.get("text") or node.get("content-desc") or "").strip()
        if label:
            found.append((label, (left + right) // 2, (top + bottom) // 2))
    found = [(*hit, on_button(buttons, hit[1], hit[2])) for hit in found]
    return found, any(node.get("scrollable") == "true" for node in root.iter("node")), buttons


def on_button(buttons, x, y):
    """True on something tappable, False on plain text such as a heading, None if the screen marks nothing tappable."""
    return any(left <= x <= right and top <= y <= bottom for left, top, right, bottom in buttons) if buttons else None


def not_a_button(problem, found):
    tappable = listing([hit for hit in found if hit[3:] == (True,)])
    return ValueError(f"{problem}, so tapping it does nothing. Tap a button instead. Buttons on screen:\n"
                      + (tappable or "none here; swipe up to see more"))


def listing(found, meaning=None):
    rows = []
    for label, x, y, *button in found:
        english = (meaning or {}).get(label.strip().casefold())
        same = not english or english.strip().casefold() == label.strip().casefold()
        rows.append(f"{json.dumps(label, ensure_ascii=False)} {x} {y}" + ("" if same else f" = {json.dumps(english, ensure_ascii=False)}")
                    + ("  (text, not a button)" if button == [False] else ""))
    return "\n".join(rows)


def choose(found, text):
    """The on-screen label that matches text: exact first, else a single partial match."""
    want = text.strip().casefold()
    exact = [hit for hit in found if hit[0].casefold() == want]
    if exact:
        return exact[0]
    partial = [hit for hit in found if want in hit[0].casefold()]
    if len(partial) > 1:
        raise ValueError(f"{text!r} matches {len(partial)} labels. Use the whole label:\n{listing(partial)}")
    return partial[0] if partial else None


def size(adb):
    width, height = re.findall(r"(\d+)x(\d+)", adb("shell", "wm", "size").decode())[-1]
    return int(width), int(height)


def drag(adb, x1, y1, x2, y2):
    """Drag and hold before lifting, so lists move a fixed distance with no fling: replays land the same way."""
    moves = [f"input motionevent MOVE {int(x1 + (x2 - x1) * i / 6)} {int(y1 + (y2 - y1) * i / 6)}" for i in range(1, 7)]
    adb("shell", "; ".join([f"input motionevent DOWN {int(x1)} {int(y1)}", *moves, "sleep 0.4",
                            f"input motionevent UP {int(x2)} {int(y2)}"]))


def swipe(ctx, arg):
    """`swipe up` drags 60% of the screen; `swipe up 0.2` drags 20%, to frame a shot without a cut-off line."""
    direction, _, amount = (arg or "").partition(" ")
    try:
        f = float(amount) if amount else .7 if direction in ("left", "right") else .6
    except ValueError:
        f = 0
    if not .1 <= f <= .7:
        raise ValueError("swipe distance is a fraction of the screen from 0.1 to 0.7, e.g. swipe up 0.2")
    w, h = size(ctx.adb)
    a, b = .5 + f / 2, .5 - f / 2
    moves = {"up": (w / 2, h * a, w / 2, h * b), "down": (w / 2, h * b, w / 2, h * a),
             "left": (w * a, h / 2, w * b, h / 2), "right": (w * b, h / 2, w * a, h / 2)}
    if direction not in moves:
        raise ValueError("swipe needs up, down, left or right")
    drag(ctx.adb, *moves[direction])


def find(ctx, label, scroll=True, button=False):
    if not label:
        raise ValueError("Give the label to look for, e.g. tap Settings")
    table = table_for(ctx)
    names = translations(table, label, ctx.locale)
    tries = 5 if scroll and ctx.section != "tv" else 1
    w, h = size(ctx.adb)
    for attempt in range(tries):
        if attempt:
            swipe(ctx, "up")
            time.sleep(1)
        found = screen(ctx.adb)[0]
        for name in names:
            hit = choose(found, name)
            if hit and attempt and not h * .2 < hit[2] < h * .8:
                # The scroll left it at an edge, where a pinned bar or a round screen can cover it: centre it first.
                drag(ctx.adb, w / 2, h / 2 - (h / 2 - hit[2]) / 2, w / 2, h / 2 + (h / 2 - hit[2]) / 2)
                time.sleep(1)
                found = screen(ctx.adb)[0]
                hit = choose(found, name)
            if hit and button and hit[3:] == (False,):
                raise not_a_button(f"{json.dumps(hit[0], ensure_ascii=False)} is text, not a button", found)
            if hit:
                return hit
    shown = " or ".join(json.dumps(name, ensure_ascii=False) for name in names)
    raise ValueError(f"No {shown} on screen" + (f" after {tries - 1} scrolls" if tries > 1 else "")
                     + f". On screen now:\n{listing(found, meanings(table, ctx.locale))}")


def launch(adb, section, package):
    adb("shell", "am", "force-stop", package)
    category = "LEANBACK_LAUNCHER" if section == "tv" else "LAUNCHER"
    component = adb("shell", "cmd", "package", "resolve-activity", "--brief", "-a", "android.intent.action.MAIN",
                    "-c", f"android.intent.category.{category}", package).decode().strip().splitlines()[-1]
    if not component.startswith(package + "/"):
        raise ValueError(f"{package} has no {category} activity to open")
    # Send the launcher action and category: an activity with intentMatchingFlags="enforceIntentFilter"
    # refuses a bare explicit intent ("Activity class ... does not exist").
    adb("shell", "am", "start", "-W", "--activity-clear-task", "-a", "android.intent.action.MAIN",
        "-c", f"android.intent.category.{category}", "-n", component, timeout=60)
    poll(lambda: front(adb) == package, f"{package} to open", 30)
    adb("shell", DEMO)


def prepare(adb, section, package, locale, theme):
    info = version(adb, package)
    adb("shell", "pm", "clear", package)  # recording and every replayed locale start from the same fresh app
    adb("shell", "cmd", "locale", "set-app-locales", package, "--locales", android_locale(locale))
    adb("shell", "cmd", "uimode", "night", "yes" if theme == "dark" else "no")
    launch(adb, section, package)
    return info


def install(adb, apk, expected=None):
    package = run(aapt2(), "dump", "packagename", apk).decode().strip()
    if expected and expected != package:
        raise ValueError(f"The APK is {package}, not {expected}")
    if "Success" not in adb("install", "-r", "--no-incremental", apk, timeout=300).decode():
        raise ValueError(f"Install of {apk} failed")
    return package


def capture(ctx, name, tile=False):
    if not shutil.which("magick"):
        raise ValueError("ImageMagick 7 (magick) is required. Ask the operator to install it.")
    if not NAME.fullmatch(name):
        raise ValueError("Name must be two digits, a dash, then kebab-case, like 01-home")
    adb = ctx.adb
    expected = TILE_HOST if tile else ctx.package
    window = front(adb)
    if window != expected:
        raise ValueError(f"{expected} is not in front ({window} is). Close the dialog or reopen the screen.")
    locale = app_locale(adb, ctx.package)
    night = adb("shell", "cmd", "uimode", "night").decode().split(":")[-1].strip()
    info = version(adb, ctx.package)
    adb("shell", DEMO)
    time.sleep(1)
    frame = adb("exec-out", "screencap", "-p", timeout=30)
    width, height, _ = png_header(frame)
    directory = ctx.out / locale / ctx.section
    path, meta = directory / f"{name}.png", directory / f"{name}.json"
    if (path.exists() or meta.exists()) and not (ctx.replace or path in ctx.written):
        raise ValueError(f"{path} already exists. Add --replace only to redo a shot from this job.")
    directory.mkdir(parents=True, exist_ok=True)
    with tempfile.TemporaryDirectory(dir=directory) as stage:
        native, final = Path(stage) / "native.png", Path(stage) / "final.png"
        native.write_bytes(frame)
        if run("magick", native, "-format", "%[opaque]", "info:").decode().strip().lower() != "true":
            raise ValueError("Capture has transparent pixels")
        run("magick", native, f"PNG24:{final}")  # Play wants 24-bit PNG; the frame is opaque RGBA.
        data = final.read_bytes()
        found = problems(ctx.section, *png_header(data), len(data))
        if found:
            raise ValueError("; ".join(found))
        if focused(adb) != window:
            raise ValueError("The screen changed during capture. Run shot again.")
        stage_meta = Path(stage) / "final.json"
        stage_meta.write_text(json.dumps({
            "package": ctx.package, **info, "section": ctx.section, "target": ctx.target,
            "avd": SECTIONS[ctx.section][0], "serial": ctx.serial,
            "api": adb("shell", "getprop", "ro.build.version.sdk").decode().strip(),
            "locale": locale, "night_mode": night, "focused": window, "tile": tile, "width": width, "height": height,
            "captured_at": datetime.now(timezone.utc).isoformat(timespec="seconds"),
            "sha256": hashlib.sha256(data).hexdigest(), "visual_review": "pending"}, indent=2) + "\n")
        final.replace(path)
        stage_meta.replace(meta)
    ctx.written.add(path)
    budget(ctx.serial, "progress")
    say(f"PASS {path} {width}x{height} versionCode={info['versionCode']}")


def tileshot(ctx, name, tile_class):
    if ctx.section != "wear" or not tile_class:
        raise ValueError("Tile shots are wear only and need the full Tile class, e.g. com.example.tile.MyTileService")
    added = ctx.adb("shell", "am", "broadcast", "-a", "com.google.android.wearable.app.DEBUG_SURFACE",
                    "--es", "operation", "add-tile", "--ecn", "component", f"{ctx.package}/{tile_class}").decode()
    index = re.search(r"Index=\[(\d+)\]", added)
    if not index:
        raise ValueError(f"Wear did not add the Tile {tile_class}. Use the full class name from the manifest.")
    ctx.adb("shell", "am", "broadcast", "-a", "com.google.android.wearable.app.DEBUG_SYSUI",
            "--es", "operation", "show-tile", "--ei", "index", index[1])
    time.sleep(2)
    capture(ctx, name, tile=True)


def step(ctx, line):
    """Run one flow step on ctx's emulator. Returns the line to record: a tap names the whole label it hit,
    in the app's default language, because that is the text other languages translate."""
    verb, _, arg = line.strip().partition(" ")
    arg = arg.strip()
    adb = ctx.adb
    if verb in ("tap", "tap2"):
        label, x, y, *_ = find(ctx, arg, button=True)
        for _ in range(2 if verb == "tap2" else 1):  # tap2: the second tap must land before a confirm times out
            adb("shell", "input", "tap", str(x), str(y))
        meaning = meanings(table_for(ctx), ctx.locale).get(label.strip().casefold()) if ctx.locale else None
        line = f"{verb} {meaning or label}"
    elif verb == "tapxy":
        coordinates = arg.split()
        if len(coordinates) != 2 or not all(c.isdigit() for c in coordinates):
            raise ValueError("tapxy needs two numbers, e.g. tapxy 227 300")
        found, _, buttons = screen(adb)
        if on_button(buttons, *map(int, coordinates)) is False:
            raise not_a_button(f"Nothing at {arg} is a button", found)
        adb("shell", "input", "tap", *coordinates)
    elif verb == "swipe":
        swipe(ctx, arg)
    elif verb in ("back", "home"):
        adb("shell", "input", "keyevent", verb.upper())
    elif verb == "key" and arg:
        adb("shell", "input", "keyevent", arg)
    elif verb == "link" and arg:
        adb("shell", "am", "start", "-W", "-a", "android.intent.action.VIEW", "-d", shlex.quote(arg), ctx.package, timeout=60)
    elif verb == "wait":
        time.sleep(min(float(arg or 2), 30))
        return line
    elif verb == "expect":
        find(ctx, arg, scroll=False)
        return line
    elif verb == "open":
        launch(adb, ctx.section, ctx.package)
    elif verb == "shot":
        capture(ctx, arg)
        return line
    elif verb == "tileshot":
        name, _, tile_class = arg.partition(" ")
        tileshot(ctx, name, tile_class.strip())
        return line
    else:
        raise ValueError(f"Not a step: {line!r}. Steps: {', '.join(STEPS + FLOW_ONLY)}")
    time.sleep(1.5)
    return line


def output(out):
    if out and out.name in SECTIONS:
        raise ValueError(f"--out {out} ends in /{out.name}. Pass the folder above it; the tool adds "
                         f"/<language>/{out.name} itself.")
    return out


def context(target, adb, serial, package=None, locale=None, out=None, replace=False):
    package = package or (recorded(serial) or {}).get("package") or focused(adb)
    if locale is None:
        try:
            locale = app_locale(adb, package)
        except ERRORS:
            locale = ""
    return SimpleNamespace(target=target, section=TARGETS[target][0], adb=adb, serial=serial, package=package,
                           locale=locale, out=output(out), replace=replace, table=None, written=set())


# --- Loop guard and step recording, kept per emulator between commands.

def budget(serial, change=None):
    path = STATE / f"playshot-budget-{serial}.json"
    try:
        state = json.loads(path.read_text())
    except (OSError, ValueError):
        state = {"steps": 0, "fails": 0, "stops": 0}
    if change == "reset":
        state = {"steps": 0, "fails": 0, "stops": 0}
    elif change == "progress":
        state.update(steps=0, fails=0)
        state.pop("gave_up", None)
    elif change:
        state[change] += 1
    path.write_text(json.dumps(state))
    return state


def spend(serial, target, command=""):
    state = budget(serial)
    if state["stops"] >= BUDGET["stops"]:
        raise Stop(f"{target} has given up on {state['stops']} screens. Stop now and report blocked with the screenshots you have.")
    if command and command == state.get("gave_up"):
        raise Stop(f"You already gave up on this exact command on {target}. Use a different route to the next "
                   "screen in your list, or save the flow with the screenshots you have.")
    if state["steps"] >= BUDGET["steps"] or state["fails"] >= BUDGET["fails"]:
        why = f"{state['fails']} failures" if state["fails"] >= BUDGET["fails"] else f"{state['steps']} commands"
        budget(serial, "progress")
        state = budget(serial, "stops")
        state["gave_up"] = command
        (STATE / f"playshot-budget-{serial}.json").write_text(json.dumps(state))
        stops = state["stops"]
        last = " That was the last screen you may give up: report blocked now." if stops >= BUDGET["stops"] else ""
        raise Stop(f"{why} on {target} since the last screenshot. Give up on this screen and list it under "
                   "Not captured. Use a different route to the next screen in your list, "
                   f"or save the flow with what you have.{last}")
    budget(serial, "steps")


def recorded(serial):
    try:
        return json.loads((STATE / f"playshot-flow-{serial}.json").read_text())
    except (OSError, ValueError):
        return None


def shot_name(line):
    verb, _, arg = line.partition(" ")
    return (arg.split() or [None])[0] if verb in ("shot", "tileshot") else None


def record(serial, start=None, line=None):
    """Remember what worked on this emulator so `flow` can save it for `run`. `app` starts a new recording."""
    current = start or recorded(serial)
    if current:
        if line and shot_name(line):  # a retaken shot replaces the earlier one; replay shoots where it was retaken
            current["steps"] = [s for s in current["steps"] if shot_name(s) != shot_name(line)]
        current["steps"] += [line] if line else []
        (STATE / f"playshot-flow-{serial}.json").write_text(json.dumps(current, ensure_ascii=False))


def read_flow(path, text=None):
    flow = {"path": Path(path), "section": None, "apk": None, "package": None, "steps": []}
    names = set()
    for number, raw in enumerate((Path(path).read_text() if text is None else text).splitlines(), 1):
        line = raw.strip()
        verb, _, arg = line.partition(" ")
        if not line or line.startswith("#"):
            continue
        if verb in ("section", "apk", "package"):
            flow[verb] = arg.strip()
        elif verb in STEPS + FLOW_ONLY:
            if verb in ("shot", "tileshot"):
                name = (arg.split() or [""])[0]
                if not NAME.fullmatch(name) or name in names:
                    raise ValueError(f"{path} line {number}: shot names must be unique and look like 01-home")
                names.add(name)
            flow["steps"].append((number, line))
        else:
            raise ValueError(f"{path} line {number}: {verb!r} is not a step. Steps: {', '.join(STEPS + FLOW_ONLY)}")
    if flow["section"] not in RULES:
        raise ValueError(f"{path}: needs a line 'section phone', 'section tablet', 'section wear' or 'section tv'")
    if not (flow["apk"] or flow["package"]):
        raise ValueError(f"{path}: needs a line 'apk /full/path/app-debug.apk' or 'package com.example.app'")
    if not names:
        raise ValueError(f"{path}: has no shot lines")
    return flow


def read_plan(path):
    def unique_fields(pairs):
        fields = dict(pairs)
        if len(fields) != len(pairs):
            raise ValueError(f"{path}: duplicate field in capture plan")
        return fields

    plan = json.loads(path.read_text(), object_pairs_hook=unique_fields)
    if not isinstance(plan, dict) or not plan:
        raise ValueError(f"{path}: list at least one section: {', '.join(RULES)}")
    for section, entry in plan.items():
        where = f"{path}: {section}"
        if section not in RULES or not isinstance(entry, dict) or entry.keys() - {"locales", "screens", "tile"}:
            raise ValueError(f"{where}: expected a supported section with locales, screens and optional tile")
        for field, pattern in (("locales", LOCALE), ("screens", NAME)):
            values = entry.get(field)
            if (not isinstance(values, list) or not values or not all(isinstance(v, str) and pattern.fullmatch(v) for v in values)
                    or len(set(values)) != len(values)):
                raise ValueError(f"{where}: {field} must be a nonempty list of unique valid names")
        if unknown := [locale for locale in entry["locales"] if locale not in PLAY_LOCALES]:
            raise ValueError(f"{where}: not Play listing languages: {', '.join(unknown)}. Run the locales command.")
        screens = entry["screens"]
        _, _, _, low, high = RULES[section]
        if not low <= len(screens) <= high:
            raise ValueError(f"{where}: plan {low}-{high} screens")
        if [name[:2] for name in screens] != sorted({name[:2] for name in screens}):
            raise ValueError(f"{where}: each screen needs a different two-digit prefix in listing order")
        if "tile" in entry and (section != "wear" or entry["tile"] not in screens):
            raise ValueError(f"{where}: tile must name a planned Wear screen")
    return plan


def screen_gaps(expected, actual):
    return [f"{label} {', '.join(sorted(gap))}"
            for label, gap in (("missing", set(expected) - actual), ("unplanned", actual - set(expected))) if gap]


def check_flow(flow, plan, locales=()):
    section = flow["section"]
    if section not in plan:
        raise ValueError(f"{flow['path']}: {section} is outside the capture plan")
    entry = plan[section]
    shots = {name: line for _, line in flow["steps"] if (name := shot_name(line))}
    errors = screen_gaps(entry["screens"], shots.keys())
    tile = entry.get("tile")
    if tile in shots and not shots[tile].startswith("tileshot "):
        errors.append(f"{tile} must use tileshot")
    if outside := set(locales) - set(entry["locales"]):
        errors.append(f"unplanned locales {', '.join(sorted(outside))}")
    if errors:
        raise ValueError(f"{flow['path']} {section}: {'; '.join(errors)}")


# --- Commands.

def cmd_avd(args):
    root = sdk()
    emulator = root / "emulator/emulator"
    existing = run(emulator, "-list-avds").decode().split()
    present = attached()
    targets = list(dict.fromkeys(args.targets))
    started = {}
    for target in targets:
        name, tags = SECTIONS[TARGETS[target][0]]
        adb, serial = device(target)
        if name not in existing:
            run(root / "cmdline-tools/latest/bin/avdmanager", "create", "avd", "-n", name, "-d", name,
                "-k", system_image(root, tags), stdin=b"no\n", timeout=180)
            existing.append(name)
        if serial in present:
            try:
                running = avd_name(adb)
            except ERRORS:
                raise ValueError(f"{serial} is {present[serial]} and does not answer. Ask the operator to close it.")
            if running != name:
                raise ValueError(f"{serial} is running {running}, not {name}. Ask the operator to stop it.")
            if present[serial] == "device":
                continue
            adb("emu", "kill")  # this tool's own emulator, stuck offline since an earlier run: start it fresh
            poll(lambda: serial not in attached(), f"the stuck {target} emulator to close", 60)
        log = STATE / f"playshot-{target}.log"
        process = subprocess.Popen([emulator, "-avd", name, "-port", str(TARGETS[target][1]), "-read-only",
                                    "-no-snapshot-save", "-no-audio"],
                                   stdout=log.open("wb"), stderr=subprocess.STDOUT, start_new_session=True)
        started[target] = (process, log)
    failed = 0
    for target in targets:  # all emulators boot at the same time; wait for each in turn
        adb, serial = device(target)
        name = SECTIONS[TARGETS[target][0]][0]
        process, log = started.get(target, (None, None))

        def booted():
            if process and process.poll() is not None:
                text = log.read_text(errors="replace")
                if "Another emulator instance is running" in text:
                    raise RuntimeError(f"{name} is already open without -read-only, so a second copy cannot start. "
                                       f"Ask the operator to close that emulator, then run avd again.")
                raise RuntimeError(f"The emulator exited. Log: {log}")
            return adb("shell", "getprop", "sys.boot_completed", timeout=10).strip() == b"1"

        try:
            poll(booted, f"{target} to boot", 420)
            adb("shell", "wm user-rotation lock 0; input keyevent KEYCODE_WAKEUP; wm dismiss-keyguard; " + DEMO)
        except ERRORS as exc:
            failed += 1
            say(f"FAIL {target} {exc}")
            continue
        if process:  # a fresh emulator starts a fresh budget and recording
            budget(serial, "reset")
            (STATE / f"playshot-flow-{serial}.json").unlink(missing_ok=True)
        say(f"READY {target} avd={name} serial={serial}")
    return 1 if failed else 0


def cmd_app(args):
    adb, serial = require(args.target)
    section = TARGETS[args.target][0]
    package = install(adb, args.apk, args.package) if args.apk else args.package
    if not package:
        raise ValueError("Pass --apk or --package")
    info = prepare(adb, section, package, args.locale, args.theme)
    record(serial, start={"section": section, "package": package, "locale": args.locale,
                          "apk": str(args.apk.resolve()) if args.apk else None, "steps": []})
    say(f"READY {args.target} package={package} versionCode={info['versionCode']} "
        f"versionName={info['versionName']} locale={args.locale} theme={args.theme}")


def cmd_ui(args):
    adb, serial = require(args.target)
    ctx = context(args.target, adb, serial)
    window = front(adb)
    found, scrolls, _ = screen(adb)
    say(f"SCREEN {args.target} app={ctx.package} focused={window} locale={ctx.locale or '-'}")
    if found:
        say(listing(found, meanings(table_for(ctx), ctx.locale) if ctx.locale else {}))
    else:
        say(f"WARN no text labels here. Use do {args.target} tapxy X Y only if you can see the screen.")
    if scrolls:
        say(f"MORE this screen scrolls: do {args.target} tap LABEL searches below; swipe up shows more labels")


def cmd_do(args):
    adb, serial = require(args.target)
    line = " ".join(args.step).strip()
    if line.partition(" ")[0] not in STEPS:
        raise ValueError(f"do runs one step: {', '.join(STEPS)}. Capture with shot.")
    line = step(context(args.target, adb, serial), line)
    record(serial, line=line)
    say(f"PASS {args.target} {line}")


def cmd_shot(args):
    adb, serial = require(args.target)
    ctx = context(args.target, adb, serial, package=args.package, out=args.out, replace=args.replace)
    if args.tile:
        tileshot(ctx, args.name, args.tile)
        record(serial, line=f"tileshot {args.name} {args.tile}")
    else:
        capture(ctx, args.name)
        record(serial, line=f"shot {args.name}")


def cmd_flow(args):
    _, serial = device(args.target)
    flow = recorded(serial)
    steps = list(flow["steps"]) if flow else []
    while steps and not shot_name(steps[-1]):
        steps.pop()  # steps after the last shot change nothing
    if not steps:
        raise ValueError(f"No screenshots recorded on {args.target} yet. Run app, then ui, do and shot.")
    source = f"apk {flow['apk']}" if flow["apk"] else f"package {flow['package']}"
    text = "\n".join([f"# Recorded on {args.target} in {flow['locale']}.", f"section {flow['section']}",
                      source, *steps]) + "\n"
    saved = read_flow(args.save, text)
    if plan := getattr(args, "plan", None):
        check_flow(saved, read_plan(plan))
    args.save.parent.mkdir(parents=True, exist_ok=True)
    args.save.write_text(text)
    shots = sum(bool(shot_name(s)) for s in steps)
    say(f"PASS saved {args.save}: {len(steps)} steps, {shots} screenshots")


def cmd_run(args):
    output(args.out)
    plan_path = getattr(args, "plan", None)
    plan = read_plan(plan_path) if plan_path else None
    locales = list(dict.fromkeys(args.locales))
    if unknown := [locale for locale in locales if locale not in PLAY_LOCALES]:
        raise ValueError(f"Not Play listing languages: {', '.join(unknown)}. Use codes such as en-US, da-DK or es-419;"
                         " the locales command maps resource folders.")
    flows = {}
    for path in args.flows:
        flow = read_flow(path)
        if plan is not None:
            check_flow(flow, plan, locales)
        if flow["section"] in flows:
            raise ValueError(f"Two flows for {flow['section']}. Pass one flow per section.")
        flows[flow["section"]] = flow
    jobs = []
    for target in dict.fromkeys(args.targets):
        if TARGETS[target][0] not in flows:
            raise ValueError(f"No flow for {target} (a {TARGETS[target][0]} emulator)")
        jobs.append((target, flows[TARGETS[target][0]]))
    for section, flow in flows.items():
        if not any(TARGETS[target][0] == section for target, _ in jobs):
            raise ValueError(f"No --targets for {flow['path'].name} (section {section})")
    for target, _ in jobs:
        require(target)
    todo = {section: queue.Queue() for section in flows}
    for pending in todo.values():
        for locale in locales:
            pending.put(locale)
    tries, done, failed, written, lock = {}, [], [], set(), threading.Lock()

    def worker(target, flow):
        adb, serial = device(target)
        budget(serial, "reset")
        try:
            package = install(adb, Path(flow["apk"]), flow["package"]) if flow["apk"] else flow["package"]
        except ERRORS as exc:
            say(f"FAIL {target} cannot install {flow['apk']}: {exc}")
            return
        ctx = context(target, adb, serial, package=package, locale="", out=args.out, replace=args.replace)
        ctx.written = written
        while True:
            try:
                locale = todo[flow["section"]].get_nowait()
            except queue.Empty:
                return
            ctx.locale, number, line = locale, 0, "app"
            try:
                prepare(adb, ctx.section, package, locale, args.theme)
                for number, line in flow["steps"]:
                    step(ctx, line)
                done.append((flow["section"], locale))
                say(f"PASS {target} {locale} {flow['path'].name} finished")
            except ERRORS as exc:
                try:
                    alive = attached().get(serial) == "device"
                except ERRORS:
                    alive = False
                if not alive:  # a lost emulator must not use up the other emulators' locales
                    todo[flow["section"]].put(locale)
                    say(f"FAIL {target} stopped answering at {locale}; leaving its locales to the other emulators: {exc}")
                    return
                with lock:
                    tries[flow["section"], locale] = tries.get((flow["section"], locale), 0) + 1
                    again = tries[flow["section"], locale] < 2
                if again:  # one automatic retry from a fresh app start; the model never loops on it
                    say(f"WARN {target} {locale} line {number} ({line}) failed; retrying once: {exc}")
                    todo[flow["section"]].put(locale)
                else:
                    failed.append((flow["section"], locale, number))
                    say(f"FAIL {target} {locale} line {number} ({line}): {exc}")

    threads = [threading.Thread(target=worker, args=job) for job in jobs]
    for thread in threads:
        thread.start()
    for thread in threads:
        thread.join()
    code = 0
    for section, flow in flows.items():
        finished = {locale for s, locale in done if s == section}
        failures = {locale: f"line {number}" for s, locale, number in failed if s == section}
        bad = [f"{locale} ({failures.get(locale, 'not finished')})" for locale in locales if locale not in finished]
        code |= bool(bad)
        say(f"{'FAIL' if bad else 'PASS'} run {flow['path'].name}: {len(finished)} of {len(locales)} locales finished"
            + (f"; not finished: {', '.join(bad)}" if bad else ""))
    return code


def check_image(image, group, plan):
    data = image.read_bytes()
    try:
        errors = problems(group.name, *png_header(data), len(data))
    except ValueError as exc:
        errors = [str(exc)]
    meta = image.with_suffix(".json")
    if not meta.is_file():
        return {}, errors + ["no .json next to it; capture it with shot"]
    try:
        record_ = json.loads(meta.read_text())
        if not isinstance(record_, dict) or not str(record_.get("versionCode")).isdigit():
            raise ValueError("missing or invalid versionCode")
    except (ValueError, OSError) as exc:
        return {}, errors + [f"invalid capture metadata ({exc}); recapture it"]
    if record_.get("sha256") != hashlib.sha256(data).hexdigest():
        errors.append("image changed after capture; recapture it")
    if plan is not None:
        if record_.get("locale") != group.parent.name or record_.get("section") != group.name:
            errors.append("capture locale or section does not match its folder; recapture it")
        if not isinstance(record_.get("package"), str) or not record_["package"]:
            errors.append("missing capture package; recapture it")
        if image.stem == plan.get("tile") and record_.get("tile") is not True:
            errors.append("planned Tile must be captured with --tile")
    return record_, errors


def cmd_check(args):
    root = output(args.out)
    plan_path = getattr(args, "plan", None)
    plan = read_plan(plan_path) if plan_path else None
    groups = (sorted(root / locale / section for section, entry in plan.items() for locale in entry["locales"])
              if plan else sorted(p for p in root.glob("*/*") if p.is_dir() and p.name in RULES))
    failures = pending = 0
    names, builds = {}, {}
    if plan is None:
        say("WARN format-only check; pass --plan to verify required screens and locales")
    if not groups:
        say(f"FAIL no <locale>/<section> folders under {args.out}")
        return 1
    for group in groups:
        where = f"{group.parent.name}/{group.name}"
        images = sorted(group.glob("*.png"))
        stems = {image.stem for image in images}
        _, _, _, low, high = RULES[group.name]
        errors, versions = [], set()
        entry = plan[group.name] if plan else None
        if entry is not None:
            errors.extend(screen_gaps(entry["screens"], stems))
            for orphan in sorted({meta.stem for meta in group.glob("*.json")} - stems):
                errors.append(f"{orphan}.json has no PNG")
        for image in images:
            try:
                record_, found = check_image(image, group, entry)
            except OSError as exc:
                record_ = {}
                found = [str(exc)]
            if record_:
                versions.add(str(record_["versionCode"]))
                pending += record_.get("visual_review") == "pending"
                if entry is not None and not found:
                    builds.setdefault(group.name, set()).add((record_["package"], str(record_["versionCode"])))
            errors += [f"{image.name}: {problem}" for problem in found]
        if entry is None and not low <= len(images) <= high:
            errors.append(f"has {len(images)} images; Play needs {low}-{high}")
        if len(versions) > 1:
            errors.append(f"mixes versionCodes {sorted(map(str, versions))}; recapture the set from one build")
        for error in errors:
            say(f"FAIL {where} {error}")
        failures += len(errors)
        if not errors:
            say(f"PASS {where} {len(images)} images versionCode={next(iter(versions))}")
        if group.name == "phone" and len(images) < 4:
            say(f"WARN {where} Play promotion formats need 4+ phone screenshots")
        if group.is_dir():
            for extra in sorted(p.name for p in group.iterdir() if not p.name.startswith(".") and (p.is_dir() or p.suffix not in (".png", ".json"))):
                say(f"WARN {where} has {extra}, which is not a screenshot; move it out before upload")
        if plan is None:
            names.setdefault(group.name, {})[group.parent.name] = stems
    for section, by_locale in names.items():
        every = set().union(*by_locale.values())
        for locale, have in sorted(by_locale.items()):
            if every - have:
                say(f"WARN {locale}/{section} is missing {', '.join(sorted(every - have))}, which other locales have")
    for section, seen in builds.items():
        if len(seen) > 1:
            failures += 1
            builds_text = ", ".join(f"{package}@{version_code}" for package, version_code in sorted(seen))
            say(f"FAIL {section} mixes app builds across planned captures: {builds_text}")
    if plan is not None and not failures:
        total = sum(len(entry["screens"]) * len(entry["locales"]) for entry in plan.values())
        say(f"PASS coverage {len(groups)} planned locale/section sets, {total} screenshots")
    if pending:
        say(f"REVIEW {pending} images need a human to look at them before upload")
    return 1 if failures else 0


def cmd_locales(args):
    """Map every string resource folder under the given res directories to its Play listing code."""
    folders = sorted({path.parent.name for res in args.res for path in res.glob("values*/strings*.xml")})
    if not folders:
        raise ValueError(f"No values*/strings*.xml under {' '.join(map(str, args.res))}")
    asks = 0
    for folder in folders:
        code, reason = play_locale(folder)
        if code:
            say(f"PASS {folder} -> {code}" + (" (default strings; confirm they are English)" if folder == "values" else ""))
        elif reason != "no language qualifier":
            asks += 1
            say(f"REVIEW {folder}: {reason}. Ask the operator.")
    return 1 if asks else 0


def cmd_stop(args):
    present = attached()
    for target in dict.fromkeys(args.targets):
        adb, serial = device(target)
        name = SECTIONS[TARGETS[target][0]][0]
        if serial not in present:
            say(f"PASS {target} was not running")
            continue
        if avd_name(adb) != name:  # never stop an emulator this tool did not start
            say(f"WARN {serial} runs {avd_name(adb)}, not {name}; left running")
            continue
        adb("emu", "kill")
        say(f"PASS {target} {serial} shut down")


def cmd_adb(args):
    adb, _ = require(args.target)
    sys.stdout.buffer.write(adb(*args.adb_args, timeout=120))


def main():
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    commands = parser.add_subparsers(dest="command", required=True)
    target = dict(choices=TARGETS, metavar="TARGET")
    shot_target = dict(choices=[t for t, (s, _) in TARGETS.items() if s in RULES], metavar="TARGET")
    avd = commands.add_parser("avd", help="create if needed, start and boot emulators; several start together")
    avd.add_argument("targets", nargs="+", **target)
    app = commands.add_parser("app", help="install (optional), set locale and theme, open the app, start recording")
    app.add_argument("target", **target)
    app.add_argument("--apk", type=Path)
    app.add_argument("--package")
    app.add_argument("--locale", required=True, choices=sorted(PLAY_LOCALES), metavar="LOCALE",
                     help="Play language code, e.g. en-US, da-DK, es-419")
    app.add_argument("--theme", required=True, choices=("light", "dark"))
    commands.add_parser("ui", help="list on-screen labels with tap positions").add_argument("target", **target)
    do = commands.add_parser("do", help="run one step: " + ", ".join(STEPS))
    do.add_argument("target", **target)
    do.add_argument("step", nargs=argparse.REMAINDER)
    shot = commands.add_parser("shot", help="capture, convert, validate and save one screenshot")
    shot.add_argument("target", **shot_target)
    shot.add_argument("package")
    shot.add_argument("name", help="order and screen, e.g. 01-home")
    shot.add_argument("--out", type=Path, required=True)
    shot.add_argument("--replace", action="store_true")
    shot.add_argument("--tile", metavar="TILE_CLASS", help="wear only: show this Tile service and capture it")
    flow = commands.add_parser("flow", help="save the steps recorded on an emulator as a flow file")
    flow.add_argument("target", **target)
    flow.add_argument("--save", type=Path, required=True)
    replay = commands.add_parser("run", help="replay flow files for many locales on many emulators at once")
    replay.add_argument("flows", nargs="+", type=Path)
    replay.add_argument("--targets", nargs="+", required=True, **shot_target)
    replay.add_argument("--locales", nargs="+", required=True)
    replay.add_argument("--out", type=Path, required=True)
    replay.add_argument("--theme", default="light", choices=("light", "dark"))
    replay.add_argument("--replace", action="store_true")
    check = commands.add_parser("check", help="check screenshot files and planned screen and locale coverage")
    check.add_argument("out", type=Path)
    for command in (flow, replay, check):
        command.add_argument("--plan", type=Path, help="JSON file with required locales and screens per section")
    locales = commands.add_parser("locales", help="map an app's string resource folders to Play listing codes")
    locales.add_argument("res", nargs="+", type=Path, help="res directory, e.g. app/src/main/res")
    stop = commands.add_parser("stop", help="shut down emulators this tool started")
    stop.add_argument("targets", nargs="+", **target)
    passthrough = commands.add_parser("adb", help="run an adb command on a target's emulator")
    passthrough.add_argument("target", **target)
    passthrough.add_argument("adb_args", nargs=argparse.REMAINDER)
    args = parser.parse_args()
    serial = f"emulator-{TARGETS[args.target][1]}" if getattr(args, "target", None) in TARGETS else None
    budgeted = args.command in ("do", "ui", "shot", "adb")
    try:
        if budgeted:
            spend(serial, args.target, " ".join(sys.argv[1:]))
        code = globals()[f"cmd_{args.command}"](args) or 0
    except Stop as exc:
        say(f"STOP {exc}")
        parser.exit(2)
    except ERRORS as exc:
        if budgeted:
            budget(serial, "fails")
        say(f"FAIL {exc}")
        parser.exit(1)
    sys.exit(code)


if __name__ == "__main__":
    main()
