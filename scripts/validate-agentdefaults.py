#!/usr/bin/env python3
"""Run the complete AgentDefaults validation suite."""

from __future__ import annotations

from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
import subprocess
import sys

ROOT = Path(__file__).resolve().parents[1]
VALIDATORS = [
    ROOT / "scripts/validate-agentdefaults-core.py",
    ROOT / "scripts/validate-ponytail-graft.py",
    ROOT / "scripts/test-agent-tooling-policy.py",
    ROOT / "scripts/validate-cross-tool-routing.py",
    ROOT / "scripts/validate-context-footprint.py",
    ROOT / "scripts/validate-engineering-contracts.py",
    ROOT / "scripts/validate-documentation-stack.py",
    ROOT / "scripts/validate-devsecops-security-stack.py",
    ROOT / "scripts/validate-github-actions-stack.py",
    ROOT / "scripts/validate-codebase-maintenance-stack.py",
    ROOT / "scripts/validate-mobile-release-automation-stack.py",
    ROOT / "scripts/validate-claude-video-editing-stack.py",
    ROOT / "scripts/validate-palmier-video-editing-stack.py",
    ROOT / "scripts/validate-bounded-completion.py",
    ROOT / "scripts/test-review-privacy-inventory.py",
    ROOT / "tools/android-play-screenshots/test_playshot.py",
    ROOT / "tools/android-play-screenshots/test_fillgaps.py",
    ROOT / "tools/android-foldable-capture/test_capture.py",
]


def run(validator: Path) -> subprocess.CompletedProcess[str]:
    return subprocess.run([sys.executable, str(validator)], cwd=ROOT, check=False, text=True,
                          stdout=subprocess.PIPE, stderr=subprocess.STDOUT)


def main() -> int:
    failed: list[str] = []
    # Validators are independent processes; run a few at once, report in listed order.
    with ThreadPoolExecutor(max_workers=4) as pool:
        for validator, result in zip(VALIDATORS, pool.map(run, VALIDATORS)):
            print(f"\n==> {validator.relative_to(ROOT)}\n{result.stdout}", end="", flush=True)
            if result.returncode != 0:
                failed.append(str(validator.relative_to(ROOT)))

    if failed:
        print("\nAgentDefaults validation suite: FAIL")
        for validator in failed:
            print(f"  - {validator}")
        return 1

    print("\nAgentDefaults validation suite: PASS")
    return 0


if __name__ == "__main__":
    sys.exit(main())
