# Marketing & Growth Audit — FlexLog (`com.flexlog`)

**Portfolio Role:** #28 Active App & High-Converting Phone+Wear Gym Tracker Ready for Cross-Promo Scale (13 active, **14.29% conv**, 0 ratings)  
**Local Repo:** `/Users/quinnfavo/AndroidStudioProjects/flexlog-wear`  
**Play Track State:** `production` (`1.1.17`, `100028`) & `wear:production` (`1.1.17`, `28`). 177 countries (`restOfWorld=true`). Pending review state: `MISSING_FROM_MCP`.  
**Website:** `https://consultant.quinnfavo.com/apps/flexlog-wear` — **MISMATCH:** Play `details.contactWebsite` points to generic **`https://consultant.quinnfavo.com/apps`** instead of `/apps/flexlog-wear`!

---

## Pillar A — Metadata, Policy & 2026 AI Discovery

### Current Listing & Policy Audit (`en-US`)
- **Title (`30/30` chars):** `FlexLog: Gym & Workout Tracker` — Full 30/30 utilization, clean `[Brand]: [Core Function]`, policy-compliant.
- **Short Description (`65/80` chars):** `Log sets, reps and weight on Wear OS or Android, with rest timers` — Clear, policy-safe, leaves **15 unused chars** where **offline / no account / no subscription** (a HUGE wedge against subscription gym trackers like Strong/Hevy/JEFIT!) should live!
- **Full Description (`2,258/4,000` chars):** Well-structured (`WORKOUT LOGGING ON WEAR OS`, `AN ANDROID WORKOUT LOG, TOO`), highlights standalone watch logging + phone logging + templates + PR records + Tile + Complication. **Missing upfront:** Explicit **Free vs one-time Pro (`flexlog_pro`)** comparison, **zero-subscription / no-account** callout, and **kg/lb** + **Ongoing Activity** highlights!
- **Release Notes (`1.1.17`):** Localized in 14 of 29 Play locales (15 locales get English fallback).
- **Primary Category & Tags:** `MISSING_FROM_MCP` (*Play Console > Store settings*). Recommend **Health & Fitness**; tags: `Workout Log`, `Weightlifting`, `Gym`, `Wear OS`.

### 2026 AI Discovery & CRITICAL Website / Localization Mismatches
- **CRITICAL Website Parity Failures (`consultant/src/data/publicAppRegistry.ts` + Play `edits.details`):**
  1. Play `details.contactWebsite` is generic `https://consultant.quinnfavo.com/apps` instead of `https://consultant.quinnfavo.com/apps/flexlog-wear`.
  2. Website `platformCategory` says **`"wear-os"` ONLY**, contradicting Play's live Phone + Wear OS app (`:mobile` + `:app`, 6 Phone + 8 Wear screenshots)! Update to `"android-wear-os"` immediately!
  3. Website `videoUrl` is `null` despite Play having Shorts video `https://www.youtube.com/shorts/XUN_MWnIxPI`.
- **Localization Over-Promise (29 Play Locales vs 23 Code Locales):** **6 Play-advertised languages** (`cs-CZ`, `da-DK`, `fi-FI`, `iw-IL`, `no-NO`, `ro`, `ru-RU`, `sk`, `sv-SE` — ~9 European/Russian locales!) are NOT in `res/values-*` and open into English!

### Proposed Copy Upgrades (Proposal Only — Do Not Push)
- **Title (`30/30` chars — keep current):** `FlexLog: Gym & Workout Tracker`
- **Short Description Variant A (`79/80` chars):** `Log gym sets, reps, kg/lb & rest timers on Wear OS + phone. Offline, no subs.`
- **Short Description Variant B (`78/80` chars):** `Standalone Wear OS & Android lifting log: templates, PRs, rest timer & 1x Pro.`
- **AI-Discovery Full Description Opener + Bullets:**
  > **Track gym sets, reps, weight (kg/lb), and haptic rest timers right on your Wear OS watch or Android phone—100% offline, with no account, no ads, and no monthly subscription.** Built for lifters who want fast wrist logging without carrying a phone between racks.
  > - **Standalone Watch + Phone Sync:** Log sets directly on Wear OS via rotary/tap controls, launch from the **Wear OS Tile**, check live status on the **Watch Face Complication** and **Ongoing Activity**, or plan routines on Android.
  > - **Progress & Backups You Own:** Built-in & custom routines, heaviest-weight PR history, automatic rest countdowns, and local backups.
  > - **Honest One-Time Pro (`flexlog_pro`):** Core workout logging free forever; optional lifetime Pro unlock—zero subscriptions.

---

