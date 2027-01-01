#!/usr/bin/env python3
"""Read-only privacy inventory review. No Android SDK or extra Python packages required."""
import argparse
from collections import Counter
import json
from pathlib import Path
import re
import xml.etree.ElementTree as ET

ANDROID = "{http://schemas.android.com/apk/res/android}"
TOOLS = "{http://schemas.android.com/tools}"
COMPONENTS = {"activity", "activity-alias", "service", "receiver", "provider"}
BIND_ATTRIBUTES = {"permission", "readPermission", "writePermission"}
PERMISSIONS = {"uses-permission", "uses-permission-sdk-23", "uses-permission-sdk-m"}
FORMAT = re.compile(r"%(?:\d+\$)?[-#+ 0,(]*\d*(?:\.\d+)?[tT]?[a-zA-Z%]")


def manifest_entries(path):
    root = ET.parse(path).getroot()
    if root.tag != "manifest":
        raise ValueError("expected Android manifest")
    # A source manifest with merge markers or unresolved placeholders is not
    # trustworthy evidence of the merged release permission set.
    if any(key.startswith(TOOLS) or "${" in value
           for node in root.iter() for key, value in node.attrib.items()):
        raise ValueError("manifest contains unresolved merge directives or placeholders")
    declarations = {
        (node.tag, tuple(sorted(node.attrib.items())))
        for node in root if node.tag in PERMISSIONS
    }
    names = {dict(attrs)[ANDROID + "name"] for _, attrs in declarations}
    if any(not name.strip() for name in names):
        raise ValueError("empty permission name")
    # Component-protection permissions are not requested app permissions.
    # Keep them separate from names while detecting changes in their bindings.
    for node in root.findall("./application/*"):
        if node.tag not in COMPONENTS:
            continue
        binding = tuple(sorted((key, value) for key, value in node.attrib.items()
                               if key in {ANDROID + attr for attr in BIND_ATTRIBUTES}))
        if binding:
            declarations.add(("protected:" + node.tag,
                              ((ANDROID + "name", node.attrib[ANDROID + "name"]),) + binding))
    return declarations, names


