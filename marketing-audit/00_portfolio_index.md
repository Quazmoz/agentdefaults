# Quazmoz Android & Wear OS Portfolio — Marketing & Growth Audit Index

**Audit Date:** 2026-12-24  
**Mode:** Strict Read-Only Audit (zero code edits, zero git mutations, zero Play Console writes)  
**Play Developer Page:** `https://play.google.com/store/apps/dev?id=8067447984067693441`  
**Public Website Catalog:** `https://consultant.quinnfavo.com/apps` (inspected locally at `/Users/quinnfavo/Documents/git/consultant/src/data/publicAppRegistry.ts`)  
**Portfolio Control Plane:** `/Users/quinnfavo/Documents/git/android-portfolio/registry/apps.yaml`  
**Local App Workspaces:** `/Users/quinnfavo/AndroidStudioProjects/` (+ `.release-worktrees/DiagonalStats-final` & `.release-worktrees/SimpleWatchFace-final`)

---

## 1. MCP Tool Discovery & Data Surface Accounting

### Session MCP Connection State
- In this session's `<mcp_servers>`, only `supabase-mcp-server` and `trail` were connected; the local Google Play Store MCP server (`mra-agent-mcp`) was **not** registered in the active MCP host config.
- However, the exact backing toolkit (`/Users/quinnfavo/Documents/git/agentdefaults/tools/mobile-release-automation/mra`, invoked via `.venv/bin/python`) is installed and authenticated locally under service account `google-playstore@quinnfavo-com-1749138807267.iam.gserviceaccount.com` (verified via `mra-agent doctor`).
- All Play API calls were executed strictly **read-only**:
  - `Android Publisher API v3`: single temporary `edits.insert` with `commit=False, validate=False` per package (immediately deleted in `finally:` via `DELETE /edits/{edit_id}` — zero commits, zero cancellation of in-review submissions) to read `details`, `tracks`, `listings`, `images` (`icon`, `featureGraphic`, `phoneScreenshots`, `wearScreenshots`, `sevenInchScreenshots`, `tenInchScreenshots`, `tvScreenshots`), and `countryAvailability`.
  - Non-edit read endpoints: `GET /reviews` (7-day Google Play API window), `GET /subscriptions`, `GET /inappproducts`, `GET /oneTimeProducts`.
  - `Play Developer Reporting API v1beta1`: 28-day daily query on `crashRateMetricSet`, `anrRateMetricSet`, `excessiveWakeupRateMetricSet`, `stuckBackgroundWakelockRateMetricSet`, `slowStartRateMetricSet`, `lmkRateMetricSet`.
  - `Google Cloud Storage Play Bulk Reports` (`pubsite_prod_8067447984067693441`): latest 2 months (`202611`–`202612`) of `stats/installs/*_overview.csv`, `stats/store_performance/*_traffic_source.csv`, `stats/ratings/*_overview.csv`, and `stats/crashes/*_overview.csv`.

### Exact Read-Only Tools Exposed by `mra-agent-mcp` (`secure_mcp_server.py` + `mcp_play_management.py`)
| MCP Tool | Surface / Read Capability |
|---|---|
| `doctor`, `approval_policy`, `profile_get` | Local auth/profile diagnostics |
| `play_list_tracks` | Release tracks, statuses, versionCodes, releaseNotes, userFraction |
| `play_list_listings`, `play_get_listing` | Localized titles, short/full descriptions, YouTube video URLs |
| `play_list_images` | Uploaded listing image counts, IDs, SHA-256 hashes, preview URLs |
| `play_list_reviews` | User reviews modified in the **last 7 days** + developer replies |
| `play_list_products` | Subscriptions + in-app / one-time products |
| `play_country_availability`, `play_get_testers` | Country availability and Google Group testers per track |
| `play_reporting_freshness` | Freshness of Play Developer Reporting API + GCS bulk reports |

