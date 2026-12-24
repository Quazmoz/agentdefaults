# Marketing & Growth Audit — WristNote (`com.quazmoz.wristnote`)

**Portfolio Role:** #3 Active App & Biggest Conversion-Rate Leak (359 active devices, **8,373 visitors/mo at only 2.23% conversion!**)  
**Local Repo:** `/Users/quinnfavo/AndroidStudioProjects/WristNote`  
**Play Track State:** `production` (`1.3.12`, `321`) & `wear:production` (`322`); newer `1.3.13` (`331` / `332`) on `internal` & `wear:internal`. 177 countries (`restOfWorld=true`). Pending review state: `MISSING_FROM_MCP`.  
**Website:** `https://consultant.quinnfavo.com/apps/wristnote` (`details.contactWebsite` matches; `contactEmail`: `quazmoz@vivaldi.net`)

---

## Pillar A — Metadata, Policy & 2026 AI Discovery

### Current Listing & Policy Audit (`en-US`)
- **Title (`30/30` chars):** `WristNote: Voice Notes & Lists` — Full 30/30 utilization, clean `[Brand]: [Core Function]`, policy-compliant.
- **Short Description (`76/80` chars):** `Notes, checklists and reminders on your phone, with voice-to-text on Wear OS` — Clear, policy-compliant, **but leads with generic `"Notes, checklists"` instead of the differentiating Wear OS voice/wrist-capture wedge!**
- **Full Description (`2,362/4,000` chars):** Clear structure (`ON YOUR PHONE`, `ON YOUR WATCH`), explicitly clarifies *"never records or stores audio"* (great privacy trust builder). Leaves ~1,600 chars unused where sub-intent use cases (hands-free grocery lists, shift timestamps, offline watch notes, one-time Pro vs Free) could strengthen Ask Play ranking.
- **Release Notes (`1.3.12`, localized in 11 locales):** Strong, user-facing, covers both phone and Wear OS improvements.
- **Primary Category & Tags:** `MISSING_FROM_MCP` (*Play Console > Store settings*). Recommend **Productivity**; tags: `Notes`, `Voice`, `Checklists`, `Wear OS`.

