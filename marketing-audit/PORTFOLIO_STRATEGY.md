# Quazmoz Portfolio Marketing & Growth Strategy (2026–2027)

**Audit Date:** 2026-12-24  
**Scope:** 46 Apps (44 Live/Internal on Google Play, 2 Pre-Play Local Repos)  
**Verified Portfolio Footprint (GCS Bulk Reports, Nov–Dec 2026):**
- **Total Active Devices:** **`9,214`** (`SoundLatch` alone = `6,298` / `68.4%`)
- **Total 30-Day Device Installs:** **`13,946`** (`SoundLatch` alone = `12,131` / `87.0%`)
- **Rating Split:** **8 apps `< 4.0★`** (representing **`8,047` active devices = `87.3%` of portfolio!**), **7 apps `≥ 4.0★`**, **29 live apps unrated (`<5` ratings)**.
- **Systemic Portfolio Leaks Discovered Across Code & Play:**
  1. **Zero In-App Cross-Promotion (`0 / 46` apps):** Not a single app links to `https://play.google.com/store/apps/dev?id=8067447984067693441` or sibling Quazmoz apps!
  2. **29 Silent `ReviewManager` Gaps:** `41` repos import the Google Play Review Gradle dependency, yet only **`12`** actually invoke `ReviewManagerFactory` — leaving **`29`** apps with dead dependencies and unrecovered low/missing ratings!
  3. **Asymmetric Localization Mismatch:** **`6`** apps advertise *more* Play languages than their APK translates (users land in English UI!), while **`33`** apps ship translated code locales that have *zero* Play Store listing metadata!
  4. **Website ↔ Play Entity Drift (`consultant.quinnfavo.com`):** `2` live Play apps (`MetricSplice`, `WristDash`) are still listed as `"development" / "Coming soon"`; `4` live apps have blank `price`; `SoundLatch` has blank `platformCategory`; `WristRevive` & `FlexLog` are mislabeled `wear-os` only; `4` Play apps still point `details.contactWebsite` to `quazmoz.blogspot.com` (`SimpleCounter`, `ColorGlow`, `DiagonalStats`) or wrong paths (`WristExposure` → `/privacy/`, `FlexLog` → `/apps`, `SimpleWatchFace` → bug-report query string); **`0` live apps populate `videoUrl` on the website** despite **34 apps** having YouTube demo videos live on Play!

---

## 1. Master Portfolio Scorecard (All 46 Apps, Scored 1–5)

*Scale: `1` = Critical blocker / broken, `2` = Weak / major gap, `3` = Adequate / mixed, `4` = Strong / minor polish, `5` = Best-in-class / ready to scale.*

