# Marketing & Growth Audit — RallyCue (`com.quazmoz.rallycue`)

**Portfolio Role:** #40 Active App & Early-Stage Voice Tennis Watch Scorekeeper Missing Screenshots, Tile & Video (0 active, 4.55% conv)  
**Local Repo:** `/Users/quinnfavo/AndroidStudioProjects/RallyCue`  
**Play Track State:** `wear:production:completed` (`0.2.23`, code `25`), `wear:internal:completed` (`25`), empty `production:draft`. 177 countries (`restOfWorld=true`). Pending review state: `MISSING_FROM_MCP`.  
**Website:** `https://consultant.quinnfavo.com/apps/rallycue` (`details.contactWebsite` matches; `contactEmail`: `quazmoz@vivaldi.net`)

---

## Pillar A — Metadata, Policy & 2026 AI Discovery

### Current Listing & Policy Audit (`en-US`)
- **Title (`28/30` chars):** `RallyCue: Tennis Scorekeeper` — Clean `[Brand]: [Core Function]`, 28/30 utilization, policy-compliant!
- **Short Description (`80/80` chars):** `Wear OS tennis scorekeeper with voice-assisted scoring, touch controls and Undo.` — Full 80/80 utilization, clearly states Wear OS + voice + touch + Undo!
- **Full Description (`3,414/4,000` chars):** Super clear, honest voice-recognition guardrails (*"checks what it heard against the current match state... does not guess"*, clarifies voice commands are English while UI supports 10+ languages), Always-On Display readability, exact scoring engine (Love/15/30/40, Deuce/Ad, Tiebreaks, Undo). Verify **Free vs one-time Pro (`rallycue_pro_lifetime`)** split is visible early!
- **Release Notes (`0.2.23`):** Localized in all 11 Play locales with great concrete value (`Listen once is now free`, AOD scoreboard, tap either side!) — though `0.2.23` reads early beta.
- **Primary Category & Tags:** `MISSING_FROM_MCP` (*Play Console > Store settings*). Recommend **Sports**; tags: `Tennis`, `Scorekeeper`, `Sports`, `Wear OS`.

### 2026 AI Discovery & Localization / Website Parity
- **MASSIVE Localization Gap (22 Code Locales vs 11 Play Listings):** Code ships **22 locales**, while Play lists **11** — **11 shipped languages** (`ar`, `zh-TW`, `hi`, `hu`, `id`, `ms`, `ru`, `th`, `tr`, `vi`, `zh-CN`) lack Play listings!
- **Website Parity:** `consultant.quinnfavo.com/apps/rallycue` matches platform & price (`Free + one-time Pro`, `tile=None`, `comp=None`, `acct=False`).

### Proposed Copy Upgrades (Proposal Only — Do Not Push)
- **Title (`28/30` chars — keep current):** `RallyCue: Tennis Scorekeeper`
- **Short Description Variant A (`79/80` chars):** `Hands-free Wear OS tennis scoreboard: tap or call points aloud, AOD & Undo. 1x`
- **Short Description Variant B (`78/80` chars):** `Standalone Wear OS tennis score tracker with voice scoring, tiebreaks & Undo.`
- **AI-Discovery Full Description Opener + Bullets:**
  > **Keep tennis score effortlessly on your Wear OS watch—tap either side of the court display or call the point aloud with verified voice scoring that never guesses a bad score.** Standalone on your watch with Always-On Display readability, exact Love/15/30/40/Deuce/Tiebreak rules, instant Undo, zero account, and zero ads.
  > - **Free Core Match Scoring:** Full touch scoring, server indicator, tiebreaks, Undo, **Ongoing Activity** quick return from the watch face, and free Listen-Once voice commands.
  > - **One-Time Pro (`rallycue_pro_lifetime`):** Hands-free continuous voice sessions and expanded match tools—no subscription.

---

## Pillar B — Visual Assets & Creative Audit

- **Live Play Assets (`en-US`):** Icon (`1`), Feature Graphic (`1`), **Wear Screenshots: ONLY `3/8`!!** — **FLAG: Below the 4+ minimum for featuring/promotional eligibility!** Add at least 2–3 more square Wear OS screenshots: (1) Always-On Display low-power match score, (2) Voice "Listen Once" confirmation screen, (3) Match Setup / Tiebreak / Summary! **Demo Video: MISSING (`""`)!**
- **Local Asset Checks:** Zero alpha issues across all `44` local assets (**PASS**).
- **Recommended 30s YouTube Shorts Demo:** Film on a real tennis court between points — tap watch, say `"My point"`, watch flips `30–15 → 40–15` cleanly! Huge organic appeal on `r/10s` (tennis subreddit) and YouTube Shorts!