### Explicit `MISSING_FROM_MCP` Ledger (Must Verify in Play Console UI)
Every metric below is unavailable via `mra-agent-mcp` and Google's public Play APIs:
1. **Pending Review / Publishing State (`MISSING_FROM_MCP`)** — Verify in *Play Console > Publishing overview* (API tracks only show committed track releases, not pending review queues).
2. **Primary Category & up to 5 Play Store Tags (`MISSING_FROM_MCP`)** — Verify in *Play Console > Grow users > Store presence > Store settings*.
3. **Store Listing Experiments (`MISSING_FROM_MCP`)** — Verify active/past A/B tests in *Play Console > Grow users > Store presence > Store listing experiments*.
4. **Custom Store Listings (`MISSING_FROM_MCP`)** — Verify in *Play Console > Grow users > Store presence > Custom store listings*.
5. **Play Developer Page Assets & Promo Text (`MISSING_FROM_MCP`)** — Verify `140-char` promo text, `512x512` icon, `4096x2304` header graphic, and Featured App slot in *Play Console > Developer page*.
6. **Historical Reviews (>7 days old) & Total Rating Count (`N`) (`MISSING_FROM_MCP`)** — `GET /reviews` returns only the last 7 days; `ratings_*_overview.csv` reports average star rating without total rating count `N`. Verify in *Play Console > Monitor and improve > Ratings and reviews*.
7. **July 2026 Clicks / CTR Model Breakdown (`MISSING_FROM_MCP`)** — GCS `store_performance_*_traffic_source.csv` still exports `Store listing visitors / acquisitions / conversion rate` through `2026-12-17` (though it *does* include `Traffic source` and `Search term`). Verify new Clicks/CTR metrics in *Play Console > Grow users > Store performance*.
8. **Data Safety Read-Back (`MISSING_FROM_MCP`)** — Play API supports write-only CSV upload; verify live disclosures in *Play Console > Policy and programmes > App content > Data safety*.
9. **App Bundle Explorer DEX Optimization / Shrinking / Obfuscation % & Download Size (`MISSING_FROM_MCP`)** — Required for Feb 15, 2027 thresholds (>10 MB DEX). Verify in *Play Console > Test and release > App bundle explorer*.
10. **Per-Device-Model Crash/ANR Breakdown & Watch Face Battery Threshold (`MISSING_FROM_MCP`)** — Play Developer Reporting API returned aggregate daily metrics only for 5 apps above minimum user-volume privacy thresholds (`SoundLatch`, `MedTick`, `WristNote`, `CountCue`, `IntervalTimer`); verify smaller apps and per-device thresholds in *Play Console > Monitor and improve > Android vitals*.

---

## 2. Portfolio Reconciliation & Master Inventory (46 Apps)

