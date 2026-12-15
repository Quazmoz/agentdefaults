#!/usr/bin/env python3
"""Enforce a reviewable budget on persistent canonical profiles; report, not fake, token savings."""
from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[1]
# Character ceilings are explicit review gates, not model token estimates.
# Raise only with a documented invariant that cannot be represented in the existing skill.
STACKS = {
    "principal-ai-engineer": ("production-ai-engineering", 10500),
    "principal-devops-engineer": ("production-devops-engineering", 10000),
    "principal-ai-devops-engineer": ("production-ai-devops-engineering", 11500),
    "codebase-maintenance-engineer": ("codebase-de-slop-and-refactoring", 14000),
}

def main() -> int:
    failures = []
    for agent, (skill, ceiling) in STACKS.items():
        profile = (ROOT / "agents" / f"{agent}.md").read_text(encoding="utf-8")
        procedure_path = f"skills/{skill}.md"
        procedure = (ROOT / procedure_path).read_text(encoding="utf-8")
        print(f"{agent}: profile={len(profile):,} chars; skill={len(procedure):,}; full={len(profile)+len(procedure):,}; profile ceiling={ceiling:,}")
        if len(profile) > ceiling:
            failures.append(f"{agent}: profile budget exceeded; consolidate or justify and review a new ceiling")
        if procedure_path not in profile:
            failures.append(f"{agent}: missing canonical procedure pointer")
        for term in ("mutate_reversible", "mutate_irreversible", "VERIFIED", "UNVERIFIED"):
            if term not in profile:
                failures.append(f"{agent}: missing authority/evidence contract {term}")
    for failure in failures:
        print(f"FAIL: {failure}")
    print("Character counts only; behavioral evaluation and provider token usage require separate live runs.")
    return int(bool(failures))

if __name__ == "__main__":
    sys.exit(main())
