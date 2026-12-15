---
title: "Play screenshots: leave network icons out of demo mode, and capture Wear Tiles through the system UI window"
author: Quinn
date: 2026-12-11
branch: main
cost: { minutes: 31, tokens: 671152 }
id: l-2467f7b1
scope: repo
status: active
src: agent
touches:
  - tools/android-play-screenshots/playshot.py
  - tools/android-play-screenshots/test_playshot.py
  - skills/play-store-screenshot-capture.md
  - agents/play-store-screenshot-agent.md
  - ".github/agents/play-store-screenshot.agent.md"
---

## Decided
Small local models capture Play screenshots through one script that does every deterministic step (AVD from the official profile, fixed serial per section, status bar, locale/theme, Play size/format checks). The model only runs commands and branches on the first word of the result (READY/PASS/WARN/REVIEW/FAIL). Foldables reuse the existing foldable capture tool on the AVDs this script starts; that hand-off was run live.
- A small local model must never navigate a screen in a language it cannot read. It spent 2h11m looping on French for "Hold reading". The model now captures the first language by hand. playshot records the steps that worked, and `run` replays them for every other language, translating tap labels through the app's own string table (`aapt2 dump resources` on the installed APK).
- A recorded tap stores the whole matched label in the default language, never the partial text the model typed. "tap Display" partly matched "Display & touch", but its translation (ja 表示) matched nothing.
- Loop guard per emulator: 15 commands or 4 failures without a new screenshot prints STOP; repeating the exact stopped command is refused; after 3 STOPs every command is refused. The shutdown command prints PASS, not STOPPED, so a weak model cannot read it as STOP.
- A button that "does not respond" to a small model is often a two-tap confirm: the first tap relabels it ("Tap again to stop") and it resets after a few seconds (3.5 s in HapticStageDirector). A model that runs `wait` or `ui` between taps always misses the window. Use the `tap2` step, which taps the same spot twice back to back. The app needed no change.
- Every recording and every replayed language starts by clearing the app's data. Without it, the first language finished onboarding and the next language on the same emulator could not find the onboarding labels. The emulators are read-only, so clearing loses nothing.
- When a small model says a button "does not respond to injected taps", check first whether the label is a button at all. SquadTap's "Play now" and HapticStageDirector's "Ready to try" are section headings above the real buttons. The models tapped them by label and by position until STOP. `ui` now marks labels whose centre is not inside a clickable or long-clickable node as "(text, not a button)". `tap` and `tapxy` refuse such spots and list the buttons on screen. When nothing on a screen is marked clickable (custom gesture UI), nothing is refused.
- Play's Indonesian code is `id` but Android keeps strings in `values-in` (Hebrew: Play `iw-IL`, resources `values-iw` or `values-he`). Translation lookups try both codes.
- If this tool's own AVD on its own port is stuck `offline` in adb, `avd` sends it `emu kill` and boots a fresh one. Any other stuck or foreign emulator is a FAIL for the operator. Models must never kill processes or restart adb themselves; one did both to get past a stuck emulator.

## Tried and ruled out
SystemUI demo-mode `network` commands on the API 36 phone image: they drew a second Wi-Fi icon next to the real one, showed "!" until `fully true`, and the mobile icon stayed a part-filled "3G" whatever `level`/`datatype` was sent. Sending only exit, enter, clock, battery and notifications gives a clean bar (12:00, full Wi-Fi, full battery, no cell icon) even with a weak real radio, so no `adb emu gsm` tweaks are needed.
- Running a second instance of the same AVD without `-read-only`: the emulator refuses while any instance is writable. Every playshot instance starts `-read-only`. If an AVD is already open writable, report it; never kill it.
- A plain `input swipe` to scroll flings by a different distance each time. A held motionevent drag (DOWN, MOVE, pause, UP) scrolls a fixed distance.
- Tapping the relabelled "Tap again to stop" label in a second command: the uiautomator dump plus the 1.5 s settle after each step can exceed the confirm window.

## Watch out
Wear Tiles and the watch face both have focus `com.google.android.wearable.sysui`, so a Tile shot can't use the app-package focus guard; `shot --tile` accepts only that window, and the model must see the Tile's text in `ui` first. Show a Tile with the DEBUG_SURFACE add-tile broadcast, then DEBUG_SYSUI show-tile; in debug builds with an applicationIdSuffix the component needs the fully qualified class name. Keep emulator console ports at or below 5584: above that, adb does not discover the emulator without extra setup.

In the code: tools/android-play-screenshots/playshot.py (DEMO, EMULATORS ports, cmd_shot --tile), skills/play-store-screenshot-capture.md step 7.
- After boot, "System UI isn't responding" can cover the app. `front()` taps Wait.
- A label found after scrolling can sit under a pinned search or app bar, so the tap hits the bar. Centre it first.
- `am start` without `--activity-clear-task` can leave another activity (e.g. settings search) on top.

In the code: tools/android-play-screenshots/playshot.py (step, find, spend, cmd_run) and the play-store-screenshot-capture skill.
- An output folder ending in a section name (`.../screenshots/wear`) nests as `wear/en-US/wear`; the tool now refuses it.
- Retaking a shot under the same name used to break `flow --save`; the recording now keeps only the last one.

In the code: tools/android-play-screenshots/playshot.py (step tap2, prepare pm clear, record/shot_name, output).
- Debug builds can show developer or diagnostics sections at the bottom of a home list; the skill's content rules exclude them from screenshots.

In the code: tools/android-play-screenshots/playshot.py (screen, on_button, not_a_button, configs/OLD_CODES, cmd_avd).