### Cross-Source Discrepancies Flagged
| Package / App | Local Repo | `apps.yaml` | MRA Profile | Live Play API | `consultant.quinnfavo.com` | Discrepancy / Action Needed |
|---|---|---|---|---|---|---|
| `com.quazmoz.metricsplice` | Yes | Yes | Yes | **LIVE (`production`)** | **`development` ("Coming soon")** | **Site lag:** Live on Play, still listed as pre-release without Play URL on website |
| `com.quazmoz.wristdash` | Yes | Yes | Yes | **LIVE (`production` + `wear:production`)** | **`development` ("Coming soon")** | **Site lag:** Live on Play, still listed as pre-release without Play URL on website |
| `com.watchfacestudio.technicalwatchface` | `.release-worktrees/SimpleWatchFace-final` | Yes | Yes | `production:completed`, `wear:production:draft` | `development` | **Track/Site mismatch:** Phone track published while Wear production is still `draft`; only 1 phone / 2 wear screenshots |
| `com.trailvex.app` | Yes (`:app` + `:pico`) | **MISSING** | Yes (`trailvex`) | `internal:completed` | `development` | **Registry gap:** Missing from `android-portfolio/registry/apps.yaml`; pre-production |
| `com.quinnfavo.wristreact` | Yes | Yes | Yes (`wristreact`) | **NOT FOUND (404)** | **MISSING** | **Unpublished:** Local repo + MRA profile exist, not yet created in Play Console or website |
| `com.quazmoz.planetwright` | Yes (Godot) | Yes | **MISSING** | **NOT FOUND (404)** | `development` | **Pre-Play Godot app:** Local Godot project + `apps.yaml`, no MRA profile or Play Console app yet |
| `com.quazmoz.thoughtferry` | Yes (`:app` + `:wear` per `apps.yaml`) | `android_wear` | Yes | `production` only (**no `wear:production`**) | `android` | **Module/Play mismatch:** `:wear` module exists in `apps.yaml` note, not shipped to `wear:production` and 0 Wear screenshots |
| `com.quazmoz.wristexposure`, `wearrelay`, `morrowstead`, `slatsstats` | Yes | Yes | Yes | Live | Live, **blank `price` field** | **Website parity gap:** Missing `price` label on `consultant.quinnfavo.com` |
| `com.quinnfavo.soundlatch` | Yes | Yes | Yes | Live (6,298 active) | Live, **blank `platformCategory`** | **Website parity gap:** Flagship app missing `platformCategory` on website |
| `com.quazmoz.wristrevive` | Yes | `android_wear` | Yes | `production` + `wear:production` | `wear-os` only | **Website platform mismatch:** Ships phone + Wear on Play, labeled `wear-os` only on site |
| `InferBridge`, `CLIHarbor` | Not Android Play apps | N/A | N/A | N/A | `open-source` | Correctly excluded from Google Play portfolio audit |

### Master 46-App Table (Ordered by Audit Batch / Active Device Priority)

