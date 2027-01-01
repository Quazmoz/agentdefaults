#!/usr/bin/env python3
"""Find the listing languages an app's Play screenshot set is missing, and put new ones where that set lives.

Built for small local models, like playshot.py. Every result line starts with PASS, WARN, REVIEW or FAIL,
or with COMPLETE, PARTIAL or MISSING for one language.

  find  --repo REPO
        list the localized screenshot sets in the app repository, per section
  plan  --repo REPO --section wear --work WORK/APP [--folder TEMPLATE] [--locales ...] [--res DIR ...]
        pick the section's set, sort every required language into COMPLETE, PARTIAL or MISSING, and write
        WORK/APP/wear-plan.json (a playshot capture plan with only the MISSING languages) and WORK/APP/wear-place.json
  place WORK/APP/wear-place.json --stage STAGE [--locales ...]
        copy finished playshot sets from STAGE into the set's own folder in the repository, for MISSING languages
        only, named like the reference language's files. The copied files are listed in WORK/APP/placed.txt.

A set is every folder with images whose path has one Play language folder, such as play-store/screenshots/de-DE/wear
or play-store/screenshots/wear/de-DE. Its template puts {locale} in place of the language. Folders named raw, qa,
drafts, old, scratch and similar are not sets. A folder that already holds an image is never written to.
"""

import argparse
import hashlib
import json
import os
import re
import shutil
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from playshot import NAME, PLAY_LOCALES, RULES, play_locale, read_plan  # noqa: E402

IMAGES = {".png", ".jpg", ".jpeg"}
SKIP = {"build", "node_modules", "intermediates", "raw", "qa", "draft", "drafts", "tmp", "temp", "old", "archive",
        "archived", "backup", "backups", "candidates", "rejected", "unused", "scratch"}
VERSIONED = re.compile(r"\d+\.\d+")
DEFAULT = "play-store/screenshots/{locale}/%s"


class Review(Exception):
    """The operator has to decide; the tool will not guess."""


def say(line):
    print(line, flush=True)


def images(folder):
    return sorted(p for p in folder.iterdir() if p.suffix.lower() in IMAGES) if folder.is_dir() else []


def sets(repo):
    """{template: {locale: image count}} for every folder with images under exactly one Play language folder."""
    found = {}
    for root, dirs, files in os.walk(repo):
        dirs[:] = sorted(d for d in dirs if not d.startswith(".") and d.lower() not in SKIP)
        parts = Path(root).relative_to(repo).parts
        spots = [i for i, part in enumerate(parts) if part in PLAY_LOCALES]
        count = sum(Path(f).suffix.lower() in IMAGES for f in files)
        if count and len(spots) == 1:
            template = "/".join("{locale}" if i == spots[0] else part for i, part in enumerate(parts))
            found.setdefault(template, {})[parts[spots[0]]] = count
    return found


def sections_of(template):
    """Sections a template names: a folder called wear, wear-os, wearScreenshots or phone-screenshots counts."""
    parts = template.split("/")
    return [s for s in RULES if any(p == s or (p.startswith(s) and not p[len(s)].islower()) for p in parts)]


def is_tile(image):
    meta = image.with_suffix(".json")
    return meta.is_file() and json.loads(meta.read_text()).get("tile") is True


def plan_name(stem):
    """playshot screen name for a file name: 01_Home -> 01-home, tv-01-home -> 01-home."""
    return re.sub(r"^[^0-9]+(?=\d)", "", re.sub(r"[^a-z0-9]+", "-", stem.lower())).strip("-")


