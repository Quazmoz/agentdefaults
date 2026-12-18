---
title: "Play preview videos follow Play's own rules, so they get their own prompts and the cover is designed with the film"
author: Quinn
date: 2026-12-18
branch: main
cost: { minutes: 14, tokens: 248442 }
id: l-6ec22e7a
scope: repo
status: active
src: agent
touches:
  - prompts/marketing/src/_play-promo-core.txt
  - prompts/marketing/src/play-promo-video-instant-proof.txt
  - prompts/marketing/src/play-promo-video-moment-story.txt
  - tools/mobile-release-automation/mra/growth_batch.py
---

## Decided
- Two new Play-listing promo prompts with different styles: Instant Proof (opens on the app's best real result, then how little it takes) and Moment Story (opens on a moment the viewer recognizes, real UI legible by 2.5 s). They share one Play-surface core file built through the existing marketing prompt build.
- Facts from Play Console Help "Add preview assets" (read 2026-12-18) that drive the design: the feature graphic is the video's cover whenever it doesn't autoplay; autoplay is muted and only the first 30 s; both orientations are supported but a portrait video must not have black bars; Google recommends core features within 10 s, at least 80% real experience, no fingers on the device, and no CTAs, "Free/New/Best/#1", prices, ratings, or testimonials.
- Each run delivers the matched feature graphic plus two alternative covers, UPLOAD.md and MEASURE.md, and uses original music.

## Tried and ruled out
- Reusing the social 9:16 promo or the launch films on Play: their end cards use store badges and CTAs, some run past 30 s, and none produce the cover.
- Licensed "royalty-free" music: Google warns copyrighted content can trigger ads even with monetization off, and Play won't show a video with ads.
- Promising a fixed conversion lift: published store-video lift figures are vendor claims that disagree with each other.

## Watch out
- Play's store listing experiments list icon, feature graphic, screenshots, and descriptions as testable, not the video. Two films can only be compared one after the other; the cover can be A/B tested.
- MRA's growth batch only carries the listing video field as expected state; it doesn't set the video URL.

In the code: prompts/marketing/src/_play-promo-core.txt, prompts/marketing/src/play-promo-video-instant-proof.txt, prompts/marketing/src/play-promo-video-moment-story.txt; tools/mobile-release-automation/mra/growth_batch.py _listing(allow_video).
