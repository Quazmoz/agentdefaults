---
title: "MRA signed builds need a fully clean tree, and Play takes R8 mappings from the bundle itself"
author: Quinn
date: 2026-12-20
branch: main
cost: { minutes: 9, tokens: 123602 }
id: l-d5aa6196
scope: repo
status: active
src: agent
touches:
  - opencode.json
---

## Decided
Build portfolio release AABs with MRA android_build_signed_bundles after committing the candidate. Leave R8 mappings to the bundle: AGP embeds BUNDLE-METADATA/com.android.tools.build.obfuscation/proguard.map in each AAB and Play takes it from there.

## Tried and ruled out
- Calling play_upload_deobfuscation_file after play_publish_track_set committed: Play returns 400 FAILED_PRECONDITION "The App Bundle with version code N is added previously - the Deobfuscation File can't be modified." Nothing is missing: the mapping already came in with the bundle. Confirm with `unzip -l <aab> | grep obfuscation`.

## Watch out
- android_build_signed_bundles refuses ("dirty worktree") even when the only untracked file is a local agent config such as opencode.json. Add it to .git/info/exclude (local, never committed) rather than deleting or committing it.
- A candidate built by another agent can sit uncommitted with docs claiming the gate passed. Its unit tests may have come from the Gradle build cache, so re-run `./gradlew test --rerun-tasks --no-build-cache` before upload.

In the code: tools/mobile-release-automation (android_build_signed_bundles, play_upload_deobfuscation_file). Seen on WristDash 1.2.0 vc91/92, 2026-12-20.