| # | Batch | App Name (Play Title / Repo) | Package ID | Form Factor | Local Path | Play Track / Review State | Active Devices (GCS) | 30d Installs / Rating | Play / Code Locales | Audit Status |
|---:|---:|---|---|---|---|---|---:|---:|---:|---|
| 1 | B1 | SoundLatch: Keep Speaker Awake | `com.quinnfavo.soundlatch` | Phone (+Tablet/TV assets) | `~/AndroidStudioProjects/SoundLatch` | `production:completed` (`MISSING_FROM_MCP`: review queue) | 6,298 | 12,131 / **3.31★** | 14 / 18 | Complete |
| 2 | B1 | MedTick: Medication Reminder | `com.medtick` | Phone + Wear OS | `~/AndroidStudioProjects/medtick-wear` | `production` + `wear:production` | 623 | 321 / **3.71★** | 29 / 11 | Complete |
| 3 | B1 | WristNote: Voice Notes & Lists | `com.quazmoz.wristnote` | Phone + Wear OS | `~/AndroidStudioProjects/WristNote` | `production` + `wear:production` | 359 | 254 / **3.40★** | 11 / 18 | Complete |
| 4 | B1 | FidgetDrop Haptic Fidget | `com.quazmoz.fidgetdrop` | Phone | `~/AndroidStudioProjects/fidgetdrop-android-haptic-fidget-app` | `production:completed` | 340 | 355 / **4.17★** | 15 / 23 | Complete |
| 5 | B1 | FidgetDrop: Watch Fidget Toys | `com.quazmoz.fidgetdrop.wear` | Wear OS | `~/AndroidStudioProjects/wearos-haptic-fidget-app` | `wear:production:completed` | 229 | 149 / **2.00★** | 8 / 24 | Complete |
| 6 | B2 | Haptic Interval Timer: HIIT | `com.quazmoz.intervaltimer` | Wear OS | `~/AndroidStudioProjects/IntervalTimer` | `wear:production:completed` | 209 | 85 / **2.33★** | 11 / 27 | Complete |
| 7 | B2 | WebHookDeck: Watch Webhooks | `com.quazmoz.webhookdeck` | Phone + Wear OS | `~/AndroidStudioProjects/WebHookDeck` | `production` + `wear:production` | 182 | 80 / **5.00★** | 10 / 16 | Complete |
| 8 | B2 | CountCue: Wear OS Multi Timer | `com.countcue` | Wear OS | `~/AndroidStudioProjects/CountCue` | `wear:production:completed` | 119 | 74 / **5.00★** | 29 / 11 | Complete |
| 9 | B2 | WristRandom: Randomizer | `com.quazmoz.wristrandom` | Wear OS | `~/AndroidStudioProjects/WristRandom` | `wear:production:completed` | 114 | 77 / N/A | 10 / 10 | Complete |
| 10 | B2 | WristPet: Habit Tracker | `com.quazmoz.wristpet` | Phone + Wear OS | `~/AndroidStudioProjects/WristPet` | `production` + `wear:production` | 98 | 55 / **1.00★** | 12 / 23 | Complete |
| 11 | B3 | Tally Counter for Wear OS | `com.simplecounter` | Wear OS | `~/AndroidStudioProjects/simplecounter` | `wear:production:completed` | 87 | 20 / N/A | 29 / 36 | Complete |
| 12 | B3 | BaroGuard: Wear OS Barometer | `com.quazmoz.baroguard` | Wear OS | `~/AndroidStudioProjects/BaroGuard` | `wear:production:completed` | 82 | 31 / **3.00★** | 29 / 28 | Complete |
| 13 | B3 | FlickDeck: Gesture Shortcuts | `com.quazmoz.flickdeck` | Phone + Wear OS | `~/AndroidStudioProjects/FlickDeck` | `production` + `wear:production` | 66 | 50 / **5.00★** | 8 / 13 | Complete |
| 14 | B3 | WristSense: Sensor Dashboard | `com.quazmoz.wristsense` | Wear OS | `~/AndroidStudioProjects/WristSense` | `wear:production`, `internal:draft` | 47 | 30 / **2.50★** | 9 / 18 | Complete |
| 15 | B3 | WristBridge: Complications | `com.quazmoz.wristbridge` | Phone + Wear OS | `~/AndroidStudioProjects/WristBridge` | `production` + `wear:production` | 45 | 26 / N/A | 9 / 15 | Complete |
| 16 | B4 | WristCapture: Phone Screenshot | `com.quazmoz.wristcapture` | Phone + Wear OS | `~/AndroidStudioProjects/WristCapture` | `production` + `wear:production` | 37 | 27 / N/A | 8 / 11 | Complete |
| 17 | B4 | Compound Tally: Multi Counter | `com.quazmoz.compoundtally` | Wear OS | `~/AndroidStudioProjects/CompoundTallyTracker` | `wear:production:completed` | 34 | 5 / N/A | 29 / 21 | Complete |
| 18 | B4 | WearRelay: iPhone to Wear OS | `com.quazmoz.wearrelay` | Wear OS | `~/AndroidStudioProjects/WearRelay` | `wear:production`, `internal:draft` | 26 | 37 / N/A | 21 / 21 | Complete |
| 19 | B4 | MotionGuard: Motion Alarm | `com.quazmoz.motionguard` | Phone + Wear OS | `~/AndroidStudioProjects/MotionGuard` | `production` + `wear:production` | 25 | 20 / **5.00★** | 8 / 23 | Complete |
| 20 | B4 | JetLag: World Clock & Weather | `com.quinnfavo.jetlag` | Phone + Wear OS | `~/AndroidStudioProjects/JetLag` | `production` + `wear:production` | 24 | 10 / N/A | 8 / 24 | Complete |
| 21 | B5 | Haptic Stage Timer for Talks | `com.quazmoz.hapticstagedirector` | Wear OS | `~/AndroidStudioProjects/HapticStageDirector` | `wear:production`, `production:draft` | 20 | 7 / N/A | 8 / 23 | Complete |
| 22 | B5 | WristRevive: Battery Tests | `com.quazmoz.wristrevive` | Phone + Wear OS | `~/AndroidStudioProjects/WristRevive` | `production` + `wear:production` | 18 | 16 / N/A | 8 / 23 | Complete |
| 23 | B5 | WristConvert: Unit Converter | `com.quazmoz.wristconvert` | Wear OS | `~/AndroidStudioProjects/WristConvert` | `wear:production:completed` | 17 | 12 / N/A | 29 / 20 | Complete |
| 24 | B5 | PressDeck: Button Remapper | `com.quazmoz.pressdeck` | Phone | `~/AndroidStudioProjects/PressDeck` | `production:completed` | 16 | 17 / **4.50★** | 8 / 8 | Complete |
| 25 | B5 | WatchCheck: Smartwatch Tester | `com.quazmoz.watchcheck` | Wear OS | `~/AndroidStudioProjects/WatchCheck` | `wear:production:completed` | 16 | 6 / N/A | 8 / 20 | Complete |
| 26 | B6 | Color Glow: Watch Flashlight | `com.colorglow` | Wear OS | `~/AndroidStudioProjects/colorglow` | `wear:production:completed` | 14 | 1 / N/A | 8 / 38 | Complete |
| 27 | B6 | dbGuard: Noise & Decibel Meter | `com.quazmoz.dbguard` | Wear OS | `~/AndroidStudioProjects/dbGuard` | `wear:production` | 14 | 3 / N/A | 8 / 19 | Complete |
| 28 | B6 | FlexLog: Gym & Workout Tracker | `com.flexlog` | Phone + Wear OS | `~/AndroidStudioProjects/flexlog-wear` | `production` + `wear:production` | 13 | 13 / N/A | 29 / 23 | Complete |
| 29 | B6 | WalkReset: Walking Reminder | `com.quazmoz.walkreset` | Wear OS | `~/AndroidStudioProjects/WalkReset` | `wear:production`, `internal:draft` | 12 | 5 / **5.00★** | 27 / 27 | Complete |
| 30 | B6 | SquadTap: Random Team Picker | `com.quinnfavo.squadtap` | Wear OS | `~/AndroidStudioProjects/SquadTap` | `wear:production`, `production:draft` | 6 | 1 / N/A | 13 / 25 | Complete |
| 31 | B7 | AdHocKit: Event Check-In Tools | `com.quazmoz.adhockit` | Phone | `~/AndroidStudioProjects/AdHocKit` | `production:completed` | 5 | 1 / N/A | 9 / 11 | Complete |
| 32 | B7 | WristLux: Watch Light Meter | `com.quazmoz.wristlux` | Wear OS | `~/AndroidStudioProjects/WristLux` | `wear:production:completed` | 5 | 3 / N/A | 29 / 36 | Complete |
| 33 | B7 | Morrowstead: 3D Habit Tracker | `com.quazmoz.morrowstead` | Phone + Wear OS | `~/AndroidStudioProjects/Morrowstead` | `production` + `wear:production` | 4 | 6 / N/A | 8 / 20 | Complete |
| 34 | B7 | DriftCue: Posture Reminder | `com.quazmoz.driftcue` | Phone | `~/AndroidStudioProjects/DriftCue` | `production:completed` | 2 | 3 / N/A | 8 / 15 | Complete |
| 35 | B7 | FetchAhead: Offline Reader | `com.quazmoz.fetchahead` | Phone | `~/AndroidStudioProjects/FetchAhead` | `production:completed` | 2 | 4 / N/A | 8 / 15 | Complete |
| 36 | B8 | ThoughtFerry: Quick Capture | `com.quazmoz.thoughtferry` | Phone (+local `:wear`) | `~/AndroidStudioProjects/ThoughtFerry` | `production:completed` (no Wear track) | 2 | 0 / N/A | 8 / 16 | Complete |
| 37 | B8 | WristExposure: UV Index & Cold | `com.quazmoz.wristexposure` | Wear OS | `~/AndroidStudioProjects/WristExposure` | `wear:production:completed` | 2 | 4 / N/A | 8 / 24 | Complete |
| 38 | B8 | MetricSplice: Personal Stats | `com.quazmoz.metricsplice` | Phone | `~/AndroidStudioProjects/MetricSplice` | `production:completed` | 1 | 0 / N/A | 9 / 20 | Complete |
| 39 | B8 | TrafficDeck: Network Planner | `com.quazmoz.trafficdeck` | Phone | `~/AndroidStudioProjects/TrafficDeck` | `production:completed` | 1 | 3 / N/A | 8 / 20 | Complete |
| 40 | B8 | RallyCue: Tennis Scorekeeper | `com.quazmoz.rallycue` | Wear OS | `~/AndroidStudioProjects/RallyCue` | `wear:production`, `production:draft` | 0 | 2 / N/A | 11 / 22 | Complete |
| 41 | B9 | WristDash: Watch Dashboard | `com.quazmoz.wristdash` | Phone + Wear OS | `~/AndroidStudioProjects/WristDash` | `production` + `wear:production` | N/A | N/A / N/A | 8 / 30 | Complete |
| 42 | B9 | Diagonal Stats Watch Face | `com.watchfacestudio.slatsstats` | Watch Face (Wear OS) | `~/AndroidStudioProjects/.release-worktrees/DiagonalStats-final` | `production` + `wear:production` | N/A | N/A / N/A | 8 / 37 | Complete |
| 43 | B9 | Simple Watch Face | `com.watchfacestudio.technicalwatchface` | Watch Face (Wear OS) | `~/AndroidStudioProjects/.release-worktrees/SimpleWatchFace-final` | `production:completed`, `wear:production:draft` | 0 | 2 / N/A | 1 / 25 | Complete |
| 44 | B9 | Trailvex: Survival Skills | `com.trailvex.app` | Phone + XR/PICO (`:pico`) | `~/AndroidStudioProjects/Trailvex` | `internal:completed` (pre-launch) | N/A | N/A / N/A | 1 / 1 | Complete |
| 45 | B9 | WristReact (Unpublished) | `com.quinnfavo.wristreact` | Phone + Wear OS | `~/AndroidStudioProjects/WristReact` | Not created in Play Console | N/A | N/A / N/A | 0 / 11 | Complete |
| 46 | B10 | PlanetWright (Godot, Unpublished) | `com.quazmoz.planetwright` | Phone (Godot 3D/Sim) | `~/AndroidStudioProjects/PlanetWright` | Not created in Play Console | N/A | N/A / N/A | 0 / 0 | Complete |

