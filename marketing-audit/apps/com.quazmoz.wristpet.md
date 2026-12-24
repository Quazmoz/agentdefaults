# Marketing & Growth Audit — WristPet (`com.quazmoz.wristpet`)

**Portfolio Role:** #10 Active App & **1.00★ EMERGENCY RESCUE** (98 active devices, 5.58% conv, direct overlap with `Morrowstead`)  
**Local Repo:** `/Users/quinnfavo/AndroidStudioProjects/WristPet`  
**Play Track State:** `production` (`1.1.17`, `1011702`) & `wear:production` (`1.1.17`, `1011701`). 177 countries (`restOfWorld=true`). Pending review state: `MISSING_FROM_MCP`.  
**Website:** `https://consultant.quinnfavo.com/apps/wristpet` (`details.contactWebsite` matches; `contactEmail`: `quazmoz@vivaldi.net`)

---

## Pillar A — Metadata, Policy & 2026 AI Discovery

### Current Listing & Policy Audit (`en-US`)
- **Title (`23/30` chars):** `WristPet: Habit Tracker` — **Underutilized by 7 chars** and misses `"Virtual Pet"` in the title (its #1 emotional differentiator vs 10,000 generic habit trackers!).
- **Short Description (`80/80` chars):** `Complete daily goals to grow a virtual pet. Habit tracker for phone and Wear OS.` — Full 80/80 utilization, clear emotional hook + device coverage.
- **Full Description (`1,817/4,000` chars):** Warm, clear copy (`Care for Your Virtual Pet`, `Build Better Daily Routines`, `Habit Tracking on Wear OS`). **Missing** explicit Free vs Pro (`wristpet_pro`) boundary, offline/no-account privacy pitch, and clear disclosure that **phone setup is required** (`wear_standalone=false` in `wear/src/main/AndroidManifest.xml`)!
- **Release Notes (`1.1.17`):** **COMPLETELY EMPTY (`{}`)** across all tracks! Leaving "What's new" blank looks abandoned to both users and Google Play's freshness signals.
- **Primary Category & Tags:** `MISSING_FROM_MCP` (*Play Console > Store settings*). Recommend **Health & Fitness** or **Productivity**; tags: `Habit Tracker`, `Virtual Pet`, `Wear OS`, `Daily Routine`.

### 2026 AI Discovery, Cannibalization & Localization / Website Parity
- **Rating & Conversion Emergency:** **1.00★ total average rating** (`ratings_*_overview.csv`, `2026-12-21`) collapses conversion to **5.58%** (`609` visitors -> `34` acquisitions). Because `wear_standalone=false` (watch requires phone app), watch-only installers who expect a standalone Tamagotchi/habit app often leave instant 1★ reviews!
- **Direct Portfolio Cannibalization:** `WristPet` (`98` active) directly overlaps with `Morrowstead: 3D Habit Tracker` (`4` active). Differentiate cleanly: **WristPet** = cozy 2D pocket pet + instant 1-tap Wear OS check-off & phone widget; **Morrowstead** = 3D visual homestead builder.
- **Localization Gap:** Code ships **23** `res/values-*` locales, while Play only lists **12** locales — **11 shipped languages lack Play metadata** (`fil`, `zh-TW`, `hu`, `id`, `ms`, `nl`, `pl`, `th`, `tr`, `uk`, `vi`).
- **Website Parity:** `consultant.quinnfavo.com/apps/wristpet` matches platform, price, Tile/Complication, **EXCEPT `videoUrl` is `null`** despite Play having Shorts video `https://youtube.com/shorts/Qh2_cl_KnL8`.

### Proposed Copy Upgrades (Proposal Only — Do Not Push)
- **Title (`29/30` chars):** `WristPet: Virtual Pet Habits` *(captures `"Virtual Pet"` + `"Habits"` in 29/30 chars!)*
- **Short Description Variant A (`79/80` chars):** `Grow a cozy virtual pet by finishing daily habits on Android & Wear OS. No sub.`
- **Short Description Variant B (`78/80` chars):** `No-guilt virtual pet habit tracker with phone widget, Wear OS Tile & streaks.`
- **AI-Discovery Full Description Opener + Bullets:**
  > **Build daily habits without guilt—every goal you check off feeds XP and coins to your virtual companion on Android and Wear OS.** WristPet is local-first with no cloud account, no ads, and no subscription required. *(Note: Create and manage habits in the Android phone app, then sync to your Wear OS watch for one-tap check-offs.)*
  > - **Phone + Wear OS Companion:** Check off habits from the **Home Screen Widget**, **Wear OS Tile**, or **Watch Face Complication** and watch your pet level up and unlock habitats.
  > - **Zero-Guilt Streaks:** Undo accidental taps, track streaks and history, and schedule optional reminders.
  > - **Transparent Pricing:** Free core habits and companion progression; optional one-time Lifetime Pro (`wristpet_pro`) unlocks extra cosmetics and customization.

---

## Pillar B — Visual Assets & Creative Audit

- **Live Play Assets (`en-US`):** Icon (`1`), Feature Graphic (`1`), Phone Screenshots (`8/8` — PASS), Wear Screenshots (`4/8` — meets 4+ minimum, room to add 2 showing Tile + Complication), Demo Video (`https://youtube.com/shorts/Qh2_cl_KnL8` — PASS).
- **POLICY DEFECT IN LOCAL ASSETS:** **24 localized phone screenshots** (e.g., `play-store/screenshots/fr-FR/phone/01_build_habits_with_a_companion.png` through `08_local_first.png`) have **alpha channels (`alpha_count=24`)**! Google Play requires 24-bit RGB PNG/JPEG with **zero alpha** for screenshots. Flatten alpha before any Play upload!
- `play-store/icon-512.png` (`512x512`, `alpha=False`, `256.8 KB`) and `play-store/feature-graphic-1024x500.png` (`1024x500`, `alpha=False`, `625.8 KB`) **PASS**.

---

## Pillar C — In-Code Marketing, Retention & Monetization Hooks

1. **In-App Review API (`ReviewManager`):** **MISSING IN CODE!** `app/build.gradle.kts`, `wear/build.gradle.kts`, and `core/designsystem/build.gradle.kts` all include `review`, yet **zero Kotlin files call `ReviewManagerFactory`!** For a **1.00★** app with 98 active users, wiring a polite `ReviewManager` trigger right after a user's **pet levels up (Level 2 or 3)** is a guaranteed moment-of-delight that can flip 1.00★ → 4.5★+ in weeks!
2. **Onboarding & Time-to-Value:** Has `OnboardingViewModel.kt` + `TodayScreen.kt`. **Wrist-first Friction Alert:** `wear_standalone=false` means Wear users must pair with phone first — make sure the watch screen gives an immediate, friendly *"Open WristPet on Phone"* button rather than a dead-end empty state!
3. **Wear OS & Phone Surfaces:** `TodayProgressTileService`, `ProgressComplicationService`, and phone `WristPetWidgetProvider.kt:19` — great multi-surface habit visibility!
4. **Monetization & Store Labels:** Clean Play Billing one-time product (`wristpet_pro`), zero ads (`"In-app purchases"` only), `restorePurchases()` wired (`ProScreen.kt:67`, `BillingRepository.kt:121`).
5. **Retention & Re-engagement:** Daily reminders (`HabitReminderReceiver.kt`), Home Widget (`HomeWidgetRefreshScheduler.kt` using battery-friendly `alarmManager.setWindow`), streaks, pet mood/XP progression.
6. **Viral / Cross-Promo Loops:** **Missing** both a shareable Pet Level-Up/Streak Card (`ACTION_SEND` absent!) AND `"More by Quazmoz"` link (`8067447984067693441`) in `SettingsScreen.kt` (cross-promote `MedTick`, `WalkReset`, `FlexLog`).
7. **Instrumentation:** Zero third-party analytics SDKs.

---

## Pillar D — Technical Quality Signals (Android Vitals & Bloat)

- **Android Vitals:** Below Reporting API volume threshold (`{}`); bulk crashes show **17 crashes, 1 ANR** in `2026-08-19`–`2026-09-25` (zero crashes since late Sept — confirm clean recent releases!). Those 17 earlier crashes almost certainly triggered the **1.00★** review(s)!
- **Battery & Wake Lock Risks:**
  - `ProgressComplicationService` sets `UPDATE_PERIOD_SECONDS=1800` (30 min). Prefer `0` + event-driven updates on habit completion/sync to save watch battery.
  - `SyncRepositoryImpl.kt:81,107` and `HabitatPet.kt:140` contain `while (true)` loops — audit `SyncRepositoryImpl` to confirm it suspends on Flows/channels with backoff and never spins in background!
- **2027 Readiness & Bloat:**
  - Both `:app` and `:wear` use `isMinifyEnabled=true`, `isShrinkResources=true`. Native libs: `0`.
  - **Drawable Footprint Warning:** `core/designsystem/src/main/res/drawable-nodpi/` totals **2,689.1 KB (2.69 MB)** of WebP pet/habitat art (`pet_wren_grown.webp` `135.6 KB`, `pet_wren_bloom.webp` `115.8 KB`, etc.), which is shared into `:wear` too! Ensure Wear OS doesn't bundle full-resolution phone habitat backgrounds unnecessarily!

---

## Pillar E — Growth Levers, Reviews & Experiment Plan

- **Reviews & Sentiment:** `0` reviews in 7d API; historical reviews & `N` `MISSING_FROM_MCP`. **EMERGENCY PRIORITY:** Read every review behind the **1.00★** rating in Play Console, reply acknowledging the Sept crash fixes (`1.1.17`), ship non-empty release notes, and wire `ReviewManager` on Pet Level-Up!
- **KPI Baseline:** `98` active devices | `55` 30d installs | `5.58%` conversion (`609` visitors -> `34` acq) | July 2026 CTR: `MISSING_FROM_MCP` | Rating: **1.00★**.
- **Store Listing Experiments (2):**
  1. **Icon test:** Expressive closeup of the virtual pet mascot vs abstract badge (pet mascots dramatically lift CTR in Habit/Self-Care search!).
  2. **Phone Screenshot 1 test:** Pet evolution + phone home widget + watch check-off side-by-side vs single list screen.
- **Custom Store Listings (2):**
  1. **Cozy / ADHD-Friendly Self-Care Pet** (`virtual pet habit tracker`, `finch alternative no subscription`) — massive underserved intent (`no subscription`!).
  2. **11 Unlocalized Code Markets** (`nl-NL`, `pl-PL`, `tr-TR`, `id`, `zh-TW`, `vi`, `th`, `uk`, `hu-HU`, `ms`, `fil`).
- **Editorial / Featuring Path:** **Blocked by 1.00★ rating.** Once rescued to `4.3★+`, a cozy no-subscription virtual-pet habit tracker across Phone + Widget + Wear OS has strong viral & Apps Innovation Corner potential!
