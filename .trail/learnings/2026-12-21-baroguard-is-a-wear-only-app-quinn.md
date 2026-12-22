---
title: "BaroGuard is a Wear-only app: its AAB must go to wear:internal, not internal"
author: Quinn
date: 2026-12-21
branch: main
cost: { minutes: 77, tokens: 623139 }
id: l-888cf6ea
scope: repo
status: active
src: agent
touches:
  - tools/mobile-release-automation/mra/play_management.py
---

## Decided
BaroGuard (com.quazmoz.baroguard) ships only on Wear OS. Its single AAB declares the android.hardware.type.watch feature, so Play rejects it on the phone `internal` track with 400 INVALID_ARGUMENT. Internal releases go to `wear:internal` via `mra --yes play publish --profile baroguard --track wear:internal`.
- SoundLatch's Play screenshots are composed images (localized caption band over an instrumentation-test capture with fake sample data), not playshot captures. To add a language: add fixture sample names in PlayStoreScreenshotTest, allow the locale in scripts/capture-play-store-screenshots.sh, add captions to scripts/play-screenshot-copy.json, then capture phone/tablet/TV and render. fillgaps/playshot do not apply to this app.
- 2026-12-21: 1.0.6 vc19 went to production with nl-NL, id, zh-CN, hi-IN, ar listings + 69 screenshots + 14-language notes in ONE edit (dry run, then commit with ERROR_IF_IN_REVIEW); read back exact, lifecycle IN_REVIEW.

## Tried and ruled out
- Publishing the AAB to the phone `internal` track: Play returns 400 "requires the Wear OS system feature android.hardware.type.watch. To publish this release on the current track, remove this artifact." The artifact is correct; the track is wrong.
- Overriding only the locale in the Compose test: Arabic rendered left to right. The test must also provide LocalLayoutDirection from the localized Configuration.
- Geeza Pro for Arabic captions: no Latin glyphs ("Android TV"). macOS Arial covers both.

## Watch out
- versionCode 33 was already consumed on wear:internal/wear:production; Play rejects reuse with 403 "Version code N has already been used" (classified authorization_denied, but it is really a version-code collision). Bump versionCode and commit before `mra-agent signing build`.
- Hindi and Arabic captions need Pillow raqm. Homebrew-python Pillow wheels get it once libfribidi is installed (brew install fribidi); without it, Arabic is unjoined and Devanagari conjuncts break.
- MRA local_screenshot_set has no tvScreenshots type, and promoGraphic is not a valid Play image type to list.
- The renderer refuses a dirty tree; another session dropped an untracked file into the app repo mid-run. Render from a clean `git worktree` at the capture commit instead of touching it.
- vc19 tablet profile card wraps Indonesian "Perlu Pro" one letter per line; that shot was left out.

In the code: ~/AndroidStudioProjects/SoundLatch scripts/render-play-store-screenshots.py (SCRIPT_FONTS), app/src/androidTest/.../PlayStoreScreenshotTest.kt (capture), play-store/other/production-submission-1.0.6/apply.py; tools/mobile-release-automation/mra/play_management.py local_screenshot_set.
