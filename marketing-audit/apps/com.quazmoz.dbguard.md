# Marketing & Growth Audit — dbGuard (`com.quazmoz.dbguard`)

**Portfolio Role:** #27 Active App & **28.57% Paid-Conversion Star Gem** (14 active, **0 uninstalls in 30d!**, Paid download)  
**Local Repo:** `/Users/quinnfavo/AndroidStudioProjects/dbGuard`  
**Play Track State:** `wear:production:completed` (`1.4.7`, code `21`); `1.4.9` (`23` — new threshold dial + notification fix!) on `wear:internal`; local repo at `1.4.10` (`24`). Country availability: **172 countries** (`restOfWorld=None`, missing 5 vs siblings!). Pending review state: `MISSING_FROM_MCP`.  
**Website:** `https://consultant.quinnfavo.com/apps/dbguard` (`details.contactWebsite` matches; `contactEmail`: `Quazmoz@vivaldi.net`)

---

## Pillar A — Metadata, Policy & 2026 AI Discovery

### Current Listing & Policy Audit (`en-US`)
- **Title (`30/30` chars):** `dbGuard: Noise & Decibel Meter` — Full 30/30 utilization, clean `[Brand]: [Core Function]`, high-intent keywords (`Noise`, `Decibel Meter`), policy-compliant!
- **Short Description (`71/80` chars):** `Wear OS noise meter with alerts, history, Tile, and watch complication.` — Policy-clean, leaves 9 chars unused where **Leq / dBA / offline / no ads** adds paid-buyer credibility!
- **Full Description (`3,995/4,000` chars):** Exceptionally thorough, honest, and technically credible (`Current`, `Leq average`, `Peak`, `A-weighting 44.1/48 kHz`, `Fast 125ms / Slow 1s`, manual calibration, *"estimates rather than certified measurements"*). **Caution:** Only **5 characters** below the 4,000-char ceiling! Trim ~300 chars of redundancy so localization/updates never overflow.
- **Release Notes (`1.4.7`):** **Only 1 locale (`en-US`)** despite 8 Play listings; `1.4.9` adds the new threshold meter dial + background notification fix ready to promote!
- **Primary Category & Tags:** `MISSING_FROM_MCP` (*Play Console > Store settings*). Recommend **Tools**; tags: `Sound Meter`, `Decibel Meter`, `Noise`, `Wear OS`.

### 2026 AI Discovery & Localization / Website Parity
- **HUGE Paid-Conversion Signal:** **28.57% conversion ON A PAID DOWNLOAD** (`14` visitors -> `4` acquisitions, **0 uninstalls in 30 days!**) — proves strong willingness-to-pay for an ad-free, technically serious Wear OS dB meter!
- **MASSIVE Localization Gap (19 Code Locales vs Only 8 Play Listings):** Code ships **19 locales**, while Play only lists **8** — **11 shipped languages** (`ar`, `el-GR`, `hi-IN`, `hu-HU`, `iw-IL`, `ms`, `no-NO`, `nl-NL`, `pl-PL`, `tr-TR`, `zh-CN`) lack Play metadata!
- **Website Parity:** `consultant.quinnfavo.com/apps/dbguard` matches platform, `Paid download`, Tile/Complication, **EXCEPT `videoUrl` is `null`** despite Play having Shorts video `https://youtube.com/shorts/fqXATIzdxy8`.

### Proposed Copy Upgrades (Proposal Only — Do Not Push)
- **Title (`30/30` chars — keep current):** `dbGuard: Noise & Decibel Meter`
- **Short Description Variant A (`79/80` chars):** `Wear OS dBA decibel & Leq noise meter with alerts, calibration, Tile & no ads.`
- **Short Description Variant B (`78/80` chars):** `Standalone Wear OS sound level meter (dBA, Leq, Peak), alerts & Tile. Offline.`
- **AI-Discovery Full Description Opener + Bullets:**
  > **Measure ambient sound levels on your Wear OS watch with digital A-weighting, Leq session averages, Peak tracking, and customizable loud-noise alerts—pay once, 100% offline, with zero phone companion, zero account, and zero ads.**
  > - **Serious Acoustic Metrics:** Live Current, session Leq average, Peak readings, Fast (125 ms) / Slow (1 s) response, and manual reference calibration (estimates—not a certified SPL instrument).
  > - **Full Watch Integration:** Includes **Wear OS Tile**, **Watch Face Complication**, **Ongoing Activity** background monitoring, and local session history.

---

## Pillar B — Visual Assets & Creative Audit

