# Marketing & Growth Audit — WristRevive (`com.quazmoz.wristrevive`)

**Portfolio Role:** #22 Active App & Differentiated Wear OS Battery Diagnostics Suite (18 active devices, 8.93% conv, 0 ratings)  
**Local Repo:** `/Users/quinnfavo/AndroidStudioProjects/WristRevive`  
**Play Track State:** `production` (`0.5.11`, `32`) & `wear:production` (`0.5.11`, `33`); newer `0.5.15` (`40`/`41`) on `internal` & `wear:internal`. 177 countries (`restOfWorld=true`). Pending review state: `MISSING_FROM_MCP`.  
**Website:** `https://consultant.quinnfavo.com/apps/wristrevive` (`details.contactWebsite` matches; `contactEmail`: `quazmoz@vivaldi.net`)

---

## Pillar A — Metadata, Policy & 2026 AI Discovery

### Current Listing & Policy Audit (`en-US`)
- **Title (`26/30` chars):** `WristRevive: Battery Tests` — Clean `[Brand]: [Core Function]`, 26/30 utilization, policy-compliant (`"Battery Drain"` or `"Watch Battery"` captures higher search intent than `"Tests"`).
- **Short Description (`74/80` chars):** `Understand Wear OS battery drain with scans, history and controlled tests.` — Honest, scientific, policy-safe; 6 unused chars.
- **Full Description (`3,025/4,000` chars):** Outstanding anti-snake-oil positioning (*"Instead of promising a one-tap battery fix, it helps you see what the evidence supports"* — great for Ask Play trust!). Covers 12h/24h Revive Scans, 1-hour A/B Idle Drain Tests, Tile, Complication. Verify Free vs one-time Pro (`wristrevive_pro`) boundary is clear in the upper half.
- **Release Notes (`0.5.11`):** Generic compatibility text in **only 1 locale (`en-US`)** despite 8 Play listings; version `0.5.11` reads pre-1.0.
- **Primary Category & Tags:** `MISSING_FROM_MCP` (*Play Console > Store settings*). Recommend **Tools**; tags: `Battery`, `Diagnostics`, `Wear OS`, `Utilities`.

### 2026 AI Discovery & CRITICAL Website / Localization Parity
- **CRITICAL Website Parity Errors (`consultant/src/data/publicAppRegistry.ts`):**
  1. `platformCategory` is **`"wear-os"` ONLY**, contradicting live Google Play (`production` + `wear:production`, `:app-mobile` + `:app-wear`, 8 Phone + 7 Wear screenshots)! Change to `"android-wear-os"` immediately!
  2. `videoUrl` is `null` despite Play having Shorts video `https://youtube.com/shorts/QVX5jbSR80g?feature=share` (strip `?feature=share` on Play too!).
- **MASSIVE Localization Gap (23 Code Locales vs Only 8 Play Listings):** **15 shipped languages** (`ar`, `fil`, `zh-TW`, `hi-IN`, `hu-HU`, `id`, `ms`, `nl-NL`, `pl-PL`, `pt-PT`, `th`, `tr-TR`, `uk`, `vi`, `zh-CN`) lack Play listings!

### Proposed Copy Upgrades (Proposal Only — Do Not Push)
- **Title (`30/30` chars):** `WristRevive: Watch Battery Lab` *(or `WristRevive: Wear Battery Test`, `30/30` chars — captures `"Wear"` + `"Battery"` directly!)*
- **Short Description Variant A (`79/80` chars):** `Diagnose Wear OS battery drain with 24h scans, idle A/B tests & history. 1x Pro`
- **Short Description Variant B (`78/80` chars):** `Find what drains your Wear OS watch battery—24h scans, history & phone charts.`
- **AI-Discovery Full Description Opener + Bullets:**
  > **Find out why your Wear OS smartwatch battery is draining fast—using real 12h/24h Revive Scans and controlled 1-hour Idle Drain A/B tests instead of fake "battery booster" gimmicks.** Works standalone on Wear OS with an Android phone companion for larger charts and diagnostics—no account, no ads, no subscription.
  > - **Evidence-Based Battery Diagnostics:** Detect abnormal drain against your watch's baseline, compare settings changes with matched 1-hour idle tests, and mark inconclusive runs honestly.
  > - **Glanceable Watch Surfaces:** Includes **Wear OS Tile**, **Watch Face Complication**, and **Ongoing Activity** scan progress.
  > - **Free + One-Time Pro (`wristrevive_pro`):** Core battery history and scans free; optional lifetime Pro for expanded analysis.

---

## Pillar B — Visual Assets & Creative Audit

