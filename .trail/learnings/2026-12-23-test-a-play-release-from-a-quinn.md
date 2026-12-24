---
title: "Test a Play release from a rebuilt release build, because APKs downloaded from Play refuse to open outside Play"
author: Quinn
date: 2026-12-23
branch: main
cost: { minutes: 30, tokens: 77085 }
id: l-77141cfb
scope: repo
status: active
src: agent
---

## Decided
Before promoting internal builds to production, smoke-test a release build made from the internal build's own commit: open it, switch language, send random input, reopen. Count a pass only when the process is alive and the app's own activity is on top.

## Tried and ruled out
Installing the universal APKs that the Play API offers for a version. Play's automatic protection closes the app when Play did not install it, so nothing was tested. The first script still printed "ok" because it only looked for crash logs.

## Watch out
DriftCue refuses debug-key signing for releases. Use its documented unsigned validation switch and sign the APK afterwards. Bundles uploaded to Play have no such lock, so a local AAB whose SHA-256 matches Play's bundle list can test a real update. Before promoting a Wear build that adds a Tile, check that the live listing mentions the Tile.

In the code: GET /applications/{pkg}/generatedApks/{versionCode} (com.pairip.licensecheck.LicenseActivity closes the app); DRIFTCUE_ALLOW_UNSIGNED_RELEASE_VALIDATION=true; bundletool build-apks --mode=universal.