---

## 3. Audience / Value Clusters & Cannibalization Map

1. **Cluster 1 — Wear OS Timers, Counters & Scorekeepers (7 apps):**
   - `CountCue` (119), `IntervalTimer` (209), `SimpleCounter` (87), `CompoundTally` (34), `HapticStageDirector` (20), `SquadTap` (6), `RallyCue` (0)
   - *Cannibalization watch:* `SimpleCounter` vs `CompoundTally` overlap heavily on Wear OS tally-counter intent; `CountCue` vs `IntervalTimer` vs `HapticStageDirector` share "haptic watch timer" intent. Differentiate strictly by job-to-be-done (single tap tally vs multi-item/grouped tally; parallel kitchen/laundry timers vs HIIT work/rest vs silent stage/speech cues).
2. **Cluster 2 — Wear OS Hardware Sensors & Diagnostics (7 apps):**
   - `BaroGuard` (82), `WristSense` (47), `WristRevive` (18), `WatchCheck` (16), `dbGuard` (14), `WristLux` (5), `WristExposure` (2)
   - *Cannibalization watch:* `WatchCheck` (hardware tester) vs `WristSense` (live sensor dashboard) vs `WristRevive` (battery test) overlap on watch diagnostic/sensor intent. Strong cross-promo hub potential: `WristSense` ↔ `BaroGuard` ↔ `dbGuard` ↔ `WristLux` ↔ `WatchCheck`.