---

## Pillar C — In-Code Marketing, Retention & Monetization Hooks

1. **In-App Review API (`ReviewManager`):** **MISSING IN CODE!** `wear-app/build.gradle.kts` includes `review`, yet zero Kotlin files call `ReviewManagerFactory`! Prompt gently right after a user finishes a completed set/match!
2. **Onboarding & Time-to-Value:** Standalone (`wear_standalone=true`), has `OnboardingPracticeController.kt` (lets players practice voice scoring before stepping on court — great UX!).
3. **Wear OS Surface Gap:** Implements `OngoingActivity` (`MatchOngoingActivityNotifier.kt:112`), **but has NO Wear OS Tile and NO Watch Face Complication** (`has_tile_service=False`, `has_complication_service=False`)! Adding a 1-tap *"New Tennis Match / Last Match Score"* Tile would boost court-side re-engagement!
4. **Monetization & Store Labels:** Clean Play Billing one-time product (`rallycue_pro_lifetime`), zero ads (`"In-app purchases"` only), `restorePurchases()` wired (`MainActivity.kt:457`, `PlayBillingRepository.kt:106`).
5. **Viral / Cross-Promo Loops:** **Missing** Match Score Summary Share (`ACTION_SEND` — tennis players love sharing `6–4, 7–5` match recaps!) AND `"More by Quazmoz"` (`8067447984067693441`) cross-promoting **`SimpleCounter`**, **`IntervalTimer`**, and **`WristExposure`** (UV Index on court!).
6. **Instrumentation:** Zero third-party analytics SDKs.

---

## Pillar D — Technical Quality Signals (Android Vitals & Bloat)

- **Android Vitals:** Below Reporting API threshold (`{}`); zero bulk crashes/ANRs (**clean!**).
- **Battery, Wake Lock & 2027 Readiness:**
  - **`targetSdk=35`** (`wear-app/build.gradle.kts`) — bump to `36`!
  - `VoiceSessionService` uses `FOREGROUND_SERVICE_MICROPHONE` + `WAKE_LOCK` permission + `while (true)` at `VoiceSessionService.kt:79`, while `MainActivity.kt:98-100` toggles `FLAG_KEEP_SCREEN_ON`. Audit `VoiceSessionService` timeout/auto-stop so a forgotten hands-free session cannot push partial wake locks past March 2026's **5% session threshold**!
  - **Drawable Bloat:** `wear-app/src/main/res/drawable-nodpi/rallycue_brand_icon.png` is **`243.9 KB`** of `360.8 KB` total drawables (**68%!**) — convert to WebP/vector!
  - `isMinifyEnabled=true`, `isShrinkResources=true`, 0 native libs.

---

## Pillar E — Growth Levers, Reviews & Experiment Plan

- **Reviews & Sentiment:** `0` reviews in 7d API; `<5` ratings (`MISSING_FROM_MCP`).
- **KPI Baseline:** `0` active devices | `2` 30d installs (`2` uninstalls) | `4.55%` conversion (`22` visitors -> `1` acq) | Rating: `<5`.
- **Store Listing Experiments (2):**
  1. **Short Description test:** Current vs Variant A (`Hands-free Wear OS tennis scoreboard: tap or call points aloud, AOD & Undo. 1x`).
  2. **Wear Screenshot 1 test:** High-contrast live match score (`40–30 • Set 1: 5–4 • Serve ●`) in sunlight-readable dark mode vs setup screen.
- **Custom Store Listings (2):**
  1. **Voice / Hands-Free Tennis Watch Score** (`wear os tennis score app`, `galaxy watch tennis scoreboard`).
  2. **Padel / Pickleball / Tennis Expansion Check** (consider whether adding Padel/Pickleball scoring modes later would 5× addressable market!). Also localize 11 unlocalized code languages!
- **Editorial / Featuring Path:** Add 2+ Wear screenshots (`3 → 5+`), bump `targetSdk=36`, ship `1.0.0`, record a 30s courtside Shorts demo, and share on `r/10s` & `r/WearOS` before spring/summer tennis season!
