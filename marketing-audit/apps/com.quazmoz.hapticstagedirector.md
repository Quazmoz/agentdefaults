# Marketing & Growth Audit — Haptic Stage Timer (`com.quazmoz.hapticstagedirector`)

**Portfolio Role:** #21 Active App & High-Value Professional Presenter Niche (20 active devices, 4.0% conv, 0 ratings)  
**Local Repo:** `/Users/quinnfavo/AndroidStudioProjects/HapticStageDirector`  
**Play Track State:** `wear:production:completed` (`1.0.10`, code `10`); newer `1.0.14` (code `14` — **Strong default cue strength + alarm-channel vibration!**) on `wear:internal`; empty `production:draft`. 177 countries (`restOfWorld=true`). Pending review state: `MISSING_FROM_MCP`.  
**Website:** `https://consultant.quinnfavo.com/apps/haptic-stage-director` (`details.contactWebsite` matches; `contactEmail`: `quazmoz@vivaldi.net`)

---

## Pillar A — Metadata, Policy & 2026 AI Discovery

### Current Listing & Policy Audit (`en-US`)
- **Title (`28/30` chars):** `Haptic Stage Timer for Talks` — Clear, specific, 28/30 utilization, policy-compliant.
- **Short Description (`70/80` chars):** `Silent Wear OS stage timer with haptic cues for talks and performances` — Policy-clean, leaves 10 chars unused where **speeches / presentations / offline** could capture wider presenter searches.
- **Full Description (`1,656/4,000` chars):** Good concrete presenter features (`Confidence Mode`, `Stage Lock`, milestone cues, overtime tracking, offline/standalone). **Missing:** Explicit **Free vs one-time Pro (`pro_upgrade`)** transparency (not stated in opener!), **Ongoing Activity** status, and speaker sub-intents (**Toastmasters, TED-style keynotes, teaching lectures, sermons, comedy sets, podcast/video recording**).
- **Release Notes (`1.0.10`):** Only 1 locale (`en-US`) despite 8 Play listings; `1.0.14`'s alarm-channel cue strength upgrade is a huge real-world reliability boost ready to promote!
- **Primary Category & Tags:** `MISSING_FROM_MCP` (*Play Console > Store settings*). Recommend **Productivity** or **Tools**; tags: `Timer`, `Presentation`, `Public Speaking`, `Wear OS`.

### 2026 AI Discovery & Localization / Website Parity
- **MASSIVE Localization Gap (23 Code Locales vs Only 8 Play Listings):** Code ships **23 locales**, while Play only lists **8** — **15 shipped languages** (`ar`, `fil`, `zh-TW`, `hi-IN`, `hu-HU`, `id`, `ms`, `nl-NL`, `pl-PL`, `pt-PT`, `th`, `tr-TR`, `uk`, `vi`, `zh-CN`) lack Play listings!
- **Website Parity:** `consultant.quinnfavo.com/apps/haptic-stage-director` aligns on platform, price, Tile/Complication, **EXCEPT `videoUrl` is `null`** despite Play having `https://youtu.be/F0HospGUjwA`.

### Proposed Copy Upgrades (Proposal Only — Do Not Push)
- **Title (`28/30` chars — keep current):** `Haptic Stage Timer for Talks` (or `Haptic Stage Timer: Speeches`, `28/30` chars).
- **Short Description Variant A (`79/80` chars):** `Silent Wear OS speech & presentation timer with milestone haptics & Stage Lock.`
- **Short Description Variant B (`78/80` chars):** `Vibrate-only Wear OS timer for talks, lectures & shows. Offline, Tile, 1x Pro.`
- **AI-Discovery Full Description Opener + Bullets:**
  > **Stay perfectly on pace during speeches, keynotes, lectures, sermons, or stand-up sets—using silent, felt-only wrist vibrations on your Wear OS watch.** No phone required, no wall clock peeking, no audience distractions, no account, and no subscription.
  > - **Presenter-Grade Controls:** Build reusable presets with milestone cues (e.g., 5 min left, 1 min left), final countdown pulses, overtime tracking, dimmed **Confidence Mode**, and **Stage Lock** against accidental taps.
  > - **Built for Wear OS:** Standalone offline operation, **Wear OS Tile**, **Watch Face Complication**, and **Ongoing Activity** status indicator.
  > - **Transparent Pricing:** Free core stage timer + optional one-time Pro (`pro_upgrade`) for expanded presets and run-of-show tools—no ads, no subscription.