def pick(found, section, folder):
    if folder:
        parts = Path(folder).parts
        if folder.count("{locale}") != 1 or Path(folder).is_absolute() or ".." in parts:
            raise ValueError("--folder must be a path inside the repository with one {locale}, "
                             f"like {DEFAULT % section}")
        return folder, found.get(folder, {})
    mine = sorted(((len(locales), t) for t, locales in found.items() if section in sections_of(t)), reverse=True)
    if not mine:
        loose = [t for t in found if not sections_of(t)]
        if loose:
            raise Review(f"no {section} set, but {', '.join(sorted(loose))} names no section. "
                         f"Ask the operator which folder holds {section} screenshots, then pass it with --folder")
        say(f"WARN no screenshot sets in the repository; using {DEFAULT % section}")
        return DEFAULT % section, {}
    if len(mine) > 1 and mine[0][0] == mine[1][0]:
        tied = ", ".join(t for n, t in mine if n == mine[0][0])
        raise Review(f"{section} sets with {mine[0][0]} languages each: {tied}. Ask the operator which is current, "
                     "then pass it with --folder")
    template = mine[0][1]
    if any(VERSIONED.search(part) for part in template.split("/")):
        raise Review(f"{template} is a versioned folder. Ask the operator where this build's screenshots go, "
                     "then pass that folder with --folder")
    for _, other in mine[1:]:
        say(f"WARN ignoring the smaller {section} set {other} ({len(found[other])} languages)")
    return template, found[template]


def nearby(repo, template, name):
    """A file such as capture-plan.json or wear.flow next to the set: in the folder above {locale} or its parent."""
    base = Path(template.split("{locale}")[0] or ".")
    for folder in (base, base.parent):
        if (repo / folder / name).is_file():
            return repo / folder / name
    return None


def module_of(repo, section, flow):
    if flow:
        apk = next((line[4:].strip() for line in flow.read_text().splitlines() if line.startswith("apk ")), "")
        if apk.startswith(f"{repo}/"):
            parts = Path(apk).relative_to(repo).parts
            return "/".join(parts[:parts.index("build")]) if "build" in parts[1:] else parts[0]
    apps = []
    for gradle in sorted(repo.glob("*/build.gradle*")):
        manifest = gradle.parent / "src/main/AndroidManifest.xml"
        if "android.application" not in gradle.read_text(errors="replace") or not manifest.is_file():
            continue
        text = manifest.read_text(errors="replace")
        watch = "android.hardware.type.watch" in text
        if {"wear": watch, "tv": "android.software.leanback" in text}.get(section, not watch):
            apps.append(gradle.parent.name)
    return apps[0] if len(apps) == 1 else None


def cmd_find(args):
    repo = args.repo.resolve()
    found = sets(repo)
    for section in RULES:
        for template, locales in sorted(found.items(), key=lambda item: (-len(item[1]), item[0])):
            if section in sections_of(template):
                say(f"PASS set {section} {template} {len(locales)} languages: {' '.join(sorted(locales))}")
    for template in sorted(t for t in found if not sections_of(t)):
        say(f"WARN {template} names no section ({len(found[template])} languages); "
            "ask the operator which section it holds")
    if not found:
        say("WARN no localized screenshot sets in this repository")
    return 0