- **Live Play Assets (`en-US`):** Icon (`1`), Feature Graphic (`1`), Phone Screenshots (`8/8` — PASS), Wear Screenshots (`7/8` — PASS), Demo Video (`https://youtube.com/shorts/QVX5jbSR80g?feature=share` — PASS).
- **Local Asset Checks:** `play-store/icon-512.png` (`512x512`, `alpha=False`, `224.0 KB`) and `play-store/feature-graphic-1024x500.png` (`1024x500`, `alpha=False`, `536.8 KB`) **PASS**. Zero alpha defects across 193 local assets. Add 3 foldable phone screenshots before April 2027.

---

## Pillar C — In-Code Marketing, Retention & Monetization Hooks

1. **In-App Review API (`ReviewManager`):** **MISSING IN CODE!** Both `app-mobile/build.gradle.kts` and `app-wear/build.gradle.kts` include `review`, yet zero Kotlin files invoke `ReviewManagerFactory`! Prompt gently after a user completes their first 12h/24h Revive Scan or Idle Drain comparison!
2. **Onboarding & Time-to-Value:** Standalone watch (`wear_standalone=true`) + dedicated `GettingStartedScreen.kt` on both watch and phone.
3. **Wear OS Surface Visibility:** Full Wear triad — `WristReviveTileService`, `WristReviveComplicationService` (`UPDATE_PERIOD_SECONDS=0`), and `OngoingActivity` (`OngoingDiagnosticStatusController.kt:123`)!
4. **Monetization & Store Labels:** Clean Play Billing one-time product (`wristrevive_pro`), zero ads (`"In-app purchases"` only), `queryPurchasesAsync` restore on both phone (`PhonePlayBillingRepository.kt:253`) and watch (`PlayBillingRepository.kt:274`).
5. **Retention & Re-engagement:** Respectable **47% net retention** (`10` uninstalls vs `19` installs).
6. **Viral / Cross-Promo Loops:** **Missing** both a Shareable Battery Report export (`ACTION_SEND` — users on r/WearOS & r/GalaxyWatch love posting battery drain graphs!) AND `"More by Quazmoz"` link (`8067447984067693441`) cross-promoting **`WatchCheck`** and **`WristSense`**!
7. **Instrumentation:** Zero third-party analytics SDKs (`:core-analytics` is local battery math). Note `PACKAGE_USAGE_STATS` on watch — verify Data Safety transparency (`MISSING_FROM_MCP`).

---

## Pillar D — Technical Quality Signals (Android Vitals & Bloat)

- **Android Vitals:** Below Reporting API threshold (`{}`); bulk crashes show **0 crashes, 2 ANRs** (`2026-09-24`–`2026-09-27`, none since!).
- **Battery & Wake Lock (Meta-critical for a Battery App!):** Zero `WakeLock`, zero `AlarmManager`, zero foreground service, `UPDATE_PERIOD_SECONDS=0` on complication! Audit `DashboardScreen.kt:369` and `WatchSyncPublisher.kt:72` (`while (true)` loops) to ensure zero background CPU burn.
- **2027 Readiness & Bloat:** Both modules use `targetSdk=36`, `isMinifyEnabled=true`, `isShrinkResources=true`, 0 native libs, drawables only `58.9 KB` (**ultra-lean!**).

---

## Pillar E — Growth Levers, Reviews & Experiment Plan

- **Reviews & Sentiment:** `0` reviews in 7d API; `<5` ratings (`MISSING_FROM_MCP`).
- **KPI Baseline:** `18` active devices | `16` 30d installs | `8.93%` conversion (`112` visitors -> `10` acq) | July 2026 CTR: `MISSING_FROM_MCP` | Rating: `<5`.
- **Store Listing Experiments (2):**
  1. **Short Description test:** Current vs Variant A (`Diagnose Wear OS battery drain with 24h scans, idle A/B tests & history. 1x Pro`).
  2. **Phone Screenshot 1 test:** Before/After Idle Drain A/B comparison chart ("AOD On: 4.2%/hr vs Off: 1.8%/hr") vs plain dashboard.
- **Custom Store Listings (2):**
  1. **Galaxy Watch / Pixel Watch Battery Drain Fix** (`wear os battery drain test`, `pixel watch battery monitor`).
  2. **15 Unlocalized Code Markets** (`zh-CN`, `zh-TW`, `nl-NL`, `pl-PL`, `tr-TR`, `hi-IN`, `ar`, etc.).
- **Editorial / Featuring Path:** Fix website platform mismatch, ship clean `1.0.0`, add shareable battery report card (viral Reddit hook!), wire `ReviewManager` to hit `≥5` ratings (`4.2★+`).
