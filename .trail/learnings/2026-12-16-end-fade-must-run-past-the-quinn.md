---
title: "End fade must run past the program end, not just use a longer file"
author: Quinn
date: 2026-12-16
branch: main
cost: { minutes: 33, tokens: 342189 }
id: l-7c25c450
scope: repo
status: active
src: agent
touches:
  - tools/video/edl.py
---

## Decided
- In the local video stack, place the end-fade overlay so `at + duration` lands past the program's last frame (e.g. program 374.93 s -> at 374.13, duration 0.85). A file longer than its placed duration (1.6 s file, 0.7 s ramp) stops the EOF pop, but an overlay ending exactly at program end still drops the final frame back to full brightness.
- Verify with per-frame luma on the last frames (`ffmpeg -sseof -0.25 ... signalstats`), not a still from `-ss`.

## Tried and ruled out
- `at = program end - 0.8, duration 0.8` with a 1.6 s baked ramp (the placement written in prompts/video-editing/youtube-with-screengens.md): last frame measured YAVG 140 after 16 on the frames before it.

## Watch out
- Splitting a source into more segments (zoom crops) can lengthen the program by a frame or two through rounding, so recompute the program end and any overlay meant to end on a seam (a full-frame screen ending on a cut showed a 1-frame gap).
- Parakeet word starts can be early at the very start of a clip (it put "Hey" at 0.64 s; speech began at 1.12 s acoustically). Use silencedetect to place the first cut, then make sure plan's word check agrees.

In the code: tools/video/edl.py overlay enable window; prompts/video-editing/youtube-with-screengens.md end-fade recipe.