def cmd_plan(args):
    repo, section = args.repo.resolve(), args.section
    if not repo.is_dir():
        raise ValueError(f"{repo} is not a folder")
    template, present = pick(sets(repo), section, args.folder)
    reference = "en-US" if "en-US" in present else max(sorted(present), key=present.get, default=None)
    ref_folder = repo / template.replace("{locale}", reference) if reference else None
    ref_images = images(ref_folder) if ref_folder else []
    say(f"PASS folder {section} {template} ({len(present)} languages; reference {reference or 'none'})")

    plan_file = nearby(repo, template, "capture-plan.json")
    planned = json.loads(plan_file.read_text()).get(section, {}) if plan_file else {}
    tile = args.tile or planned.get("tile")
    if args.screens:
        screens, source = list(args.screens), "--screens"
    elif planned.get("screens"):
        screens, source = list(planned["screens"]), str(plan_file.relative_to(repo))
    elif ref_images:
        screens, source = [plan_name(p.stem) for p in ref_images], f"{reference} files"
        tile = tile or next((plan_name(p.stem) for p in ref_images if is_tile(p)), None)
        if section == "wear" and not tile:
            tile = next((s for s in screens if "tile" in s.split("-")), None)
    else:
        raise Review(f"no screen list for {section}: no capture-plan.json and no reference images. "
                     "Ask the operator for the screen names, then pass them with --screens")
    prefixes = [s[:2] for s in screens]
    if not all(NAME.fullmatch(s) for s in screens) or prefixes != sorted(set(prefixes)):
        raise Review(f"screen names from {source} are not two-digit, kebab-case and in order: {' '.join(screens)}. "
                     "Ask the operator for the screen names, then pass them with --screens")
    stems = [p.stem for p in ref_images]

    def stem_for(screen):
        same = [s for s in stems if s == screen] or [s for s in stems if plan_name(s) == screen] \
            or [s for s in stems if s[:2] == screen[:2]]
        return same[0] if len(same) == 1 else screen

    names = {screen: stem_for(screen) for screen in screens}
    sidecars = any(p.with_suffix(".json").is_file() for p in ref_images)
    say(f"PASS screens {' '.join(screens)} (from {source}" + (f"; Tile {tile}" if tile else "") + ")")
    for screen in screens:
        if {"complication", "watchface"} & set(screen.split("-")) or "watch-face" in screen:
            say(f"WARN {screen} looks like a complication or watch face, which playshot cannot capture. "
                "Run plan again with --screens without it, and report it.")

    flow = nearby(repo, template, f"{section}.flow")
    say(f"PASS flow {flow}" if flow else f"WARN no saved {section}.flow next to the set; record one in en-US")
    module = args.module or module_of(repo, section, flow)
    say(f"PASS module {module}" if module else f"WARN cannot tell the {section} app module; pass --module")

    if args.locales:
        required, source = list(dict.fromkeys(args.locales)), "--locales"
    else:
        found = set(present) | set(planned.get("locales", []))
        sources = ["the set"] + (["capture-plan.json"] if planned.get("locales") else [])
        res_dirs = args.res or ([repo / module / "src/main/res"] if module else [])
        for res in res_dirs:
            if not res.is_dir():
                raise ValueError(f"{res} is not a folder; pass --module or --res")
            sources.append(str(res))
            for folder in sorted({p.parent.name for p in res.glob("values*/strings*.xml")}):
                code, reason = play_locale(folder)
                if code:
                    found.add(code)
                elif reason != "no language qualifier":
                    say(f"REVIEW {res}/{folder}: {reason}. Not captured; ask the operator.")
        required, source = sorted(found), ", ".join(sources)
        if not res_dirs:
            say("WARN no res folder, so the app's translations were not counted; pass --module or --res")
    if unknown := [code for code in required if code not in PLAY_LOCALES]:
        raise ValueError(f"not Play listing languages: {' '.join(unknown)}")
    say(f"PASS languages {len(required)} required (from {source})")

    missing = []
    for locale in required:
        have = {p.stem for p in images(repo / template.replace("{locale}", locale))}
        lacking = [s for s in screens if names[s] not in have and s not in have]
        if not have:
            missing.append(locale)
            say(f"MISSING {locale}/{section}")
        elif lacking:
            say(f"PARTIAL {locale}/{section} lacks {' '.join(lacking)}; left alone")
        else:
            say(f"COMPLETE {locale}/{section}")
    if not missing:
        say(f"PASS nothing missing for {section}")
        return 0
    args.work.mkdir(parents=True, exist_ok=True)
    plan_path, place_path = args.work / f"{section}-plan.json", args.work / f"{section}-place.json"
    entry = {"locales": missing, "screens": screens, **({"tile": tile} if tile else {})}
    plan_path.write_text(json.dumps({section: entry}, indent=2) + "\n")
    read_plan(plan_path)  # playshot's own rules: counts, prefixes, Tile
    place_path.write_text(json.dumps({"repo": str(repo), "section": section, "folder": template, "names": names,
                                      "sidecars": sidecars, "locales": missing}, indent=2) + "\n")
    say(f"PASS wrote {plan_path} and {place_path}: {section} missing {' '.join(missing)}")
    return 0


