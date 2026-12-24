# Marketing & Growth Audit — MetricSplice (`com.quazmoz.metricsplice`)

**Portfolio Role:** #38 Active App & Fresh Quantified-Self Dashboard Blocked by Website "Coming Soon" Mismatch (1 active, 0 30d installs)  
**Local Repo:** `/Users/quinnfavo/AndroidStudioProjects/MetricSplice`  
**Play Track State:** `production:completed` (`0.1.19`, code `20`) & `internal:completed` (`20`). 177 countries (`restOfWorld=true`). Pending review state: `MISSING_FROM_MCP`.  
**Website:** `https://consultant.quinnfavo.com/apps/metricsplice` — **CRITICAL MISMATCH:** Website STILL marks MetricSplice as **`releaseStatus: "development"` with `playStoreUrl: null`** even though it is LIVE in 177 countries!

---

## Pillar A — Metadata, Policy & 2026 AI Discovery

### Current Listing & Policy Audit (`en-US`)
- **Title (`28/30` chars):** `MetricSplice: Personal Stats` — Clean `[Brand]: [Core Function]`, 28/30 utilization, policy-compliant (`"Health & Screen"` or `"Dashboard"` could sharpen search match).
- **Short Description (`78/80` chars):** `Track steps, sleep, screen time and your own numbers on one private dashboard.` — **Great 78/80 copy!** Clearly unites Health Connect + Screen Time + manual metrics + privacy!
- **Full Description (`1,865/4,000` chars):** Very clear data-source transparency (`Health Connect`: steps, light/deep/REM sleep, weight, exercise, resting HR, HRV; `App usage`; manual numbers). **Missing upfront:** Explicit **Free vs one-time Plus (`metricsplice_plus_lifetime`)** boundary, **Home Screen Widgets** highlight (already built in `MetricSpliceWidgetProvider.kt`!), and **no-account / offline / no-subscription** callout!
- **Release Notes (`0.1.19`):** **EMPTY ON PRODUCTION!** (Internal-only note says *"Updates a library..."*). Also `0.1.19` reads pre-release alpha!
- **Primary Category & Tags:** `MISSING_FROM_MCP` (*Play Console > Store settings*). Recommend **Health & Fitness** (verify Health Connect declaration!) or **Productivity**; tags: `Health Connect`, `Dashboard`, `Screen Time`, `Widgets`.

### 2026 AI Discovery & CRITICAL Website / Localization Parity
- **CRITICAL Website Parity Bug (`consultant/src/data/publicAppRegistry.ts`):** Website still reports `releaseStatus: "development"`, `playStoreUrl: null`, `accountRequired: null`, `videoUrl: null` — breaking Google Play ↔ Website entity verification for Ask Play and blocking organic web visitors from installing! Fix immediately!
- **MASSIVE Localization Gap (20 Code Locales vs 9 Play Listings):** Code ships **20 locales**, while Play lists only **9** — **11 shipped languages** (`ar`, `zh-TW`, `hi`, `in`, `ms`, `nl`, `pl`, `pt-PT`, `th`, `tr`, `vi`, `zh-CN`) lack Play listings!

### Proposed Copy Upgrades (Proposal Only — Do Not Push)
- **Title (`30/30` chars):** `MetricSplice: Health & Widgets` *(or keep `MetricSplice: Personal Stats`, `28/30` chars — test `"Health Connect"` & `"Widgets"` in Short Description first!)*
- **Short Description Variant A (`79/80` chars):** `Private Health Connect, sleep, HRV, screen time & custom stats widgets. 1x Plus`
- **Short Description Variant B (`78/80` chars):** `Combine Health Connect, app screen time & custom numbers in one local widget.`
- **AI-Discovery Full Description Opener + Bullets:**
  > **Unify your Health Connect metrics (steps, sleep stages, HRV, resting HR, weight), Android screen time, and custom manual habits on one private dashboard and home-screen widget—with zero cloud accounts, zero ads, and zero subscriptions.**
  > - **Automatic + Manual Data:** Connect only the Health Connect or Usage Access permissions you choose; backfill up to 6 days automatically, track goals and 7-day streaks, and set smart reminders that skip days you already logged.
  > - **Transparent One-Time Plus (`metricsplice_plus_lifetime`):** Start free offline; unlock unlimited metrics and customization with a single lifetime purchase.

---

## Pillar B — Visual Assets & Creative Audit

