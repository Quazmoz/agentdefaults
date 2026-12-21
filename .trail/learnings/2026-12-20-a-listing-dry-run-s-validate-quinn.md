---
title: "A listing dry run's validate call shows which apps Play is holding, so run it across the portfolio before committing anything"
author: Quinn
date: 2026-12-20
branch: main
cost: { minutes: 38, tokens: 491401 }
id: l-96fcf0d3
scope: repo
status: active
src: agent
touches:
  - tools/mobile-release-automation/mra/play.py
  - agents/mobile-release-automation-engineer.md
  - skills/mobile-release-automation-orchestration.md
---

## Decided
For a portfolio listing batch (2026-12-20: 67 new locales across 17 apps), each app got one Play edit. Inside the edit: compare every live listing (including video) to a snapshot, check the new locales are still absent, PUT them, read them back, then POST :validate. Only after every app passed that dry run did a second pass commit with ERROR_IF_IN_REVIEW and do an independent read-back. 16 apps (60 locales) committed and matched exactly.
To settle whether a listing claim is true, download the universal APK that Play generated for the live production versionCode (GET generatedApks/{vc}, then :download?alt=media) and inspect it. 2026-12-20 results: seven apps whose repos ship it/ja/ko strings still had English-only production builds, so their "app is in English" lines were correct and stayed. FetchAhead production 1.0.5 did ship rewarded ads, and automatic refresh was Pro-only (PackRefreshRuntime.savePolicy throws ProRequiredException), so its en-US and 7 locales were corrected.

## Tried and ruled out
Relying on the release-lifecycle endpoint to find apps with held changes. SimpleWatchFace showed production PUBLISHED and only a wear:production DRAFT there, yet :validate in the dry run returned "Changes cannot be sent for review automatically. Please set changesNotSentForReview". So the dry run is the cheapest probe for held, rejected or unsent state, with no commit made. Skip those apps, or stage them unsent only if the operator asks, because the operator then has to send everything from the Console.
Using aapt2's locale list. AndroidX and Play services bring in dozens of locales. Count instead the app's own string names (taken from the repo's values/strings.xml) that have a per-locale value in `aapt2 dump resources`. Compose apps compile UI text into the dex, so search `strings` output on classes*.dex (with LC_ALL=C).

## Watch out
growth-batch-apply still commits one edit per locale, so a multi-locale app can be refused after its first commit. Use one edit per app. Translation subagents can hit the account's usage limit partway through and leave apps unwritten, so check every expected out/<slug>.json before the dry run. Italian, French and Spanish listings that translate a ~3,900-character en-US text run over 4,000; condense by merging sentences and keep every disclosure.

In the code: tools/mobile-release-automation/mra/play.py PlayClient.edit(commit, changes_in_review_behavior=...). In commit mode the wrapper skips :validate, so call POST /edits/{e}:validate yourself before leaving the context. Adapter and payloads: ~/AndroidStudioProjects/.release-manifests/play-l10n-2026-12-20/apply.py.
SimpleWatchFace refused every commit, staged ones included. :validate says "Changes cannot be sent for review automatically", and a changesNotSentForReview commit then names the real cause: live vc2 (a Watch Face Studio APK) has QUERY_ALL_PACKAGES with no Play Console declaration. Only the Console declaration, or shipping the vc4 WFF build, unblocks it. In zsh, quote "abc123:path" in git show, or `$C:e` is read as a modifier. A listing edit committed with ERROR_IF_IN_REVIEW about 25 minutes after a previous listing submission was accepted.

In the code: scripts in ~/AndroidStudioProjects/.release-manifests/play-l10n-2026-12-20/ (fetch.py, own.py, fix_apply.py).