def review(root, inventory, manifests, previous_manifests, dependencies, previous_dependencies):
    root = root.resolve()  # local_path() compares resolved paths; macOS temp dirs are symlinks
    findings = []
    def record(level, scope, message):
        findings.append((level, scope, message))

    def local_path(value):
        path = (root / value).resolve()
        if not path.is_relative_to(root):
            raise ValueError("path is outside app root")
        return path

    if inventory.get("schema_version") != 1 or not isinstance(inventory.get("variants"), list):
        raise ValueError("expected a v1 inventory with variants")
    ids = [v["id"] for v in inventory["variants"]]
    if not ids or len(set(ids)) != len(ids):
        raise ValueError("variant IDs must be nonempty and unique")
    for provided in (manifests, previous_manifests, dependencies, previous_dependencies):
        if set(provided) - set(ids):
            raise ValueError("artifact argument references an unknown variant")
    for variant in inventory["variants"]:
        scope = variant["id"]
        if variant.get("verification_status") != "runtime_verified":
            record("UNVERIFIED", scope, "runtime behavior requires separate evidence")
        if not variant.get("source_revision"):
            record("UNVERIFIED", scope, "source revision is missing")
        for field, value in variant.items():
            if not isinstance(value, dict):
                continue
            if value.get("status") in ("unknown", "unverified"):
                record("UNVERIFIED", scope, field)
            for reference in value.get("evidence", []):
                if "://" in reference:
                    record("UNVERIFIED", scope, field + ": external reference not fetched")
                    continue
                try:
                    if not local_path(reference).exists():
                        record("REVIEW", scope, field + ": missing local evidence path " + reference)
                except ValueError:
                    record("REVIEW", scope, field + ": evidence outside app root")
        catalogs = []
        paths = set()
        for entry in variant.get("disclosure_resources", []):
            try:
                path = local_path(entry["path"])
                if path in paths:
                    record("REVIEW", scope, entry["path"] + ": duplicate inventory catalog reference")
                paths.add(path)
                if path.suffix != ".xml":
                    record("UNVERIFIED", scope, entry["path"] + ": native catalog review required")
                    continue
                document = ET.parse(path).getroot()
                if document.tag != "resources":
                    raise ValueError("expected resources root")
                values = {}
                counts = Counter()
                for node in document.findall("string"):
                    name = node.get("name")
                    counts[name] += 1
                    values[name] = "".join(node.itertext()).strip()
                for key in entry["keys"]:
                    if counts[key] != 1 or not values.get(key):
                        record("REVIEW", scope, entry["path"] + ": missing, empty or duplicate " + key)
                catalogs.append((path, {k: values[k] for k in entry["keys"] if values.get(k)}))
            except (OSError, ValueError, ET.ParseError):
                record("REVIEW", scope, entry["path"] + ": cannot read resource catalog")
        # Merge split resource catalogs by locale directory. Check the complete
        # inventoried key set, not only the keys a translation happens to list.
        by_locale = {}
        for path, values in catalogs:
            locale = path.parent.name
            entries = by_locale.setdefault(locale, {})
            for key, value in values.items():
                if key in entries:
                    record("REVIEW", scope, locale + ": duplicate inventoried string " + key)
                entries[key] = value
        base = by_locale.get("values", {})
        for locale, values in by_locale.items():
            if locale == "values":
                continue
            for key in sorted(set(base) - set(values)):
                record("REVIEW", scope, locale + ": missing inventoried default key " + key)
            for key, value in values.items():
                if key not in base or Counter(FORMAT.findall(value)) != Counter(FORMAT.findall(base[key])):
                    record("REVIEW", scope, locale + ": default/format mismatch for " + key)
        if not catalogs:
            record("UNVERIFIED", scope, "Android resource check not applicable or no readable catalogs")
        expected = variant.get("release_manifest", {})
        if expected.get("status") == "verified":
            if not isinstance(expected.get("permissions"), list) or not expected.get("evidence"):
                record("REVIEW", scope, "verified manifest baseline lacks permission list or evidence")
        elif expected.get("permissions") is not None:
            record("REVIEW", scope, "unverified manifest must not assert a release permission list")
        if scope not in manifests:
            record("UNVERIFIED", scope, "current merged release manifest not supplied")
        else:
            try:
                current, names = manifest_entries(manifests[scope])
                if expected.get("status") != "verified" or expected.get("permissions") is None:
                    record("UNVERIFIED", scope, "inventory has no verified release permission baseline")
                elif names != set(expected["permissions"]):
                    record("REVIEW", scope, "merged permission names differ from inventory")
                if scope in previous_manifests:
                    previous, _ = manifest_entries(previous_manifests[scope])
                    if previous != current:
                        record("REVIEW", scope, "merged permission or protected component declarations changed")
                else:
                    record("UNVERIFIED", scope, "previous merged manifest not supplied")
            except (OSError, ValueError, KeyError, ET.ParseError):
                record("REVIEW", scope, "manifest cannot be read as resolved permission evidence")
        if scope not in dependencies or scope not in previous_dependencies:
            record("UNVERIFIED", scope, "paired resolved dependency reports not supplied")
        else:
            try:
                def normalized(path):
                    return tuple(line.rstrip() for line in path.read_text(encoding="utf-8").splitlines() if line.strip())
                if normalized(dependencies[scope]) != normalized(previous_dependencies[scope]):
                    record("REVIEW", scope, "dependency report changed; inspect SDK impact manually")
            except (OSError, UnicodeError):
                record("REVIEW", scope, "dependency report cannot be read")
    return findings


def assignments(items):
    result = {}
    for item in items:
        key, sep, path = item.partition("=")
        if not sep or not key or not path or key in result:
            raise ValueError("artifact arguments must be unique VARIANT=PATH pairs")
        result[key] = Path(path)
    return result


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--root", type=Path, required=True)
    for flag in ("manifest", "previous-manifest", "dependencies", "previous-dependencies"):
        parser.add_argument("--" + flag, action="append", default=[], metavar="VARIANT=PATH")
    args = parser.parse_args()
    root = args.root.resolve()
    try:
        inventory = json.loads((root / ".quazmoz/privacy-inventory.json").read_text(encoding="utf-8"))
        findings = review(root, inventory, assignments(args.manifest), assignments(args.previous_manifest),
                          assignments(args.dependencies), assignments(args.previous_dependencies))
    except (OSError, ValueError, TypeError, KeyError) as exc:
        print("REVIEW: invalid input (" + type(exc).__name__ + ")")
        return 2
    for level, scope, message in findings:
        print(f"{level}: {scope}: {message}")
    counts = Counter(level for level, _, _ in findings)
    print(f"Review findings: {counts['REVIEW']}; unverified checks: {counts['UNVERIFIED']}")
    print("Not a full JSON Schema, locale coverage, dependency graph, runtime or release qualification check.")
    return 1 if counts["REVIEW"] else 0


if __name__ == "__main__":
    raise SystemExit(main())
