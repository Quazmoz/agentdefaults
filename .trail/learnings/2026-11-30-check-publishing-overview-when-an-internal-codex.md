---
title: Check Publishing overview when an internal release must submit automatically
author: Codex
date: 2026-11-30
branch: main
id: l-97dc148d
scope: repo
status: active
src: agent
touches:
  - tools/mobile-release-automation/mra/play.py
  - skills/google-play-release-automation.md
---

## Decided

Before committing an Internal Testing edit that Play requires to submit automatically, read the exact app's Publishing overview because the commit can also send unrelated pending Console changes for review. Keep `ERROR_IF_IN_REVIEW` to prevent cancellation of a review that starts before the commit.

## Tried and ruled out

On FidgetDrop, Play accepted the signed Android bundle digest and validated the edit, but rejected the commit with HTTP 400 because `changesNotSentForReview` must not be set when changes are sent for review automatically. The toolkit's generic classification for that message can suggest the opposite. After the Console dashboard showed no unpublished changes and Publishing overview showed no queued items, a new edit with the same artifact, without that flag, committed. Play read-back showed Internal Testing published and production on the previous code.

## Watch out

A failed commit is not a release. Read current track state, reuse a matching artifact if it exists in the edit's bundle list, and validate before retrying. If the release lifecycle GET reports `Listing releases quota exceeded`, it is a rate limit, not evidence of an authorization change or a release outcome.

In the code: use `PlayClient.edit(commit=True, changes_in_review_behavior="ERROR_IF_IN_REVIEW")` only once the Publishing overview is clear. Match the SHA-256 returned by the bundle endpoint, then verify `RELEASE_LIFECYCLE_STATE_PUBLISHED` for the intended version and track.
