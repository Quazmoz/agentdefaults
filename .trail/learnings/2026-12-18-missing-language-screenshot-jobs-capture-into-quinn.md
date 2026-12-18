---
title: "Missing-language screenshot jobs capture into a staging folder, and only the fill tool places them into the app's own set"
author: Quinn
date: 2026-12-18
branch: main
cost: { minutes: 24, tokens: 297191 }
id: l-da7c9d4a
scope: repo
status: active
src: agent
touches:
  - prompts/screenshots/fill-missing-locale-screenshots.md
  - prompts/README.md
  - tools/android-play-screenshots/fillgaps.py
  - tools/android-play-screenshots/test_fillgaps.py
  - agents/play-store-screenshot-agent.md
---

## Decided
- App repos keep Play screenshot sets in many layouts: <locale>/<section>, <section>/<locale>, store-assets/play/<locale>/<section>, version folders (release-0.8.1, 1.2.5-31), and names like 01_home or tv-01-x. A small model placing files from prose would guess, so a tool picks the set: the section's set with the most languages. A tie, a version folder, or a set whose path names no section goes to the operator (REVIEW) instead of being guessed.
- playshot captures only into a staging folder. The place step copies complete, hash-checked languages into the chosen set, named like the reference language's files, refuses any folder that already has an image, and lists the copied files. Git commits only that list (`--pathspec-from-file`), so changes already staged by someone else stay out.
- Git runs on main: `pull --ff-only` at the start and again right before the commit. No push if main already had unpushed commits before the job. Never merge, rebase or force.
- The screenshot agent's authority now lets a fill job commit the languages it placed even when other languages failed.

## Tried and ruled out
- A gap script pasted inline in the prompt: a weak model may retype it, and it could not handle the layouts above.
- Per-repo listing text as the source of required languages: some repos use folders, some one JSON per release, most are partial.

## Watch out
- `auto` languages = the set's languages + capture-plan.json + the module's string translations, so they can include languages that have no Play listing yet. Put listing languages in the prompt's Locales column for exact results.
- A module that declares leanback (SoundLatch) also serves phone and tablet; only a watch module is Wear-only.
- dbGuard's set includes a complication shot, which playshot cannot capture; the tool warns and the agent replans without it.

In the code: tools/android-play-screenshots/fillgaps.py (sets, pick, plan_name, cmd_place), prompts/screenshots/fill-missing-locale-screenshots.md, agents/play-store-screenshot-agent.md Authority.