### 2026 AI Discovery & Conversion-Leak Analysis
- **MASSIVE Traffic/Conversion Diagnosis (`stats/store_performance/*_traffic_source.csv`):**
  - WristNote pulls **8,373 store visitors/30d** (#2 highest traffic in the entire portfolio!) yet converts only **2.23%** (`187` acquisitions)!
  - `Google Play search` specifically brings **6,541 visitors at 1.5% conversion** (`98` acquisitions), led by generic `"Notes"` (`1,623` visitors -> `27` acquisitions = **1.7% conv**!).
  - **Root Cause:** Broad `"Notes"` phone shoppers see a Wear OS-branded app (`WristNote`) with a **3.40★** rating and bounce back to Google Keep / Samsung Notes. Meanwhile, Wear OS shoppers searching for *"watch voice notes"* or *"wear os checklist"* see a phone-first short description!
- **Localization Gap:** Code ships **18** `res/values-*` locales (including `ar`, `fil`, `zh-TW`, `hi`, `ru`, `tr`, `zh-CN`), while Play has only **11** localized listings — **7 shipped high-volume markets lack Play metadata**!
- **Website Parity:** `consultant.quinnfavo.com/apps/wristnote` matches platform, price, Tile/Complication flags, and `accountRequired=false`, **EXCEPT `videoUrl` is `null`** despite Play having Shorts demo `https://youtube.com/shorts/NWfUvBocdKs`.

### Proposed Copy Upgrades (Proposal Only — Do Not Push)
- **Title (`29/30` chars — sharpen watch wedge):** `WristNote: Wear OS Voice Note` *(or keep `WristNote: Voice Notes & Lists` `30/30` if keeping generic phone search traffic while fixing screenshots + rating).*
- **Short Description Variant A (`79/80` chars):** `Voice-to-text notes, checklists & timestamps on Wear OS watch + Android phone.`
- **Short Description Variant B (`78/80` chars):** `Dictate notes & tick checklists on your Wear OS watch—synced offline to phone.`
- **AI-Discovery Full Description Opener + Bullets:**
  > **Capture ideas, checklists, and exact-second timestamps straight from your Wear OS wrist—synced privately to your Android phone with no cloud account.** WristNote converts speech to text using Android speech recognition and never records or stores raw audio files.
  > - **Built for Wear OS First:** Dictate or type notes on your watch, launch from **2 Wear OS Tiles** (Quick Capture & Pinned Note) or **2 Watch Face Complications** (Record & Timestamp), and check off lists offline without your phone.
  > - **Full Phone Workspace:** Organize with folders, tags, pins, colors, recurring reminders, 30-day Trash recovery, Home Screen Widget, and local file backup.
  > - **Simple Pricing:** Free core notes and sync; optional one-time Lifetime Pro (`wristnote_pro_lifetime`) with zero subscriptions.

---

## Pillar B — Visual Assets & Creative Audit

- **Live Play Assets (`en-US`):** Icon (`1`), Feature Graphic (`1`), Phone Screenshots (`6/8` — PASS), Wear Screenshots (`8/8` — PASS), Demo Video (`https://youtube.com/shorts/NWfUvBocdKs` — PASS, Shorts format great for Play Shorts / Ask YouTube!).
- **Local Asset Compliance & Policy Defects:**
  1. **Prohibited legacy path + Alpha PNGs:** `docs/play-store/screenshots/output/phone/` contains **12 PNGs with alpha channels (`alpha_count=12`)** (`01-inbox-empty.png`, `04-detail-note.png`, `07-pro.png`, `08-privacy.png`, `09-onboarding.png`, etc.). Per `android-portfolio/standards/play-store-screenshots.md`, screenshots belong under `play-store/screenshots/<locale>/<form-factor>/` and must be 24-bit RGB PNG/JPEG with **zero alpha**.
  2. **Conversion Killer in Screenshot 1:** Local asset filename `01-inbox-empty.png` is a huge red flag — verify live Screenshot 1 does **not** show an empty inbox! Frame 1 must show populated rich notes + a live watch dictation/checklist sync workflow to stop the 98.5% search bounce rate.

---

## Pillar C — In-Code Marketing, Retention & Monetization Hooks

1. **In-App Review API (`ReviewManager`):** **PRESENT** — `mobile/src/main/kotlin/com/quazmoz/wristnote/mobile/review/PhoneReviewCoordinator.kt:81` (`ReviewManagerFactory.create(app)` with 10s timeout). **Audit Action:** Inspect trigger conditions in `PhoneReviewCoordinator.kt` — with **3.40★** rating, ensure prompts trigger only after successful phone↔watch sync or ≥5 saved notes, never during onboarding or after speech-recognition errors.
2. **Onboarding & Time-to-Value:** Has dedicated `OnboardingScreen.kt` on mobile; watch is `wear_standalone=true` with direct Tile & Complication entry. Audit whether `OnboardingScreen` adds unnecessary taps before a phone user can create their first note.
3. **Wear OS Surface Visibility:** **Best-in-class Wear architecture** — 2 Tiles (`WristNoteTileService`, `PinnedNoteTileService`) + 2 Complications (`RecordComplicationService`, `TimestampComplicationService`, `UPDATE_PERIOD_SECONDS=0`) + Phone Widget (`QuickCaptureWidget.kt:27`). **Marketing Miss:** The two Tiles and two Complications are NOT highlighted in the top half of the Play description!
4. **Monetization & Store Labels:** Clean one-time Play Billing (`wristnote_pro_lifetime`), zero AdMob (`"In-app purchases"` only), `queryPurchasesAsync` restore on both mobile (`BillingManager.kt:231`) and wear (`WearBillingManager.kt:182`).
5. **Retention & Re-engagement:** Recurring reminders (`ReminderScheduler.kt`), Home Widget (`QuickCaptureWidget`), 2 Watch Tiles, 2 Complications, 30-day Trash. Solid retention hooks (`152` uninstalls vs `300` install events = ~51% retention).
6. **Viral / Cross-Promo Loops:** Supports sharing notes (`NoteShare.kt:34`) AND receiving `ACTION_SEND` shares (`MainActivity.kt:434`). **Missing** `"More by Quazmoz"` link (`8067447984067693441`) in `SettingsScreen.kt` — cross-promote `ThoughtFerry` (or consolidate it!), `CountCue`, and `MedTick`.
7. **Instrumentation:** Zero third-party analytics SDKs (clean privacy posture).

---

## Pillar D — Technical Quality Signals (Android Vitals & Bloat)

- **Android Vitals (28-day Reporting API + Bulk):**
  - Reporting API (`55–100` distinct users): `crashRate=0.0%`, `anrRate=0.0%`, `excessiveWakeupRate=0.0%` (23 days), `lmkRate=0.0%`.
  - Bulk crash log (`2026-11-05`–`2026-12-20`): Only `3` crashes, `2` ANRs in 30 days — **technically healthy!**
- **Battery & Wake Lock:** Both Complications use `UPDATE_PERIOD_SECONDS=0` (event-driven — ideal!). `while (true)` loops in `NoteMarkup.kt:250,260` and `BackupSettingsSection.kt:399` are parser/UI helpers, not background wake locks.
- **2027 Readiness & Bloat:**
  - `mobile` & `wear` set `targetSdk=36`, `isMinifyEnabled=true`, `isShrinkResources=true`. Native libs: `0`.
  - **Binary Bloat Flagged:** `mobile/src/main/res/drawable-nodpi/ic_launcher_playstore.png` (**285.0 KB**) AND `wear/src/main/res/drawable-nodpi/ic_launcher_playstore.png` (**285.0 KB**) = **570 KB of wasted Play Store listing icons bundled inside release APKs!** Remove from `res/drawable-nodpi/` (Play Store icons are uploaded separately, never needed in runtime `res/`).

---

## Pillar E — Growth Levers, Reviews & Experiment Plan

- **Reviews & Sentiment:** `0` reviews in 7-day API; historical reviews & `N` are `MISSING_FROM_MCP`. **Action:** Diagnose why WristNote sits at **3.40★** despite near-zero crashes — likely sync setup confusion, watch speech-to-text expectations (users expecting audio recording), or paywall friction.
- **KPI Baseline:** `359` active devices | `254` 30d installs | **2.23% conversion (`8,373` visitors -> `187` acq!)** | July 2026 CTR: `MISSING_FROM_MCP` | Rating: **3.40★**.
- **Store Listing Experiments (2 — Highest Leverage in Cluster 5):**
  1. **Phone Screenshot 1 & 2 test:** Replace any empty/plain UI opener with a crisp populated Phone + Watch sync hero ("Dictate on Watch → Organized on Phone, Offline"). Lifting conversion from `2.23%` to even `8%` on 8,373 monthly visitors adds **+480 installs/month** immediately!
  2. **Short Description test:** Variant A (`Voice-to-text notes, checklists & timestamps on Wear OS watch + Android phone.`) vs current.
- **Custom Store Listings (3):**
  1. **Wear OS Voice Notes & Dictation** (`wear os voice notes`, `smartwatch dictation app`).
  2. **Shift / Work Timestamp Logger** (`timestamp note app`, `wear os quick log`) — unique differentiator!
  3. **Localized Expansion (`zh-CN`, `zh-TW`, `hi-IN`, `ar`, `ru-RU`, `tr-TR`, `fil`)** — already localized in code!
- **Editorial / Featuring Path:** Blocked by **3.40★** rating; target `4.2★+` first, then nominate for Wear OS Productivity featuring.
