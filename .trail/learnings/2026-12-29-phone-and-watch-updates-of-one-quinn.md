---
title: "Phone and watch updates of one app share a Play review, and Play's validate call does not reveal a running one"
author: Quinn
date: 2026-12-29
branch: main
cost: { minutes: 1, tokens: 1611 }
id: l-139f3097
scope: repo
status: active
src: agent
---

## Decided
Release phone and watch updates of the same app together, or look for a running review before building the second one. Both share one package, so Play refuses to commit a phone update while the watch update is in review.

## Tried and ruled out
Trusting Play's validate call. It passes with a review running; only the commit is refused.

## Watch out
- Test runs across many repos leave an idle Gradle daemon per repo. Together they can fill swap and then the disk, which breaks builds and keeps emulators from starting. Stop your own daemons between repos.
- Play refuses a phone app that uses the Android XR library unless ARCore is declared optional or required.
- `adb shell monkey` launches nothing on emulators without physical keys.

In the code: `CHANGES_ALREADY_IN_REVIEW` from `edits.commit`; `com.google.ar.core` manifest meta-data; launch with `am start -W -n`.