3. **Cluster 3 — Power-User Automation, Companion Bridges & Remotes (8 apps):**
   - `WebHookDeck` (182), `FlickDeck` (66), `WristBridge` (45), `WristCapture` (37), `WearRelay` (26), `PressDeck` (16), `TrafficDeck` (1), `WristDash` (new)
   - *Cannibalization watch:* `FlickDeck` (watch gestures -> phone actions) vs `PressDeck` (phone hardware button remapper) vs `WebHookDeck` (HTTP/homelab webhooks) are complementary—NOT cannibalistic—and form the highest-LTV developer/homelab cross-promo ring (`WebHookDeck` → `WristBridge` / `WristDash` / `FlickDeck` / `PressDeck`).
4. **Cluster 4 — Health, Routines & Habit Gamification (6 apps):**
   - `MedTick` (623), `WristPet` (98), `FlexLog` (13), `WalkReset` (12), `Morrowstead` (4), `DriftCue` (2)
   - *Cannibalization watch:* `WristPet` (2D virtual pet habit tracker, 1.0★) vs `Morrowstead` (3D habit tracker, 4 active) directly compete on "gamified habit tracker" intent—need clear positioning split or consolidation.
5. **Cluster 5 — Audio, Haptic Sensory & Focus / Capture Utilities (7 apps):**
   - `SoundLatch` (6,298 — **portfolio juggernaut**), `WristNote` (359), `FidgetDrop Phone` (340), `FidgetDrop Wear` (229), `WristRandom` (114), `ThoughtFerry` (2), `FetchAhead` (2)
   - *Cannibalization watch:* `WristNote` (voice notes & lists on watch+phone, 359 active) vs `ThoughtFerry` (quick capture phone+watch, 2 active) compete directly on quick-capture intent. `FidgetDrop Phone` (4.17★) vs `FidgetDrop Wear` (2.00★) split brand equity—fix Wear rating urgently before cross-promoting.
