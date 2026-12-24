# Marketing & Growth Audit — MedTick (`com.medtick`)

**Portfolio Role:** #2 Active App & Top Health/Routine Anchor (623 active devices)  
**Local Repo:** `/Users/quinnfavo/AndroidStudioProjects/medtick-wear`  
**Play Track State:** `production:completed` (`v4.2.16`, `1000069`), `wear:production:completed` (`4.2.16`, `69`); newer `v4.2.19` (`1000072` / `72`) sitting on `internal` & `wear:internal`. 177 countries (`restOfWorld=true`). Pending review state: `MISSING_FROM_MCP`.  
**Website:** `https://consultant.quinnfavo.com/apps/medtick-medication-reminder` (`details.contactWebsite` matches; `contactEmail`: `quazmoz@vivaldi.net`)

---

## Pillar A — Metadata, Policy & 2026 AI Discovery

### Current Listing & Policy Audit (`en-US`)
- **Title (`28/30` chars):** `MedTick: Medication Reminder` — Clean `[Brand]: [Core Function]`, 28/30 utilization, zero banned policy tokens.
- **Short Description (`79/80` chars):** `Medication reminders on your Wear OS watch or Android phone. No account needed.` — Excellent 79/80 utilization, clear device + privacy differentiator.
- **Full Description (`3,029/4,000` chars):** Clear, honest, structured (`MEDICATION REMINDERS ON YOUR WATCH`, `EASIER SETUP ON ANDROID`), strong offline/standalone watch framing.
- **Release Notes (`4.2.16`):** Good user-facing bullets, **BUT localized in ONLY 1 locale (`en-US`) despite 29 Play Store listing locales!** Non-English users see English release notes.
- **Primary Category & Tags:** `MISSING_FROM_MCP` (*Play Console > Store settings*). Recommend **Medical** (verify Health Apps declaration compliance) or **Health & Fitness**; tags: `Medication`, `Reminders`, `Wear OS`, `Health`.

### 2026 AI Discovery & Localization / Website Parity
- **CRITICAL Localization Over-Promise (29 Play Locales vs 11 Code Locales):**
  - Play Store advertises MedTick in **29 languages** (`cs-CZ`, `da-DK`, `es-419`, `fi-FI`, `hu-HU`, `id`, `iw-IL`, `nl-NL`, `no-NO`, `pl-PL`, `ro`, `ru-RU`, `sk`, `sv-SE`, `th`, `tr-TR`, `uk`, `vi`, plus 11 others).
  - Yet the codebase (`app/src/main/res` & `phone/src/main/res`) only ships **11 locales** (`values`, `ar`, `de`, `es`, `fr`, `hi`, `it`, `ja`, `ko`, `pt-rBR`, `zh-rCN`)!
  - **Impact:** Users in **18 advertised languages** (including Russian, Polish, Dutch, Turkish, Indonesian, Swedish, Ukrainian, Vietnamese) read a localized Play listing, install a medical reminder app, and get an **English-only UI** — a major driver of 1★–2★ reviews (current average: **3.71★**) and low conversion (`10.66%` vs `30–46%` on top utility apps).
- **Ask Play / Semantic Gaps:** Full description does not explicitly highlight **Wear OS Tile**, **Next-Dose Watch Face Complication**, **CSV dose history export** (Pro), or **Exact Alarm reliability** in the top 500 characters where AI summarizers extract value props.
- **Website Parity:** `consultant.quinnfavo.com/apps/medtick-medication-reminder` matches platform (`android-wear-os`), price (`Free + one-time Pro`), Tile/Complication flags, and `accountRequired=false`, **EXCEPT `videoUrl` is `null`** despite Play having `https://youtu.be/vTNc3n_YcDQ`.