| # | App | Package ID | Active | Rating | ASO & AI-Search | Visual / Creative | In-Code Conv & Ret | Vitals / Battery Risk* | Monetization Clarity | Growth Potential |
|---:|---|---|---:|---:|---:|---:|---:|---:|---:|---:|
| 1 | SoundLatch | `com.quinnfavo.soundlatch` | 6,298 | 3.31★ | 3 | 4 | 4 | **2** | 4 | **5** |
| 2 | MedTick | `com.medtick` | 623 | 3.71★ | 2 | 4 | 3 | 3 | 4 | **5** |
| 3 | WristNote | `com.quazmoz.wristnote` | 359 | 3.40★ | 2 | 3 | 4 | 4 | 4 | **5** |
| 4 | FidgetDrop Phone | `com.quazmoz.fidgetdrop` | 340 | 4.17★ | 3 | 4 | 4 | 4 | 4 | **4** |
| 5 | FidgetDrop Wear | `com.quazmoz.fidgetdrop.wear` | 229 | 2.00★ | 2 | 4 | 3 | 3 | 3 | **4** |
| 6 | IntervalTimer | `com.quazmoz.intervaltimer` | 209 | 2.33★ | 3 | 3 | 3 | 3 | 4 | **4** |
| 7 | WebHookDeck | `com.quazmoz.webhookdeck` | 182 | 5.00★ | 4 | 4 | 4 | 4 | 4 | **5** |
| 8 | CountCue | `com.countcue` | 119 | 5.00★ | 2 | 4 | 4 | **2** | 4 | **4** |
| 9 | WristRandom | `com.quazmoz.wristrandom` | 114 | `<5` | 3 | 4 | 3 | 3 | 4 | **4** |
| 10 | WristPet | `com.quazmoz.wristpet` | 98 | 1.00★ | 2 | 3 | 3 | 3 | 4 | **4** |
| 11 | SimpleCounter | `com.simplecounter` | 87 | `<5` | 3 | 4 | 3 | **2** | 5 | **3** |
| 12 | BaroGuard | `com.quazmoz.baroguard` | 82 | 3.00★ | 3 | 4 | 3 | 3 | 5 | **4** |
| 13 | FlickDeck | `com.quazmoz.flickdeck` | 66 | 5.00★ | 4 | 3 | 4 | 3 | 4 | **4** |
| 14 | WristSense | `com.quazmoz.wristsense` | 47 | 2.50★ | 2 | 4 | 3 | 3 | 2 | **3** |
| 15 | WristBridge | `com.quazmoz.wristbridge` | 45 | `<5` | 4 | 3 | 4 | 4 | 4 | **4** |
| 16 | WristCapture | `com.quazmoz.wristcapture` | 37 | `<5` | 3 | 3 | 3 | 4 | 3 | **3** |
| 17 | CompoundTally | `com.quazmoz.compoundtally` | 34 | `<5` | 2 | 4 | 3 | 4 | 4 | **2** |
| 18 | WearRelay | `com.quazmoz.wearrelay` | 26 | `<5` | 3 | 3 | 3 | 3 | 3 | **5** |
| 19 | MotionGuard | `com.quazmoz.motionguard` | 25 | 5.00★ | 3 | 4 | 3 | 3 | 4 | **4** |
| 20 | JetLag | `com.quinnfavo.jetlag` | 24 | `<5` | 3 | 4 | 4 | **2** | 4 | **3** |
| 21 | HapticStageTimer | `com.quazmoz.hapticstagedirector` | 20 | `<5` | 3 | 4 | 3 | 4 | 4 | **3** |
| 22 | WristRevive | `com.quazmoz.wristrevive` | 18 | `<5` | 3 | 4 | 3 | 4 | 4 | **3** |
| 23 | WristConvert | `com.quazmoz.wristconvert` | 17 | `<5` | 3 | 4 | 3 | 4 | 4 | **3** |
| 24 | PressDeck | `com.quazmoz.pressdeck` | 16 | 4.50★ | 4 | 3 | 4 | 4 | 5 | **5** |
| 25 | WatchCheck | `com.quazmoz.watchcheck` | 16 | `<5` | 3 | 3 | 3 | 4 | 5 | **4** |
| 26 | ColorGlow | `com.colorglow` | 14 | `<5` | 2 | 4 | 3 | 4 | 3 | **2** |
| 27 | dbGuard | `com.quazmoz.dbguard` | 14 | `<5` | 4 | 4 | 3 | 3 | 5 | **4** |
| 28 | FlexLog | `com.flexlog` | 13 | `<5` | 3 | 4 | 4 | 4 | 4 | **4** |
| 29 | WalkReset | `com.quazmoz.walkreset` | 12 | 5.00★ | 4 | 4 | 2 | 4 | 4 | **3** |
| 30 | SquadTap | `com.quinnfavo.squadtap` | 6 | `<5` | 3 | 4 | 3 | 4 | 4 | **1** |
| 31 | AdHocKit | `com.quazmoz.adhockit` | 5 | `<5` | 3 | 3 | 3 | 3 | 3 | **3** |
| 32 | WristLux | `com.quazmoz.wristlux` | 5 | `<5` | 2 | 4 | 3 | 3 | 5 | **3** |
| 33 | Morrowstead | `com.quazmoz.morrowstead` | 4 | `<5` | 4 | 4 | 5 | 4 | 4 | **5** |
| 34 | DriftCue | `com.quazmoz.driftcue` | 2 | `<5` | 3 | 3 | 3 | 3 | 4 | **3** |
| 35 | FetchAhead | `com.quazmoz.fetchahead` | 2 | `<5` | 3 | 3 | 4 | 3 | 3 | **4** |
| 36 | ThoughtFerry | `com.quazmoz.thoughtferry` | 2 | `<5` | 3 | 3 | 3 | 4 | 3 | **4** |
| 37 | WristExposure | `com.quazmoz.wristexposure` | 2 | `<5` | 2 | 3 | 3 | 3 | 4 | **3** |
| 38 | MetricSplice | `com.quazmoz.metricsplice` | 1 | `<5` | 3 | 4 | 3 | 4 | 4 | **4** |
| 39 | TrafficDeck | `com.quazmoz.trafficdeck` | 1 | `<5` | 2 | 3 | 3 | 3 | 4 | **4** |
| 40 | RallyCue | `com.quazmoz.rallycue` | 0 | `<5` | 3 | 2 | 2 | 3 | 4 | **3** |
| 41 | WristDash | `com.quazmoz.wristdash` | New | `<5` | 2 | 3 | 3 | 4 | 4 | **5** |
| 42 | DiagonalStats WF | `com.watchfacestudio.slatsstats` | New | `<5` | 2 | 3 | 3 | 4 | 4 | **2** |
| 43 | Simple Watch Face | `com.watchfacestudio.technicalwatchface` | 0 | `<5` | **1** | **1** | 3 | 4 | 4 | **1** |
| 44 | Trailvex | `com.trailvex.app` | Int | `<5` | 4 | 3 | 5 | 3 | 5 | **5** |
| 45 | WristReact | `com.quinnfavo.wristreact` | Pre | N/A | **1** | 3 | 2 | 4 | 4 | **3** |
| 46 | PlanetWright | `com.quazmoz.planetwright` | Pre | N/A | 3 | 1 | 3 | 3 | 3 | **5** |

