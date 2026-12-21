---
title: "BaroGuard is a Wear-only app: its AAB must go to wear:internal, not internal"
author: Quinn
date: 2026-12-21
branch: main
cost: { minutes: 30, tokens: 295798 }
id: l-888cf6ea
scope: repo
status: active
src: agent
---

## Decided
BaroGuard (com.quazmoz.baroguard) ships only on Wear OS. Its single AAB declares the android.hardware.type.watch feature, so Play rejects it on the phone `internal` track with 400 INVALID_ARGUMENT. Internal releases go to `wear:internal` via `mra --yes play publish --profile baroguard --track wear:internal`.

## Tried and ruled out
- Publishing the AAB to the phone `internal` track: Play returns 400 "requires the Wear OS system feature android.hardware.type.watch. To publish this release on the current track, remove this artifact." The artifact is correct; the track is wrong.

## Watch out
- versionCode 33 was already consumed on wear:internal/wear:production; Play rejects reuse with 403 "Version code N has already been used" (classified authorization_denied, but it is really a version-code collision). Bump versionCode and commit before `mra-agent signing build`.