### Proposed Copy Upgrades (Proposal Only — Do Not Push)
- **Title (`28/30` chars — keep or test):** `MedTick: Medication Reminder` (or `MedTick: Pill & Med Reminder`, `28/30` chars, adding high-volume `"Pill"` intent).
- **Short Description Variant A (`79/80` chars):** `Pill & medication reminders on Wear OS watch or phone. Offline, no account.`
- **Short Description Variant B (`78/80` chars):** `Standalone Wear OS & Android pill reminder with watch Tile, alarms & history.`
- **AI-Discovery Full Description Opener + Bullets:**
  > **Never miss a dose—whether your phone is nearby or left at home.** MedTick is a private, offline medication and pill reminder built for **Wear OS watches** and **Android phones**, with no account, cloud tracking, or subscription required.
  > - **Standalone Watch Alerts:** Schedule recurring or as-needed doses directly on Wear OS with notification or alarm-style alerts, plus a Next-Dose **Watch Face Complication** and quick-log **Wear OS Tile**.
  > - **Phone Companion & Standalone Phone Mode:** Manage schedules on Android, monitor watch sync/alarm readiness, or run phone-only reminders without a watch.
  > - **Transparent One-Time Pro:** Core scheduling and local dose logging are free forever; optional one-time MedTick Pro unlocks filtered CSV history export, review-first duplication, and expanded customization.

---

## Pillar B — Visual Assets & Creative Audit

- **Live Play Assets (`en-US`):** Icon (`1`), Feature Graphic (`1`), Phone Screenshots (`6/8` — PASS), Wear Screenshots (`6/8` — PASS), Demo Video (`https://youtu.be/vTNc3n_YcDQ` — PASS). Tablet/Foldable: `0` (plan 3 foldable screenshots before April 2027 adaptive standard).
- **Local Asset Checks:**
  - `play-store/2026-12-22-dose-history/upload/store/feature-graphic-1024x500.png`: `1024x500`, 24-bit RGB PNG, `alpha=False`, `219.9 KB` (**PASS**).
  - Non-listing video source icons (`play-store/2026-12-22-dose-history/video/.../icon.png`) have alpha (fine for video compositing; ensure live Play icon has no baked rounded corners).
  - Verify that Wear screenshot 1 or 2 explicitly displays the **Next-Dose Complication** and **MedTick Tile** with zero device frames or added marketing text.

---

## Pillar C — In-Code Marketing, Retention & Monetization Hooks

1. **In-App Review API (`ReviewManager`):** **MISSING IN CODE!** Both `app/build.gradle.kts` and `phone/build.gradle.kts` pull in the `review` dependency, yet **zero Kotlin files** call `ReviewManagerFactory` or `requestReviewFlow`! Only manual rating links exist (`SettingsRatingSection.kt`, `PlayStoreLauncher.kt`). **Huge Growth Miss:** Adding a polite, rate-limited `ReviewManager` trigger on phone after 7 consecutive logged doses (zero missed/error states) is the fastest path to lift **3.71★ → 4.4★+**.
2. **Onboarding & Time-to-Value:** Watch module is `wear_standalone=true` (wrist-first compliant). Pairing flow (`PairingConfirmationScreen.kt`) handles phone-watch handoff clearly, though reminder permission prompts (`POST_NOTIFICATIONS`, `SCHEDULE_EXACT_ALARM`, `USE_EXACT_ALARM`) must remain gated behind clear value explanations.
3. **Wear OS Surfaces:** Implements `MedTickTileService` (`app/src/main/java/com/medtick/tile/MedTickTileService.kt:13`) and `NextDoseComplicationService` (`NextDoseComplicationService.kt:24`). Neither is spotlighted in the first two paragraphs of the Play listing!
4. **Monetization & Store Labels:** Clean Play Billing one-time product (`medtick_pro`), zero AdMob/ads (`"In-app purchases"` only), `restorePurchases` wired (`UpgradeScreen.kt:84,92,113`).
5. **Retention & Re-engagement:** Strong core daily habit loop (`MedicationAlarmService`, `PhoneAlarmService`, exact alarms, boot recovery). Phone lacks a **Home Screen Next-Dose Widget** (`has_app_widget=False` in `phone/src/main/AndroidManifest.xml`) — adding a simple Glance widget on phone would boost D30 retention and phone-only adoption.
6. **Viral / Cross-Promo Loops:** Has CSV export via `FileProvider` + `ACTION_SEND` (`MainActivity.kt:528-533`). **Missing** `"More by Quazmoz"` link (`8067447984067693441`) in `SettingsScreen.kt` — cross-promote `WalkReset`, `WristPet`, and `FlexLog` to 623 active health-conscious users.
7. **Instrumentation:** Zero third-party analytics SDKs (strong privacy claim for a medical app).