## Pillar B — Visual Assets & Creative Audit

- **Live Play Assets (`en-US`):** Icon (`1`), Feature Graphic (`1`), Phone Screenshots (`6/8` — PASS), Wear Screenshots (`8/8` — PASS), Demo Video (`https://www.youtube.com/shorts/XUN_MWnIxPI` — PASS!).
- **Local Asset Checks:** `store-assets/feature-graphic-1024x500.png` (`567.8 KB`, `alpha=False`) **PASS**. Only `1` alpha PNG exists inside `play-store/screenshots/qa/` (acceptable in `qa/`). Plan 3 foldable phone screenshots before April 2027.

---

## Pillar C — In-Code Marketing, Retention & Monetization Hooks

1. **In-App Review API (`ReviewManager`):** **PRESENT** — `mobile/src/main/java/com/flexlog/mobile/review/PhoneReviewCoordinator.kt:81`! Make sure watch-only users also see a gentle rating option or prompt on `WorkoutSummaryScreen.kt` after 5 logged workouts!
2. **Onboarding & Time-to-Value:** Standalone watch (`wear_standalone=true`) + standalone phone mode + built-in starter routines!
3. **Wear OS Surface Visibility:** Full Wear triad — `FlexLogTile`, `FlexLogComplicationService` (`UPDATE_PERIOD_SECONDS=0`), and `OngoingActivity` (`WorkoutOngoingActivityNotifier.kt:98`)!
4. **Monetization & Store Labels:** Clean Play Billing one-time product (`flexlog_pro`), zero ads (`"In-app purchases"` only), `restorePurchases()` wired (`SettingsScreen.kt:92`, `BillingManager.kt:141`). **Note:** `mobile/build.gradle.kts` does not list `billing` in our scan — verify whether phone users can purchase/restore `flexlog_pro` directly from `:mobile` (not only on watch!).
5. **Retention & Re-engagement:** Strong **14.29% store conversion** (`70` visitors -> `10` acq). Adding a **Shareable Workout Summary / PR Card** (`ACTION_SEND`) and a **Phone Home Widget** would supercharge organic word-of-mouth among gym lifters!
6. **Viral / Cross-Promo Loops:** Zero cross-promo link (`8067447984067693441`) — HUGE cross-promo opportunity: funnel **`IntervalTimer`**'s 209 active HIIT users and **`MedTick`**'s 623 health users straight into **`FlexLog`**!
7. **Instrumentation:** Zero third-party analytics SDKs.

---

## Pillar D — Technical Quality Signals (Android Vitals & Bloat)

- **Android Vitals:** Below Reporting API threshold (`{}`); zero bulk crashes/ANRs (**clean!**).
- **Battery & Wake Lock:** `WorkoutForegroundService` runs only during active workout; `FlexLogComplicationService` uses `UPDATE_PERIOD_SECONDS=0`. Audit `ActiveWorkoutScreen.kt:717` & `BackupViewModel.kt:102` (`while (true)`).
- **2027 Readiness & Bloat:** Both modules use `targetSdk=36`, `isMinifyEnabled=true`, `isShrinkResources=true`, 0 native libs. Drawables total `816.9 KB` (no single >100 KB outlier; check if exercise icons can be vector/WebP).

---

## Pillar E — Growth Levers, Reviews & Experiment Plan

- **Reviews & Sentiment:** `0` reviews in 7d API; `<5` ratings (`MISSING_FROM_MCP`).
- **KPI Baseline:** `13` active devices | `13` 30d installs | **14.29% conversion** (`70` visitors -> `10` acq!) | Rating: `<5`.
- **Store Listing Experiments (2):**
  1. **Short Description test:** Current vs Variant A (`Log gym sets, reps, kg/lb & rest timers on Wear OS + phone. Offline, no subs.`).
  2. **Phone Screenshot 1 test:** Watch + Phone split ("Leave Your Phone in Your Bag — Log Sets on Wear OS, No Subscription") vs plain phone log list.
- **Custom Store Listings (3):**
  1. **No-Subscription Gym Tracker** (`gym tracker no subscription`, `hevy strong alternative one time`) — massive Reddit r/Fitness & r/WearOS pain point!
  2. **Standalone Wear OS Weightlifting Log** (`wear os gym log`, `galaxy watch workout tracker`).
  3. **Reconcile 6–9 Unlocalized Play Locales** (match shipped code languages!).
- **Editorial / Featuring Path:** **High-upside dark horse** (14.3% conversion already!). Fix website parity, add phone billing if watch-only, drive cross-promo from `IntervalTimer` to reach `≥10` ratings at `4.5★+`, then nominate for Wear OS Fitness!
