---
title: "Play screenshot replay must give every emulator a locale in one run, including the pilot"
author: Quinn
date: 2026-12-15
branch: main
cost: { minutes: 1, tokens: 2433 }
id: l-651a71b8
scope: repo
status: active
src: agent
---

## Decided
playshot's `run` already replays in parallel: one worker thread per target pulling locales from a shared queue. Emulators sat idle because the docs steered the agent into small runs. The capture doc now says: pass every started emulator of the section to `--targets`, pilot with one locale per emulator, then one full `run` with all remaining locales; give `run` the longest shell timeout (or background it) and never shrink the locale list to fit a timeout.

## Tried and ruled out
A tool-side default of "all booted emulators of the section" for `--targets`: playshot ports can be in use by another concurrent capture job, and auto-joining them would install and `pm clear` on someone else's emulator. Targets stay explicit.

## Watch out
The 2026-12-14 coverage rewrite introduced "pilot one additional locale" and a 2-locale example on 3 targets, which is what serialized replay. Any example with fewer locales than targets teaches idle emulators. After a shell timeout kills `run`, rerun only unfinished locales (from `check --plan`) with all targets and `--replace`.

In the code: play-store-screenshot-capture.md step 5; play-store-screenshot-agent.md Workflow and acceptance rows; playshot.py cmd_run.