---

## Pillar D — Technical Quality Signals (Android Vitals & Bloat)

- **Android Vitals (28-day Reporting API + Bulk Crash Log):**
  - Reporting API (recent 28d, ~150–300 distinct users): `crashRate=0.0%`, `userPerceivedCrashRate=0.0%`, `anrRate` avg `0.023%` (max `0.65%` — watch `0.47%` threshold!), `lmkRate` avg `0.023%` (max `0.65%`), `excessiveWakeupRate=0.0%`.
  - **Historical Crash Spike:** Bulk `stats/crashes` recorded **173 crashes** (`2026-10-01`–`2026-11-25`), confirming recent stability fixes worked, though lingering 1★ crash reviews likely explain the **3.71★** rating!
- **Battery / Wake Lock / Alarm Risks:**
  - `NextDoseComplicationService` sets **`UPDATE_PERIOD_SECONDS=900`** (every 15 minutes) in `app/src/main/AndroidManifest.xml`. Verify whether event-driven complication pushes (`ComplicationDataSourceUpdateRequester`) can replace or lengthen the 900s periodic poll to protect Wear OS battery.
  - `MinuteTicker.kt:8` (`while (true)`), `HomeScreen.kt:343`, `SweepMissedDosesUseCase.kt:135` — verify all loops are strictly lifecycle-scoped to active foreground UI, never background services.
  - `MedicationAlarmService.kt:188` explicitly guards against `startForegroundService()` timeout crashes (good defensive engineering).
- **2027 Readiness & Bloat:** Both `:app` and `:phone` set `targetSdk=36`, `isMinifyEnabled=true`, `isShrinkResources=true`. Native libs: `0`. Drawables: `294.5 KB` (no large raster offenders). Verify DEX >10 MB metrics in App Bundle Explorer (`MISSING_FROM_MCP`).

---

## Pillar E — Growth Levers, Reviews & Experiment Plan

- **Reviews & Sentiment:** `0` reviews in 7-day API window; historical reviews + `N` are `MISSING_FROM_MCP` (*Play Console > Ratings and reviews*). Audit older negative reviews for pre-4.2.16 crash/alarm-reliability complaints and reply noting the alarm-recovery fixes.
- **KPI Baseline:** `623` active devices | `321` 30d installs (`445` install events / `286` uninstall events) | `10.66%` conversion (`1,960` visitors -> `209` acq) | July 2026 CTR: `MISSING_FROM_MCP` | Rating: **3.71★**.
- **Store Listing Experiments (2):**
  1. **Short Description test:** Current vs Variant A (`Pill & medication reminders on Wear OS watch or phone. Offline, no account.`) — `"pill reminder"` is a much higher-intent search query than `"medication reminder"` alone.
  2. **Phone Screenshot 1 test:** Split phone + watch hero visual showing an active wrist reminder + "Taken" tap vs plain schedule list.
- **Custom Store Listings (3):**
  1. **Wear OS Standalone Pill Reminder** (`wear os pill reminder`, `galaxy watch medication alert`).
  2. **Privacy / Offline Medication Tracker** (`offline pill tracker no account`, `private med reminder`).
  3. **Localized Priority Markets (`es-ES`/`es-419`, `de-DE`, `ja-JP`)** — match code-supported locales; **remove or localize** the 18 Play locales that currently open into English!
- **Editorial / Featuring Path:** Blocked until rating crosses **4.0★+** (currently 3.71★). Once >4.0★, MedTick's standalone Wear OS + companion sync + privacy-first design is a strong **Apps Innovation Corner** / Wear OS Essentials candidate.
