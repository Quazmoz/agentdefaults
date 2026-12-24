# Marketing & Growth Audit — CountCue (`com.countcue`)

**Portfolio Role:** #8 Active App & **5.00★ Wear OS Flagship Timer** (119 active devices, 13.87% conv, 1 fresh 5★ review!)  
**Local Repo:** `/Users/quinnfavo/AndroidStudioProjects/CountCue`  
**Play Track State:** `wear:production:completed` (`1.2.5`, code `31`); newer `1.2.7` (code `33`) on `wear:internal`. Pending review state: `MISSING_FROM_MCP`.  
**Website:** `https://consultant.quinnfavo.com/apps/countcue` (`details.contactWebsite` matches; `contactEmail`: `quazmoz@vivaldi.net`)

---

## Pillar A — Metadata, Policy & 2026 AI Discovery

### Current Listing & Policy Audit (`en-US`)
- **Title (`29/30` chars):** `CountCue: Wear OS Multi Timer` — Strong 29/30 utilization, clean `[Brand]: [Core Function]`, policy-compliant.
- **Short Description (`72/80` chars):** `Run named countdowns together on your watch, with distinct haptic alerts` — Clear, policy-compliant; 8 unused chars could include **stopwatch / sequences / Tile**.
- **Full Description (`1,225/4,000` chars):** **Severely under-describing shipped capabilities (only 31% of max length)!** Codebase implements **Sequences** (`SequenceScreens.kt`), **Stopwatch** (`StopwatchScreen.kt`), **4 Watch Face Complications** (Urgent Timer, Stopwatch, Start Stopwatch, Stopwatch Status), **Ongoing Activity**, **Baseline Profile**, and **one-time Pro (`countcue_pro_unlock`)** — NONE of Stopwatch, Sequences, Ongoing Activity, or Free vs Pro transparency appear in the Play description!
- **Release Notes (`1.2.5`, localized in 9 locales):** Specific, helpful, user-facing — **but 20 other advertised Play locales get fallback notes.**
- **Primary Category & Tags:** `MISSING_FROM_MCP` (*Play Console > Store settings*). Recommend **Productivity** or **Tools**; tags: `Timer`, `Countdown`, `Stopwatch`, `Wear OS`.

### 2026 AI Discovery & Localization / Website Parity
- **CRITICAL Localization Over-Promise (29 Play Locales vs 11 Code Locales!):**
  - Exact same trap as `MedTick`: Play lists CountCue in **29 languages**, while `app/src/main/res/values-*` only contains **11 locales** (`values`, `ar`, `de`, `es`, `fr`, `hi`, `it`, `ja`, `ko`, `pt-rBR`, `zh-CN`). **18 advertised markets** (Polish, Dutch, Russian, Turkish, Swedish, Ukrainian, Indonesian, Vietnamese, etc.) install into English UI!
- **Website Parity:** `consultant.quinnfavo.com/apps/countcue` matches platform, price, Tile/Complication, **EXCEPT `videoUrl` is `null`** despite Play having Shorts video `https://youtube.com/shorts/fbD-6LhOtnQ?si=A6JN_IH_pyl6eQ34` (also note: strip the `?si=...` tracking query string on Play for cleaner canonical URL).

### Proposed Copy Upgrades (Proposal Only — Do Not Push)
- **Title (`29/30` chars — keep current):** `CountCue: Wear OS Multi Timer`
- **Short Description Variant A (`79/80` chars):** `Multi-timer, sequences & stopwatch for Wear OS with haptic cues, Tile & 4 comps.`
- **Short Description Variant B (`78/80` chars):** `Run parallel named timers, routines & stopwatch on Wear OS. Offline, no subs.`
- **AI-Discovery Full Description Opener + Bullets:**
  > **Run multiple named countdown timers, chained step sequences, and a stopwatch simultaneously right on your Wear OS watch—standalone, offline, with zero phone companion or account required.** Give every timer a distinct haptic vibration pattern so you know whether it's the oven, laundry, or a rest break without looking at your wrist.
  > - **Built for Parallel Workflows:** Named countdowns, quick presets, chained timer sequences, and a dedicated stopwatch with local history.
  > - **Full Wear OS Surface Integration:** Includes a quick-launch **Wear OS Tile**, **Ongoing Activity** status indicator, and **4 Watch Face Complications** (Urgent Timer, Stopwatch, Start Stopwatch, Stopwatch Status).
  > - **Reliable Alerts & Fair Pricing:** Finished timers buzz up to 6 times so you won't miss them; dismissing one keeps others alerting. Free core timers + optional one-time Pro (`countcue_pro_unlock`)—no ads, no subscription.

---

## Pillar B — Visual Assets & Creative Audit

- **Live Play Assets (`en-US`):** Icon (`1`), Feature Graphic (`1`), Wear Screenshots (`6/8` — PASS; room to add 2 more showing **Sequences** and **Stopwatch/Complications**!), Demo Video (`https://youtube.com/shorts/fbD-6LhOtnQ?si=...` — PASS).
- **Local Asset Checks:** `store-assets/feature-graphic-1024x500.png` verified `1024x500`, 24-bit RGB PNG, `alpha=False`, `557.7 KB` (**PASS**). Zero alpha defects across all 50 local assets.

