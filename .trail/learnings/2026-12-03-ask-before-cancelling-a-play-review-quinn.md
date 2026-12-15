---
title: "Ask before cancelling a Play review that blocks a release commit, then resubmit everything in one edit"
author: Quinn
date: 2026-12-03
branch: main
cost: { minutes: 1, tokens: 1884 }
id: l-59a9a149
scope: repo
status: active
src: agent
touches:
  - tools/mobile-release-automation/mra/play.py
---

## Decided
When a guarded production edit (ERROR_IF_IN_REVIEW) is refused with CHANGES_ALREADY_IN_REVIEW, stop and ask the operator. If they approve, commit the same edit with CANCEL_IN_REVIEW_AND_SUBMIT. Play then resubmits the pending change together with the release, so nothing is lost. WristBridge 1.0.0 shipped this way: both bundles, both production tracks, a new locale listing and 16 localized screenshot sets in one commit, all matching on read-back.

## Tried and ruled out
Waiting for the in-review change to clear was offered and declined: it can take up to a day, and the pending change is resubmitted unchanged anyway. Switching to cancel-and-resubmit without asking was ruled out because it restarts someone else's review.

## Watch out
The Play API's release lifecycle endpoint (GET tracks/{track}/releases) reports releases only. A listing change in review leaves every release PUBLISHED and still blocks the commit. A large edit (about 70 requests) can hit a DNS failure or a Play 503 partway through. The wrapper deletes the uncommitted edit, so retrying the whole edit is safe. If Gradle tests fail with "Failed to exec spawn helper", the daemon is stale after an Android Studio JBR update: run ./gradlew --stop. WristBridge's lintRelease needs production signing, so run lintDebug locally.

In the code: PlayClient.edit(commit=True, changes_in_review_behavior="CANCEL_IN_REVIEW_AND_SUBMIT") in tools/mobile-release-automation/mra/play.py; run the drift guards (listing locales, live production versionCodes, current image sets) inside the same edit before any write.