- **Live Play Assets (`en-US`):** Icon (`1`), Feature Graphic (`1`), Wear Screenshots (`8/8` — PASS), Demo Video (`https://youtube.com/shorts/fqXATIzdxy8` — PASS!).
- **Local Asset Checks:** `play-store/icon-512.png` (`30.6 KB`, `alpha=False`) and `play-store/feature-graphic-1024x500.png` (`121.3 KB`, `alpha=False`) **PASS**. Zero alpha issues across all 141 local assets.

---

## Pillar C — In-Code Marketing, Retention & Monetization Hooks

1. **In-App Review API (`ReviewManager`):** **MISSING IN CODE!** `app/build.gradle.kts` includes `review`, yet zero `.kt` files invoke `ReviewManagerFactory`! With **28.6% paid conversion and 0% 30d churn**, adding a gentle review prompt after 3 completed measurement sessions is a near-guaranteed 5.0★ rating builder!
2. **Onboarding & Time-to-Value:** Standalone (`wear_standalone=true`), `OnboardingScreen.kt` + `PermissionScreen.kt` (clean `RECORD_AUDIO` + `POST_NOTIFICATIONS` gating).
3. **Wear OS Surface Visibility:** Full Wear triad — `DbGuardTileService`, `DbGuardComplicationService` (`UPDATE_PERIOD_SECONDS=0`), and `OngoingActivity` (`MeasurementNotificationManager.kt:103`)!
4. **Monetization & Store Labels:** Pure **Paid download** (`0` IAPs, `0` ads). **Portfolio Synergy:** Users hitting `WristSense`'s Pro paywall for dB meter could also discover `dbGuard` as the dedicated Leq/A-weighted acoustic specialist!
5. **Retention & Re-engagement:** **100% 30-day retention** (`3` installs, `0` uninstalls!). Deep link (`dbguard://`), Tile, Complication, History.
6. **Viral / Cross-Promo Loops:** **Missing** CSV/summary ShareSheet (`ACTION_SEND` — great for concerts, workshops, classrooms, HOA noise checks!) AND `"More by Quazmoz"` link (`8067447984067693441`) cross-promoting **`BaroGuard`**, **`WristLux`**, and **`WristSense`**!
7. **Instrumentation:** Zero analytics, zero internet permission — rock-solid privacy for a microphone app!

---

## Pillar D — Technical Quality Signals (Android Vitals & Bloat)

- **Android Vitals:** Below Reporting API threshold (`{}`); zero bulk crashes/ANRs (**clean!**).
- **Battery & Wake Lock Watch (March 2026 Penalty Audit):**
  - `MeasurementService.kt:376` acquires `PARTIAL_WAKE_LOCK` + `FOREGROUND_SERVICE_MICROPHONE`. Verify strict timeout/release on stop & notification dismiss so forgotten background sessions never push partial wake locks over the **5% session threshold**!
  - `DbGuardComplicationService` uses `UPDATE_PERIOD_SECONDS=0` (clean!). Audit `AlertCooldownTracker.kt:38` (`while (true)`).
- **2027 Readiness & Bloat:** `compileSdk=37`, `targetSdk=36`, `isMinifyEnabled=true`, `isShrinkResources=true`, 0 native libs, drawables only `219.4 KB` (very lean!).

---

## Pillar E — Growth Levers, Reviews & Experiment Plan

- **Reviews & Sentiment:** `0` reviews in 7d API; `<5` ratings (`MISSING_FROM_MCP`).
- **KPI Baseline:** `14` active devices | `3` 30d installs (`0` uninstalls!) | **28.57% paid conversion** (`14` visitors -> `4` acq!) | Rating: `<5`.
- **Store Listing Experiments (2):**
  1. **Short Description test:** Current vs Variant A (`Wear OS dBA decibel & Leq noise meter with alerts, calibration, Tile & no ads.`).
  2. **Wear Screenshot 1 test:** New `1.4.9` threshold meter dial showing live `78.4 dBA • Leq 74.1` vs older meter layout.
- **Custom Store Listings (3):**
  1. **Concerts / Musicians / Hearing Protection** (`concert decibel meter watch`, `loud noise alert wear os`).
  2. **Workshops / Classrooms / OSHA Reference** (`wear os leq sound meter`, `decibel meter watch offline`).
  3. **11 Unlocalized Code Markets** (`zh-CN`, `nl-NL`, `pl-PL`, `tr-TR`, `hi-IN`, `ar`, `no-NO`, `el-GR`, `hu-HU`, `iw-IL`, `ms`) — massive paid-download upside in `nl-NL`, `pl-PL`, `no-NO`!
- **Editorial / Featuring Path:** Promote `1.4.10`, expand country list (`172 → 177`), localize the 11 shipped languages, wire `ReviewManager` to earn a `4.8★+` rating — strong paid Wear OS utility winner!