- **Live Play Assets (`en-US`):** Icon (`1`), Feature Graphic (`1`), Phone Screenshots (`6/8` — PASS), **7-inch Tablet (`4`) & 10-inch Tablet (`4`) — GREAT large-screen readiness!**, Demo Video (`https://www.youtube.com/shorts/5doZwrlLrSk` — PASS!).
- **Local Asset Checks:** Zero alpha defects across `88` local assets (**PASS**). **Icon Spec Warning:** `play-store/icon.png` is **`1254×1254` (`1,016.6 KB`)** — resize to exact `512×512` (safely under `1,024 KB`!). Plan 3 foldable phone screenshots before April 2027.

---

## Pillar C — In-Code Marketing, Retention & Monetization Hooks

1. **In-App Review API (`ReviewManager`):** **MISSING IN CODE!** `app/build.gradle.kts` includes `review`, yet zero Kotlin files invoke `ReviewManagerFactory`! Prompt gently after a user hits their first 7-day streak!
2. **Onboarding & Time-to-Value:** Has `WelcomeScreen.kt` + granular Health Connect / Usage Access consent (`SourcesScreen.kt`, `ScreenMetricConsentStore.kt`). Manual metrics require zero permissions so users get instant value!
3. **Platform Surfaces:** Phone + Tablet + **Home Screen Widget (`MetricSpliceWidgetProvider.kt:23`)** — shout out the widget prominently in Play copy & Screenshot 1!
4. **Monetization & Store Labels:** Clean Play Billing one-time product (`metricsplice_plus_lifetime`), **zero ads** (`"In-app purchases"` only), `queryPurchasesAsync` restore (`PlayBillingManager.kt:206`).
5. **Retention & Re-engagement:** Smart conditional reminders (`ReminderReceiver.kt:68` uses battery-friendly `AlarmManager.setWindow` and skips already-logged days!), Home Widget, 6-day backfill.
6. **Viral / Cross-Promo Loops:** Has `BugReport.kt:61` (`ACTION_SEND`), but **missing a Shareable Weekly Dashboard Card** AND `"More by Quazmoz"` (`8067447984067693441`) cross-promoting **`MedTick`**, **`FlexLog`**, and **`Morrowstead`**!
7. **Instrumentation:** Zero third-party analytics SDKs (huge privacy advantage for a Health Connect + Usage Access app!).

---

## Pillar D — Technical Quality Signals (Android Vitals & Bloat)

- **Android Vitals:** Below Reporting API threshold (`{}`); zero crashes/ANRs (**clean!**).
- **Battery & Wake Lock:** Audit `WidgetObservationRunner.kt:28`, `ScreenServiceRunners.kt:43`, and `MetricRepository.kt:2371` (`while (true)` loops) to ensure zero background wake/CPU drain.
- **2027 Readiness & Bloat:** `compileSdk=37`, `targetSdk=36`, `isMinifyEnabled=true`, `isShrinkResources=true`, 0 native libs, drawables only `214.6 KB`.

---

## Pillar E — Growth Levers, Reviews & Experiment Plan

- **Reviews & Sentiment:** `0` reviews in 7d API; `<5` ratings (`MISSING_FROM_MCP`).
- **KPI Baseline:** `1` active device | `0` 30d installs | `0` store visitors recorded yet (fresh launch!) | Rating: `<5`.
- **Store Listing Experiments (2 — once traffic starts):**
  1. **Phone Screenshot 1 test:** Populated Home Screen Widget showing *Steps + Sleep 7h42m + HRV 58ms + Screen Time 2h14m* vs in-app list.
  2. **Short Description test:** Current vs Variant A (`Private Health Connect, sleep, HRV, screen time & custom stats widgets. 1x Plus`).
- **Custom Store Listings (3):**
  1. **Health Connect Dashboard & HRV / Sleep Widgets** (`health connect dashboard widget`, `hrv sleep tracker android`).
  2. **Private Quantified Self & Screen Time Tracker** (`local quantified self app no account`).
  3. **11 Unlocalized Code Markets** (`zh-CN`, `zh-TW`, `nl-NL`, `pl-PL`, `tr-TR`, `hi-IN`, `ar`, `id`, `vi`, `th`, `ms`).
- **Editorial / Featuring Path:** **QUALIFIES FOR NEW-LAUNCH FEATURING NOMINATION** (`<4` months old once it hits `3.0★+`, already has Phone + 7" + 10" Tablet screenshots + Shorts video + Health Connect!). First fix the website `"development"` bug, ship `1.0.0`, wire `ReviewManager`, and seed into `r/QuantifiedSelf` & `r/AndroidApps`!