---

## Pillar B — Visual Assets & Creative Audit

- **Live Play Assets (`en-US`):** Icon (`1`), Feature Graphic (`1`), Wear Screenshots (`8/8` — PASS), Demo Video (`https://youtu.be/F0HospGUjwA` — PASS).
- **Local Asset Checks:** `store-assets/feature-graphic-1024x500.png` (`1024x500`, 24-bit RGB, `alpha=False`, `380.2 KB` — **PASS**). Zero alpha issues across all 69 local assets.

---

## Pillar C — In-Code Marketing, Retention & Monetization Hooks

1. **In-App Review API (`ReviewManager`):** **MISSING IN CODE!** `app/build.gradle.kts` includes `review`, yet zero `.kt` files call `ReviewManagerFactory` (only manual `PlayRatingLauncher.kt:28-29`). Prompt gently on `SessionSummaryScreen.kt` after a user finishes their 3rd timed talk!
2. **Onboarding & Time-to-Value:** Standalone (`wear_standalone=true`), clean preset builder (`PresetEditorScreen.kt`, `RunOfShowScreens.kt`).
3. **Wear OS Surface Visibility:** Full Wear triad — `HapticStageDirectorTileService`, `StageComplicationService` (`UPDATE_PERIOD_SECONDS=0`), and `OngoingActivity` (`ActiveTimerService.kt:808`)!
4. **Monetization & Store Labels:** Clean Play Billing one-time product (`pro_upgrade`), zero ads (`"In-app purchases"` only), `restorePurchases()` wired (`ProUpgradeScreen.kt:59`).
5. **Retention & Re-engagement:** High churn (`15` uninstalls vs `17` installs in 30d) — presenters often test the vibration strength once and uninstall if default buzz feels weak! Promoting `1.0.14` (Strong default alarm-channel vibration!) directly fixes that!
6. **Viral / Cross-Promo Loops:** Zero cross-promo link (`8067447984067693441`) — cross-promote **`CountCue`** (multi-timer) and **`FlickDeck`** (presentation slide/webhook wrist gestures!).
7. **Instrumentation:** Zero third-party analytics SDKs.

---

## Pillar D — Technical Quality Signals (Android Vitals & Bloat)

- **Android Vitals:** Below Reporting API threshold (`{}`); zero bulk crashes/ANRs (**clean!**).
- **Battery & Wake Lock:** `ActiveTimerScreen.kt:205-207` cleanly clears `FLAG_KEEP_SCREEN_ON` when stopped or in Confidence Mode; `ActiveTimerService` uses `FOREGROUND_SERVICE_SPECIAL_USE`; `StageComplicationService` uses `UPDATE_PERIOD_SECONDS=0`. Audit `ActiveTimerScreen.kt:95` & `AppLimits.kt:40` (`while (true)`).
- **2027 Readiness & Bloat:** `targetSdk=36`, `isMinifyEnabled=true`, `isShrinkResources=true`, 0 native libs. `mipmap-xxxhdpi/ic_launcher_foreground.png` (`113.3 KB` of `421.3 KB`) convertible to WebP/vector.

---

## Pillar E — Growth Levers, Reviews & Experiment Plan

- **Reviews & Sentiment:** `0` reviews in 7d API; `<5` ratings (`MISSING_FROM_MCP`).
- **KPI Baseline:** `20` active devices | `7` 30d installs | `4.0%` conversion (`50` visitors -> `2` acq) | July 2026 CTR: `MISSING_FROM_MCP` | Rating: `<5`.
- **Store Listing Experiments (2):**
  1. **Short Description test:** Current vs Variant A (`Silent Wear OS speech & presentation timer with milestone haptics & Stage Lock.`).
  2. **Wear Screenshot 1 test:** Active "15:00 Keynote • 2m Warning" screen with clear visual milestone bars vs generic preset list.
- **Custom Store Listings (2):**
  1. **Public Speaking / Toastmasters / Keynote Pacing** (`speech timer wear os`, `presentation vibrating timer`).
  2. **15 Unlocalized Code Markets** (`zh-CN`, `zh-TW`, `nl-NL`, `pl-PL`, `tr-TR`, `hi-IN`, `ar`, etc.).
- **Editorial / Featuring Path:** Promote `1.0.14` first, wire `ReviewManager` on `SessionSummaryScreen`, and cross-promote from `CountCue` + r/PublicSpeaking & r/Toastmasters!
