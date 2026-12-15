---
title: "Commit MetricSplice's version bump before the signed build, and give its release audit the SDK path and a release APK"
author: Quinn
date: 2026-12-13
branch: main
cost: { minutes: 19, tokens: 629377 }
id: l-5680019c
scope: repo
status: active
src: agent
touches:
  - tools/mobile-release-automation/mra/play_management.py
  - tools/android-play-screenshots/playshot.py
  - skills/play-store-screenshot-capture.md
---

## Decided
For a MetricSplice internal release: commit the version bump and changelog on main first, build the signed AAB with MRA, then run the repo's release audit before uploading to the phone `internal` track.
Localized Play store listings go through the single-listing update tool, one locale per call. Each real call opens its own approval dialog. Translate a one-time product's title and description with the product upsert tool and update mask `listings`, so prices and purchase options stay as they are. Read the regional prices back afterwards.
When a localized screenshot run shows English text in a non-English UI, fix the app's hard-coded strings, ship a new build, and recapture before uploading the localized sets. The operator chose this for MetricSplice over launching with half-English store images.
- For an app Play still treats as a draft (never published), promote internal to production with status "draft". Play then needs the Console setup tasks finished and "Send for review" pressed in Play Console. The API alone cannot submit the first production release.
- MRA's image-set replacement now accepts the 7-inch and 10-inch tablet screenshot types as well as phone and Wear. One 2560x1600 tablet set fills both slots.
- Phone shots captured at 1080x2400 (2.22:1) were widened to 1200x2400 by repeating the plain background edge column. The middle 1080 px stayed byte-identical. This avoided recapturing hand-framed shots.

## Tried and ruled out
- Building with MRA before committing: MRA refuses to resolve signing secrets for a dirty worktree.
- `:app:testReleaseUnitTest` does not exist in this project. Use `:app:testDebugUnitTest`.
- The release audit run without the SDK path, or with only the MRA-built AAB: it fails. It needs the SDK path and exactly one release APK.
The declarative plan with a `play.listings` desired state returns `converged: true` with no actions. The planner ignores listings and does not report a mismatch, so it can't be used to batch listing changes.
- Uploading the localized sets as captured: honest, but the first image of every non-English store page showed a half-English dashboard.
- Leaving non-English locales on the en-US fallback images: hides the gap and still ships a half-English app.
- Promoting with status "completed" on a draft app: Play answers 400 "Only releases with status draft may be created on draft app."
- Adding tablet images one at a time with the single-image upload: one approval per image, and it cannot remove the old images, so the order would be wrong.
- ImageMagick distort with an edge viewport resamples the image a little. Use crop of the 1 px edge column, scale it out, then +append.

## Watch out
Building the unsigned release APK for the audit does not change the AAB. Compare the AAB's sha256 before and after anyway. The audit passing does not cover the physical-device, Play Billing or Console gates.

In the code:
- MetricSplice repo: ~/AndroidStudioProjects/MetricSplice; MRA profile `metricsplice`
- `python3 scripts/verify_release.py --sdk "$(grep sdk.dir local.properties | cut -d= -f2)"` after `./gradlew :app:assembleRelease`
- version lives in app/build.gradle.kts (versionCode/versionName); notes in CHANGELOG.md
An operator's choice to submit with open readiness gates covers that one launch only. Ask again for the next one.

- mcp mobile-release-automation: play_update_listing (dry_run first), play_upsert_one_time_product(update_mask="listings", allow_missing=false, regions_version from play_list_products)
- mra_plan {"play":{"listings":{...}}} -> actions [] (unsupported)
Partial localization commits can pass the per-locale resource completeness test while many screens still use hard-coded literals. That test only checks strings that already exist as resources. Grep the UI code for capitalized string literals before claiming an app is localized, and before writing release notes that say "now in N languages".
Several localization agents working in parallel need separate worktrees and separate resource file names, or their Gradle builds and file edits collide.

- grep -rn -E '"[A-Z][a-z][^"]*"' app/src/main/java/.../ui --include='*.kt' (MetricSplice had ~530 candidate lines across 19 files at 0.1.17)
- playshot `run` replays saved flows per locale after the fix
- playshot's check allows phone and tablet screenshots up to 2.3:1, but Play and MRA allow only 2:1. The skill also captures phone shots at 1080x2400. Fix both together, or every phone set fails at upload.
- After changing MRA code, the running MCP server must be reconnected before the change takes effect.

In the code: tools/mobile-release-automation/mra/play_management.py SCREENSHOT_TYPES; tools/android-play-screenshots/playshot.py RULES; skills/play-store-screenshot-capture.md target table.
