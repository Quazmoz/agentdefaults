---
title: "Write several Play listing locales in one edit, because the one-locale commands each commit and start a review"
author: Quinn
date: 2026-12-02
branch: main
cost: { minutes: 6, tokens: 69490 }
id: l-d39317be
scope: repo
status: active
src: agent
touches:
  - tools/mobile-release-automation/mra/play.py
---

## Decided
For a listing change that touches several locales of one app (rewriting en-US and adding new languages), write every locale in a single Play edit and commit once with changesInReviewBehavior=ERROR_IF_IN_REVIEW. Inside that edit, check that the existing locales still match the saved snapshot, including the promo video, and that the new locales are still absent. Validate with a non-committing run first, then read every field back after the commit. WristBridge on 2026-12-02: 8 locales, one commit, all matched on read-back.

## Tried and ruled out
Running the toolkit's listing-update and listing-create once per locale. Each run opens its own edit and commits with ERROR_IF_IN_REVIEW, so the first commit sends the listing for review and the next one is refused. Codex's 2026-10-22 learning covers the same problem for the growth batch; the one-locale commands have it too.

## Watch out
Play can return HTTP 503 on a listing PUT in the middle of an edit. The toolkit's edit wrapper then deletes the uncommitted edit, so nothing changes. Read the listings back to confirm, then retry the whole edit once. Don't treat the 503 as a partial write.

In the code: tools/mobile-release-automation/mra/play.py PlayClient.edit(commit=..., changes_in_review_behavior="ERROR_IF_IN_REVIEW"); mra/play_management.py update_listing / create_listing each commit their own edit.
