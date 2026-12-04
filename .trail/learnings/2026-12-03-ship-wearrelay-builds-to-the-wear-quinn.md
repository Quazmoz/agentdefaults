---
title: Ship WearRelay builds to the Wear internal track and run its bundle-only release checks before upload
author: Quinn
date: 2026-12-03
branch: main
cost: { minutes: 4, tokens: 64890 }
id: l-69d20697
scope: repo
status: active
src: agent
---

## Decided
WearRelay internal builds go to the Wear form-factor track `wear:internal`, not the phone `internal` track. The phone `internal` track still holds an old draft (versionCode 4) and is not where testers get builds. Bump the version when the newest Play versionCode is behind HEAD, the same way earlier bumps did it: gradle version, a new row in the release checklist, and the "Current build" line in the listing doc, committed as "Bump to X (N) [skip ci]".

## Tried and ruled out
The repo's full release audit script also needs a release APK. MRA's signed build only produces the AAB, so that script fails before it checks anything. Run its bundle-only checks directly on the signed AAB instead of rebuilding an APK just to satisfy it.

## Watch out
None of these checks run the unit tests or prove the change works on a real watch. Say that when you report the release.

In the code: android_build_signed_bundles(repo_path=~/AndroidStudioProjects/WearRelay, modules=["app"]); then with bundletool (~/.local/share/bundletool/bundletool-all-1.18.3.jar): `dump manifest --bundle=AAB | python3 scripts/check-merged-release-manifest.py`, `dump config` alignment == PAGE_ALIGNMENT_16K, `python3 scripts/check-wear-release-contract.py`, `python3 scripts/check-native-libraries.py AAB`; then play_publish_bundle(profile="wearrelay", track="wear:internal") dry run, then the real upload, then play_list_tracks to read it back. 1.0.4 (versionCode 20) shipped this way on 2026-12-03.