*\*Vitals/Battery Risk: higher score = healthier / lower risk; `2` flags active crash/ANR spikes (`SoundLatch`, `CountCue`, `SimpleCounter`, `JetLag`).*

---

## 2. Tiered Effort vs. Impact Matrix

### Tier 1 — Quick Wins (This Week, Zero/Minimal Code, Massive ROI)
1. **Triage & Reply to All Negative Reviews Driving `<4.0★` Across the Top 8 Traffic Apps (`SoundLatch` 3.31★, `MedTick` 3.71★, `WristNote` 3.40★, `FidgetDrop Wear` 2.00★, `IntervalTimer` 2.33★, `WristPet` 1.00★, `BaroGuard` 3.00★, `WristSense` 2.50★):**
   - Pull full historical 1★–3★ reviews in *Play Console > Ratings and reviews* (`MISSING_FROM_MCP`), respond constructively to every unanswered negative review, and fix the #1 expectation mismatch per app.
2. **Promote Ready Internal Releases Waiting in Play Console:**
   - `IntervalTimer` `1.19.5` (Strong default vibration!), `FidgetDrop Wear` `2.11.5` (+3 fidgets, domino fix!), `BaroGuard` `2.5.0` (Session log + 13 languages closing the 29-vs-16 locale gap!), `HapticStageDirector` `1.0.14` (Alarm-channel Strong cues!), `dbGuard` `1.4.10` (Threshold dial!), `MedTick` `4.2.19`, `WristNote` `1.3.13`, `WebHookDeck` `1.3.9`, `MotionGuard` `0.1.10`, `JetLag` `1.11.9`.