---

## Pillar C — In-Code Marketing, Retention & Monetization Hooks

1. **In-App Review API (`ReviewManager`):** **MISSING IN CODE!** `app/build.gradle.kts` includes `review`, yet zero `.kt` files call `ReviewManagerFactory` (only manual `GooglePlayRatingLauncher.kt:43-45`). With **5.00★** sentiment and 119 active users, adding a polite post-milestone rating trigger (e.g., after 10 completed timers) will rapidly build rating count `N` for featuring eligibility!
2. **Onboarding & Time-to-Value:** Standalone (`wear_standalone=true`), `OnboardingFeature.kt`, rotary-friendly UI + `:baselineprofile` for snappy cold start!
3. **Wear OS Surface Visibility:** **Gold standard** — `CountCueTileService`, **4** `SuspendingComplicationDataSourceService` providers (all `UPDATE_PERIOD_SECONDS=0`), and `OngoingActivity` (`TimerOngoingNotifier.kt:103`). Showcase all 4 complications in Play copy & screenshots!
4. **Monetization & Store Labels:** Clean Play Billing one-time product (`countcue_pro_unlock`), zero ads (`"In-app purchases"` only), `restorePurchases` wired in both `SettingsScreen.kt:324` and `PaywallViewModel.kt:110`.
5. **Retention & Re-engagement:** Deep links (`countcue://`), exact alarms, boot recovery, local history, OngoingActivity.
6. **Viral / Cross-Promo Loops:** Zero cross-promo link (`8067447984067693441`) in `SettingsScreen.kt` — natural cross-promo hub to `IntervalTimer` (HIIT/Tabata), `HapticStageDirector` (speeches/talks), `SimpleCounter`, and `CompoundTally`.
7. **Instrumentation:** Zero third-party analytics SDKs (`Amplitude` hit in `AndroidHapticPatternPlayer.kt:44` is vibration amplitude).

---

## Pillar D — Technical Quality Signals (Android Vitals & Bloat)

- **URGENT Stability Alert (Bulk Crashes vs Active Base):**
  - Bulk `stats/crashes` (`2026-11-04`–`2026-12-16`) logged **20 crashes and 10 ANRs** across just ~119 active devices!
  - Reporting API only returned `excessiveWakeupRate=0.0%` (2 days, 50 users — below threshold for crash/ANR rate export).
  - **Action Required:** Inspect the 20 crashes + 10 ANRs in *Play Console > Android vitals* immediately! On a 119-user app, 20 crashes / 10 ANRs risks breaching Wear OS **4% crash / 5% ANR per-watch thresholds** and destroying CountCue's **5.00★** rating! Check `SequenceViewModels.kt:412`, `StopwatchScreen.kt:72`, `ValueStepper.kt:95` (`while (true)` loops) and `WAKE_LOCK` + `SCHEDULE_EXACT_ALARM` broadcast receiver execution time.
- **2027 Readiness & Bloat:** `targetSdk=36`, `isMinifyEnabled=true`, `isShrinkResources=true`, `:baselineprofile`, 0 native libs. `app/src/main/res/drawable/countcue_launcher.png` (`147.9 KB`) is the entire drawable footprint (convert to WebP/vector to save ~100 KB).

---

## Pillar E — Growth Levers, Reviews & Experiment Plan

- **Reviews & Sentiment:** `1` live review in the 7-day API window (**5★**!). Historical reviews & total `N` `MISSING_FROM_MCP`. Rating: **5.00★**.
- **KPI Baseline:** `119` active devices | `74` 30d installs | **13.87% conversion** (`238` visitors -> `33` acq) | July 2026 CTR: `MISSING_FROM_MCP` | Rating: **5.00★**.
- **Store Listing Experiments (2):**
  1. **Short Description test:** Current vs Variant A (`Multi-timer, sequences & stopwatch for Wear OS with haptic cues, Tile & 4 comps.`).
  2. **Wear Screenshot 1 test:** Multi-timer active stack ("Pasta 4:12 • Sauce 8:30 • Bread 2:00") vs single timer frame.
- **Custom Store Listings (2):**
  1. **Cooking & Kitchen Multi-Timer on Watch** (`wear os cooking timer`, `multi timer smartwatch`).
  2. **Routines & Chained Sequences** (`wear os routine timer`, `haptic sequence timer`) — **reconcile the 18 unlocalized Play languages** (either localize strings or drop unlocalized listings!).
- **Editorial / Featuring Path:** **STRONG Apps Innovation Corner / Wear OS Essentials candidate** (`5.00★`, Baseline Profile, 4 Complications, Tile, OngoingActivity, Shorts video) — **immediately after diagnosing and fixing the 20 crashes / 10 ANRs!**