def cmd_place(args):
    place = json.loads(args.place.read_text())
    repo, section, names = Path(place["repo"]).resolve(), place["section"], place["names"]
    locales = list(dict.fromkeys(args.locales or place["locales"]))
    if outside := [code for code in locales if code not in place["locales"]]:
        raise ValueError(f"{' '.join(outside)} not missing in {args.place}; only missing languages are placed")
    listed = args.place.parent / "placed.txt"
    done = set(listed.read_text().splitlines()) if listed.is_file() else set()
    placed = 0
    for locale in locales:
        source = args.stage / locale / section
        target = (repo / place["folder"].replace("{locale}", locale)).resolve()
        try:
            if repo not in target.parents:
                raise ValueError(f"{target} is outside {repo}")
            if images(target):
                raise ValueError(f"{target} already has screenshots; left alone")
            copies = []
            for screen, stem in names.items():
                image, meta = source / f"{screen}.png", source / f"{screen}.json"
                record = json.loads(meta.read_text())
                if (record.get("sha256") != hashlib.sha256(image.read_bytes()).hexdigest()
                        or record.get("locale") != locale or record.get("section") != section):
                    raise ValueError(f"{image} does not match its .json; capture it again")
                copies.append((image, target / f"{stem}.png"))
                if place["sidecars"]:
                    copies.append((meta, target / f"{stem}.json"))
            if taken := [str(dst) for _, dst in copies if dst.exists()]:
                raise ValueError(f"{', '.join(taken)} already exists; left alone")
        except (OSError, ValueError) as exc:
            say(f"FAIL {locale} {exc}")
            continue
        try:
            target.mkdir(parents=True, exist_ok=True)
            for src, dst in copies:
                shutil.copyfile(src, dst)
                if dst.read_bytes() != src.read_bytes():
                    raise ValueError(f"copy of {src} to {dst} differs")
        except (OSError, ValueError) as exc:
            for _, dst in copies:  # none existed before this loop
                dst.unlink(missing_ok=True)
            say(f"FAIL {locale} {exc}")
            continue
        done.update(dst.relative_to(repo).as_posix() for _, dst in copies)
        placed += 1
        say(f"PASS placed {locale} -> {target.relative_to(repo)} ({len(names)} screenshots)")
    listed.write_text("".join(f"{path}\n" for path in sorted(done)))
    word = "PASS" if placed == len(locales) else "FAIL"
    say(f"{word} place {placed} of {len(locales)} languages; files to commit: {listed}")
    return 0 if placed == len(locales) else 1


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    commands = parser.add_subparsers(dest="command", required=True)
    find = commands.add_parser("find", help="list the localized screenshot sets in an app repository")
    find.add_argument("--repo", type=Path, required=True)
    plan = commands.add_parser("plan", help="sort required languages and write the plan for the missing ones")
    plan.add_argument("--repo", type=Path, required=True)
    plan.add_argument("--section", required=True, choices=RULES)
    plan.add_argument("--work", type=Path, required=True, help="this app's work folder, outside the repository")
    plan.add_argument("--folder", help="set template inside the repository, e.g. play-store/screenshots/{locale}/wear")
    plan.add_argument("--locales", nargs="+", help="exact required languages (Play codes); default: found ones")
    plan.add_argument("--res", nargs="+", type=Path, help="res folders whose translations count as required")
    plan.add_argument("--module", help="app module for this section, e.g. app or wear")
    plan.add_argument("--screens", nargs="+", help="screen names, e.g. 01-home 02-list")
    plan.add_argument("--tile", help="the screen that is a Wear Tile")
    place = commands.add_parser("place", help="copy finished missing languages into the repository's set")
    place.add_argument("place", type=Path, help="WORK/APP/SECTION-place.json from plan")
    place.add_argument("--stage", type=Path, required=True, help="the --out folder playshot captured into")
    place.add_argument("--locales", nargs="+", help="place only these languages")
    args = parser.parse_args(argv)
    try:
        return {"find": cmd_find, "plan": cmd_plan, "place": cmd_place}[args.command](args)
    except Review as exc:
        say(f"REVIEW {exc}")
    except (OSError, ValueError, KeyError, TypeError, AttributeError) as exc:
        say(f"FAIL {exc}")
    return 1


if __name__ == "__main__":
    sys.exit(main())