3. **Fix Immediate Play Metadata & Website Parity Bugs (1-Day Batch):**
   - **Play `details.contactWebsite` fixes:** `SimpleCounter` (`blogspot.com` → `/apps/tally-counter`), `ColorGlow` (`blogspot.com` → `/apps/color-glow`), `DiagonalStats` (`blogspot.com` → `/apps/diagonal-stats`), `WristExposure` (`/privacy/` → `/apps/wristexposure`), `FlexLog` (`/apps` → `/apps/flexlog-wear`), `SimpleWatchFace` (strip raw `?type=bug` query URL). Review exposed `contactPhone` on `SimpleCounter`, `ColorGlow`, and `JetLag`.
   - **`consultant.quinnfavo.com` fixes:** Flip `MetricSplice` and `WristDash` from `development` → `live` with live Play URLs; populate blank `price`/`purchaseModel` on `WearRelay`, `Morrowstead`, `WristExposure`, `DiagonalStats`; add `"optional rewarded access"` on `WristCapture`, `AdHocKit`, `FetchAhead`, `ThoughtFerry`; fix `platformCategory` on `SoundLatch` (`android`), `WristRevive` (`android-wear-os`), `FlexLog` (`android-wear-os`); set `hasComplication: true` on `CompoundTally` & `hasTile: true` on `SquadTap`; wire `videoUrl` for all **34** apps that already have live Play YouTube demos!
   - **High-Impact Copy Fixes (Exact Proposed Strings in Per-App Files):**
     - `SoundLatch`: Pre-qualify generic `"bluetooth"` searchers (*"keeps connected speakers awake; not a pairing/volume tool"*) to stop 8,337/mo mis-install churn.
     - `WristSense`: Stop leading Short Description with Pro-locked `"dB meter"` — lead with free Compass, Level, G-force!
     - `WristDash`: Expand `47`-char Short Description to `79` chars naming Home Assistant lights/scenes/sensors/Tile.
     - `TrafficDeck`: Retitle `Network Planner` → **`TrafficDeck: Per-App Router`** (`29/30`).
     - `WristRandom` (`23→30`), `WristPet` (`23→29`), `FidgetDrop Phone` (`24→29`), `MotionGuard` (`25→29`), `WristLux` (`58→79` short): Upgrade underutilized titles/shorts & fill empty production release notes on `WristPet`, `FetchAhead`, `MetricSplice`.
4. **Fix Missing Screenshot Counts & Bad Local Assets:**
   - Add ≥2 Wear screenshots to bring **`WristBridge` (3), `WristCapture` (3), `WearRelay` (3), `RallyCue` (3)** to **5+** (featuring eligibility!).
   - Fix `WristNote`'s Screenshot 1 (ensure it is NOT `01-inbox-empty.png` — huge `2.23%` conversion leak on `8,373` visitors/mo!).
   - Flatten alpha channels on local listing PNGs (`WristPet` 24, `DiagonalStats` 22, `FetchAhead` 12, `WristNote` 12, `AdHocKit` 8, `PressDeck` 4 TV, `SoundLatch` TV banner, `WristExposure` feature graphic) and resize `PressDeck`'s `3072×5504` phone JPG (exceeds `3840px` max!).
5. **Reconcile the 6 Localization Over-Promises (`Play > Code`):**
   - On `MedTick` (29 vs 11), `CountCue` (29 vs 11), `WristConvert` (29 vs 20), `CompoundTally` (29 vs 21), `FlexLog` (29 vs 23), and `BaroGuard` (promote `2.5.0` for 28/29): either ship translated strings or unpublish unlocalized Play locales so users stop landing in English UI!

