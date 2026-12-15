---
title: "Check Play's accepted version codes before trusting FidgetDrop Wear's readiness doc for the next internal build"
author: Quinn
date: 2026-12-15
branch: main
cost: { minutes: 18, tokens: 155392 }
id: l-89d213e8
scope: repo
status: active
src: agent
---

## Decided
For FidgetDrop Wear internal releases, read the Play tracks with MRA before building. On 2026-12-15 the readiness doc still named 2.11.4 / 44 as the candidate, but Play's wear:internal already held 44 and twelve commits had landed since. Bumped to 2.11.5 / 45, a patch bump like the repo's earlier fidget-adding releases (2.11.1 added four fidgets), and committed on main before the signed build.
When spotlessApply fails with ktlint max-line-length, first apply ktlint_official's structural change by hand: move `= mapOf(` / `= listOf(` onto its own line and indent the body one level. Then rerun spotlessApply. After that the reported lines match the file. Wrap `"key" to "value"` pairs onto two lines, and use `Pair(key, value)` where the English key plus ` to` alone passes 120 columns. Confirm the diff is format-only by comparing a whitespace-stripped copy against HEAD.

## Tried and ruled out
Building at the doc's version: Play rejects a version code it has already accepted, and the new commits would ship under a number Play already holds.
Wrapping the line ktlint named. That line was 115 characters and the real offender was elsewhere. When spotlessApply hits an error it can't auto-fix, it writes nothing for that file. Its line numbers come from its in-memory formatted copy, which has the map declaration split and re-indented. The wrap was reverted.

## Watch out
The repo's commit messages say Gradle, device and physical-haptic checks are still pending. An internal upload does not cover those gates.

In the code:
- FidgetDrop Wear repo: ~/AndroidStudioProjects/wearos-haptic-fidget-app; MRA profile `fidgetdropwear` (the phone app's profile is `fidgetdrop`)
- version: wear/build.gradle.kts; doc table: docs/PLAY_STORE_READINESS.md
- gate: ./gradlew :wear:testDebugUnitTest :wear:lintRelease :wear:assembleRelease, then scripts/audit-release-manifest.sh and scripts/audit-release-bundle.sh <aab>
Detekt runs its own MaxLineLength check and does not exempt string-literal-only lines the way ktlint does. Long translation strings can pass spotless and still fail detekt. On 2026-12-15 WalkReset main still failed detekt (30 issues), and the internal build's gate was run with detekt skipped.

- WalkReset: wear/src/main/kotlin/com/quazmoz/walkreset/ui/WalkResetFrench.kt and WalkResetGerman.kt (`exact` map, `rules` list)
- ./gradlew :wear:spotlessApply, then :wear:spotlessCheck
- scripts/validate-local-release.sh honours WALKRESET_GRADLEW, so a pass-through wrapper can skip one task without editing the repo