6. **Cluster 6 — Everyday Utility, Security & Travel Tools (6 apps):**
   - `MotionGuard` (25, 5.0★), `JetLag` (24), `WristConvert` (17), `ColorGlow` (14), `AdHocKit` (5), `MetricSplice` (1)
7. **Cluster 7 — Watch Faces & Interactive / 3D / XR Bets (5 apps):**
   - `Diagonal Stats Watch Face`, `Simple Watch Face`, `Trailvex` (Android + PICO XR), `WristReact` (unpublished), `PlanetWright` (Godot, unpublished)

---

## 4. Play Developer Page Readiness Audit

- **Developer Page URL:** `https://play.google.com/store/apps/dev?id=8067447984067693441`
- **Live Play Developer Page fields (`MISSING_FROM_MCP`):** Google Play Developer API does not expose Developer Page metadata. Verify manually in *Play Console > Developer page*:
  1. **140-char promotional text:** Must clearly frame Quazmoz as *"Local-first Android & Wear OS utilities—no accounts, no subscriptions—for audio, automation, sensors, and daily routines."* (Check current copy in Console.)
  2. **512×512 Developer Icon & 4096×2304 Header Image:** Verify both are uploaded, non-blurry, and branded consistently with `consultant.quinnfavo.com/apps`.
  3. **Featured App Selection:** Pin **`SoundLatch`** (only after raising its 3.31★ rating > 4.0★) or **`MedTick`** / **`WebHookDeck`** (5.0★, strong visual appeal, phone+Wear showcase) as the Featured App.
  4. **Website Consistency:** All 44 live Play apps inspected carry `contactEmail: quazmoz@vivaldi.net` and `contactWebsite: https://consultant.quinnfavo.com/apps/<slug>` (verified in `edits.details`, exceptions flagged in per-app audits). However, `consultant.quinnfavo.com/apps` currently has **2 live apps mislabeled as `"development"` (`MetricSplice`, `WristDash`)**, **4 live apps with blank `price`**, and **1 flagship (`SoundLatch`) with blank `platformCategory`**—fixing those site parity errors strengthens Gemini / Ask Play entity grounding across the whole portfolio.