### Tier 2 — High-Leverage Code / UX Upgrades (Next 2–4 Weeks)
1. **Fix Active Crash / ANR Spikes First (Visibility Protection):**
   - `SoundLatch` (`1.39%` max crash / `1.35%` max ANR, 25 ANRs in 30d — **above Play bad-behavior thresholds!**)
   - `CountCue` (`20` crashes, `10` ANRs on 119 active devices — protect its `5.00★`!)
   - `SimpleCounter` (`9` ANRs on 87 devices), `WristRandom` (`6` ANRs on 114 devices), `JetLag` (`15` crashes on 24 devices — verify `1.11.9` fix!).
2. **Roll Out Shared In-App Review Coordinator to Top 15 Missing Apps:**
   - Wire `ReviewManagerFactory` (dependency is ALREADY in Gradle!) at genuine moments of success on: **`MedTick`, `FidgetDrop Wear`, `IntervalTimer`, `CountCue`, `WristRandom`, `WristPet`, `SimpleCounter`, `BaroGuard`, `WristSense`, `WristCapture`, `WearRelay`, `MotionGuard`, `dbGuard`, `WalkReset`, `WristDash`**.
3. **Roll Out Lightweight `"More by Quazmoz"` Cross-Promo Component Across Top 15 Active Apps (Starting with `SoundLatch`'s 6,298 Users!):**
   - See Section 3 below — zero network calls, zero ads, instant free internal distribution!
4. **Publish Localized Play Metadata for the 33 Apps That Already Ship Translated Strings:**
   - Highest immediate ROI (high conversion / high traffic): `FidgetDrop Wear` (+16 langs), `IntervalTimer` (+16), `WristDash` (+22), `JetLag` (+16), `MotionGuard` (+15), `dbGuard` (+11), `FidgetDrop Phone` (+8), `WebHookDeck` (+8), `WristNote` (+7), `SoundLatch` (+4).
5. **Wear OS Battery, Complication & APK Bloat Sweep:**
   - Change polling `UPDATE_PERIOD_SECONDS` to event-driven `0` on `FlickDeck` (`300s`!), `WristSense` (`600s`!), and `MedTick` (`900s`). Audit `PARTIAL_WAKE_LOCK` timeouts on `IntervalTimer`, `FlickDeck`, `dbGuard`, `RallyCue` (March 2026 5% penalty).
   - Add Wear OS Tile + Complication to **`WalkReset`** (5.0★ but 2.4% conv without them!) and **`RallyCue`**; bump `targetSdk=35 → 36` on `WearRelay`, `Morrowstead:wear`, `WristExposure`, `RallyCue`, `ThoughtFerry:wear`, `DiagonalStats`.
   - Strip **~10 MB of unused raster icon PNG bloat** bundled inside `res/drawable*`/`mipmap*`: `Trailvex` (`5.31 MB`), `AdHocKit` (`1.39 MB`), `FetchAhead` (`1.24 MB`), `DriftCue` (`950 KB`), `WristNote` (`570 KB`), `FidgetDrop Phone` (`384 KB`), `WristSense` (`383 KB`), `WristLux` (`347 KB`), `FidgetDrop Wear` (`345 KB`), `WalkReset` (`255 KB`), `WatchCheck` (`248 KB`), `RallyCue` (`244 KB`), `WristConvert` (`227 KB`).
6. **Record Missing 30s YouTube Shorts Demos for Top Visual Apps:**
   - Priority order: **`FlickDeck`** (5.0★ gesture demo!), **`WristDash`** (Home Assistant Tile!), **`IntervalTimer`** (209 active HIIT!), **`Trailvex`** (3D campfire + Pips!), **`TrafficDeck`** (dashcam Wi-Fi + 5G!), **`WatchCheck`**, **`RallyCue`**.

### Tier 3 — Strategic Bets & Consolidate / Sunset Calls
- **Go-Big Strategic Bets (High LTV / Breakout Potential):**
  1. **`SoundLatch`** — Already `6,298` active / `12,131` installs/mo. Fixing its `3.31★` rating → `4.3★+`, curing ANRs, and using it to cross-promote the rest of the portfolio is the single biggest wealth lever you own.
  2. **`Trailvex`** — Only app with subscription (`trailvex_plus_monthly`) + World Pass + consumables + Pips mascot + 185 source citations + PICO XR. Compress 5.3 MB PNG bloat, cut launch Shorts trailer, launch cleanly, and nominate for **New-Launch Featuring** & **Apps Innovation Corner**!
  3. **Smart-Home / Power-User Wear Trilogy (`WebHookDeck` 5.0★ + `WristDash` + `WristBridge` + `FlickDeck` 5.0★):** Highest-LTV niche (`r/homeassistant` + `r/selfhosted` + `r/WearOS`). Nominate `WebHookDeck`, `FlickDeck`, `PressDeck` (4.5★), and `FidgetDrop Phone` (4.17★) for **Apps Innovation Corner NOW**!
  4. **`Morrowstead`** (3D Habit World + Town Postcards) & **`PlanetWright`** (Godot Scientific Simulator): Visual, shareable, non-subscription bets ideal for `r/AndroidApps`, `r/worldbuilding`, Hacker News, and Play editorial showcases!
  5. **`WearRelay`** (`34.3%` conversion!) & **`FetchAhead`** (post-Pocket offline reader wave!): Massive organic demand if paired with YouTube Shorts tutorials + Reddit seeding.
- **Consolidate / Maintenance-Only / Sunset Calls:**
  1. **`Simple Watch Face` (`com.watchfacestudio.technicalwatchface`):** `0` active installs since 2022, broken `wear:production:draft`, `335`-char HTML-broken listing, `1` phone / `2` wear screenshots. **Recommendation:** Either finish a 1-hour clean promotion of `2.1.0` WFF OR **unpublish** so it stops dragging down your Developer Page brand quality!
  2. **`SquadTap` (`com.quinnfavo.squadtap`):** `6` active, `1.96%` conv, overlaps heavily with `WristRandom` (`114` active, `18.3%` conv). **Recommendation:** Put on maintenance-only autopilot (or fold Tap-and-Pass into `WristRandom` Pro).
  3. **`ColorGlow` (`com.colorglow`) & `CompoundTally` (`com.quazmoz.compoundtally`):** `0%` and `3.23%` conv respectively; keep low-maintenance after Tier 1 metadata/URL cleanup rather than spending deep feature sprints (`SimpleCounter` already dominates paid tally conversion at `11.3%`).
  4. **`WristReact` (`com.quinnfavo.wristreact`):** **Do NOT launch with `"Polygraph"` in the title** — rebrand to `WristReact: HR Reaction Lab`, add a Tile + `ReviewManager`, and ship only after Health Apps declaration & physical P0 pass.

---

## 3. Portfolio Cross-Promo Graph & Shared Component Concept

Right now **`0 / 46`** apps cross-promote sibling Quazmoz apps. Linking related clusters inside each app's **Settings / About** screen (using zero tracking, zero ads, and clean `market://` → `https://play.google.com/store/apps/details?id=...` + `dev?id=8067447984067693441`) turns `9,214` existing active devices into a compounding free acquisition engine:

```mermaid
flowchart LR
    SL["SoundLatch (6,298)"] --> PD["PressDeck (4.5★)"]
    SL --> MG["MotionGuard (5.0★)"]
    SL --> FA["FetchAhead"]
    SL --> TD["TrafficDeck"]

    MT["MedTick (623)"] --> WR["WalkReset (5.0★)"]
    MT --> MS["MetricSplice"]
    MT --> FL["FlexLog"]
    MT --> WP["WristPet"]

    WN["WristNote (359)"] --> TF["ThoughtFerry"]
    WN --> CC["CountCue (5.0★)"]
    WN --> WRD["WristRandom"]

    FDP["FidgetDrop Phone (340, 4.17★)"] <--> FDW["FidgetDrop Wear (229)"]
    FDW --> WRD
    IT["IntervalTimer (209)"] --> FL
    IT --> CC
    CC --> HSD["HapticStageTimer"]
    CC --> SC["SimpleCounter"]

    WHD["WebHookDeck (182, 5.0★)"] --> WD["WristDash (New)"]
    WHD --> WB["WristBridge"]
    WHD --> FD["FlickDeck (5.0★)"]
    WHD --> TD
    FD --> PD

    WC["WatchCheck (Free Hub)"] --> WREV["WristRevive"]
    WC --> WS["WristSense"]
    WC --> BG["BaroGuard"]
    WC --> DBG["dbGuard"]
    WC --> WL["WristLux"]
    BG --> WE["WristExposure"]
    BG --> JL["JetLag"]
    JL --> WCV["WristConvert"]
```

### Shared Kotlin / Compose Cross-Promo Component Concept (Design Only — No Code Edits)
- **Placement:** Bottom section of `SettingsScreen` / `AboutScreen` (never in onboarding, paywalls, or modals; complies strictly with Play's Families/Ads policies because it is static first-party developer info, not an ad network).
- **Wear OS Ergonomics:** On watch-only apps, show 1–2 curated sibling recommendations with a *"View on Phone"* `RemoteActivityHelper` handoff + *"More by Quazmoz"* link (`dev?id=8067447984067693441`).
- **Design Sketch (Static First-Party Data Model):**
  ```kotlin
  // Design concept only — place in shared portfolio template / android-portfolio standard
  data class SiblingAppRecommendation(
      val packageId: String,
      val titleRes: Int,
      val oneLinePitchRes: Int,
      val playUrl: String = "https://play.google.com/store/apps/details?id=$packageId",
  )

  const val QUAZMOZ_DEV_PAGE_URL =
      "https://play.google.com/store/apps/dev?id=8067447984067693441"
  ```
  Each app passes `2–3` cluster-matched `SiblingAppRecommendation` items plus a single `"All Quazmoz Apps"` row opening `QUAZMOZ_DEV_PAGE_URL` (preferring `market://` intent with HTTPS fallback, matching existing `PlayStoreLauncher` patterns).

---

## 4. Top 5 Shared Repo / Automation Upgrades (for `agentdefaults` & `android-portfolio`)

1. **Automated Play Metadata & Policy Linter (`scripts/lint_play_metadata.py`):**
   - Fails CI/pre-flight if: `title > 30` or `< 18` chars; `shortDescription > 80` or `< 55`; `fullDescription > 4,000` or contains raw HTML (`<a href=`) / `"Android Wear"` / `"Tags:"` / banned words (`Free`, `#1`, `Best`, emoji); release notes empty on `production` or versionName contains `-rc` / `0.1.` when promoting to `production`.
2. **Play ↔ Code Locale Parity Guard (Extend `mra` + `android-portfolio`):**
   - Compares `res/values-*` in code against live Play Store listing locales and blocks release promotion whenever `Play_locales > Code_locales` (stopping the 6 over-promise bugs like `MedTick` & `CountCue`!) while generating a missing-Play-locales backlog for the 33 under-listed apps.
3. **Play Asset & APK Drawable Bloat Validator:**
   - Scans `play-store/screenshots/**` and `res/drawable*`/`res/mipmap*` to catch: (a) alpha channels on phone/tablet/TV/Wear screenshots (`alpha=True`), (b) dimensions `>3840px` (like `PressDeck`'s `3072×5504` JPG) or icons `!= 512×512` / `>1024 KB`, (c) `<4` phone or Wear screenshots, and (d) any single runtime drawable/mipmap `>150 KB` (preventing `1.39 MB` / `5.31 MB` icon bloat in APKs!).
4. **Play Console ↔ `consultant.quinnfavo.com` Parity Checker:**
   - Diffs live Play `edits.details` (`contactWebsite`), `tracks` (`production` live vs `development`), `listings.video` (`videoUrl`), `monetization` + `AD_ID` (`Free + optional rewarded access + one-time Pro`), and manifest `TileService`/`ComplicationDataSourceService` against `consultant/src/data/publicAppRegistry.ts`! Catches stale `blogspot.com` URLs, `"Coming soon"` live apps, and missing `videoUrl`s automatically.
5. **In-App Review & Wear Battery Hygiene Audit Check:**
   - Static check flagging any app that imports `com.google.android.play:review` without calling `ReviewManagerFactory` (catches all **29** silent gaps!), flags `UPDATE_PERIOD_SECONDS` `< 1800` and `!= 0` on Wear Complications (`FlickDeck` `300`, `WristSense` `600`, `MedTick` `900`), and flags `AD_ID` leaking into `:wear` manifests (`WristBridge`, `JetLag`).

---

## 5. External Channel Hooks (Top 5 Highest-Upside Apps)

| App | YouTube Shorts / Devlog Angle (30–45s) | Reddit / Discord Communities | Product Hunt / Web Alignment |
|---|---|---|---|
| **1. SoundLatch** (`6,298` active) | *"Why your Bluetooth soundbar clips the first 2 seconds of every podcast—and how 1 app fixes it"* (live Bose/Sonos/JBL demo + Compatibility Wizard) | `r/Soundbars`, `r/Bluetooth_Speakers`, `r/AndroidTV`, `r/hometheater`, `r/audiophile` | Fix `platformCategory` + embed demo video on `consultant.quinnfavo.com/apps/soundlatch`; add searchable "Tested Speakers" list on web for Google SEO! |
| **2. WebHookDeck + WristDash + FlickDeck** (Smart-Home Wear Trio) | *"Control Home Assistant lights & n8n from your wrist with a flick or 1 tap—zero cloud, zero subscription"* (real watch + lamp reaction!) | `r/homeassistant` (500K+!), `r/selfhosted`, `r/n8n`, `r/WearOS`, `r/homelab` | Bundle all 3 on a dedicated `consultant.quinnfavo.com/wear-os-automation` hub page + Product Hunt launch for **WristDash 1.4**! |
| **3. Trailvex** (3D Survival + Pips + XR) | *"I built a Duolingo-style 3D survival app with a red panda mascot—and every single lesson cites NPS/NWS/EPA sources"* | `r/CampingandHiking`, `r/backpacking`, `r/preppers`, `r/AndroidApps`, `r/Ultralight` | Launch on **Product Hunt** ("Duolingo for real-world survival, 185 source-cited field notes") + live interactive Pips Campfire page on `consultant.quinnfavo.com/apps/trailvex`! |
| **4. WearRelay** (`34.3%` conv!) | *"How to get iPhone notifications on a Pixel Watch or Galaxy Watch via Bluetooth ANCS—no iOS app required"* (honest 3-step setup guide) | `r/WearOS`, `r/PixelWatch`, `r/GalaxyWatch`, `r/iphone` (cross-ecosystem threads) | Fix the 5 blank website fields + publish a crystal-clear **iPhone → Wear OS ANCS Compatibility & Setup FAQ** on `consultant.quinnfavo.com/apps/wearrelay` (ranks #1 for long-tail Google searches!). |
| **5. Morrowstead** (3D Habit World) *(Honorable mention: **PlanetWright** on `r/worldbuilding` & `Show HN`)* | *"30 days of real habits turned this empty island into a living 3D town—no streak resets, no subscriptions"* (timelapse of town growth + Postcard share!) | `r/getdisciplined`, `r/ProductivityApps`, `r/ADHD`, `r/AndroidApps`, `r/WearOS` | Fix blank `price`/`videoUrl` on `consultant.quinnfavo.com/apps/morrowstead` + **Product Hunt** launch showcasing shared 3D Town Postcards! |
