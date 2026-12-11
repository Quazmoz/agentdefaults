---
title: "Play screenshots: leave network icons out of demo mode, and capture Wear Tiles through the system UI window"
author: Quinn
date: 2026-12-11
branch: main
cost: { minutes: 18, tokens: 293488 }
id: l-2467f7b1
scope: repo
status: active
src: agent
touches:
  - tools/android-play-screenshots/playshot.py
  - tools/android-play-screenshots/test_playshot.py
  - skills/play-store-screenshot-capture.md
  - agents/play-store-screenshot-agent.md
---

## Decided
Small local models capture Play screenshots through one script that does every deterministic step (AVD from the official profile, fixed serial per section, status bar, locale/theme, Play size/format checks). The model only runs commands and branches on the first word of the result (READY/PASS/WARN/REVIEW/FAIL). Foldables reuse the existing foldable capture tool on the AVDs this script starts; that hand-off was run live.

## Tried and ruled out
SystemUI demo-mode `network` commands on the API 36 phone image: they drew a second Wi-Fi icon next to the real one, showed "!" until `fully true`, and the mobile icon stayed a part-filled "3G" whatever `level`/`datatype` was sent. Sending only exit, enter, clock, battery and notifications gives a clean bar (12:00, full Wi-Fi, full battery, no cell icon) even with a weak real radio, so no `adb emu gsm` tweaks are needed.

## Watch out
Wear Tiles and the watch face both have focus `com.google.android.wearable.sysui`, so a Tile shot can't use the app-package focus guard; `shot --tile` accepts only that window, and the model must see the Tile's text in `ui` first. Show a Tile with the DEBUG_SURFACE add-tile broadcast, then DEBUG_SYSUI show-tile; in debug builds with an applicationIdSuffix the component needs the fully qualified class name. Keep emulator console ports at or below 5584: above that, adb does not discover the emulator without extra setup.

In the code: tools/android-play-screenshots/playshot.py (DEMO, EMULATORS ports, cmd_shot --tile), skills/play-store-screenshot-capture.md step 7.
