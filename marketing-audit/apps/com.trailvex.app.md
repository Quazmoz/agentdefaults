# Marketing & Growth Audit — Trailvex (`com.trailvex.app` + `:pico`)

**Portfolio Role:** #44 App & **Highest-Upside Strategic Growth Bet (3D Interactive Survival Learning + Android XR/PICO + Recurring Subscription!)**  
**Local Repo:** `/Users/quinnfavo/AndroidStudioProjects/Trailvex` (**MISSING from `android-portfolio/registry/apps.yaml`!**)  
**Play Track State:** `internal:completed` (`1.1.0`, code `6` — pre-production!). Pending review state: `MISSING_FROM_MCP`.  
**Website:** `https://consultant.quinnfavo.com/apps/trailvex` (`status: development`, `price: 'Free + optional purchases'`, `playUrl: null`)

---

## Pillar A — Metadata, Policy & 2026 AI Discovery

### Current Internal Listing & Policy Audit (`en-US`)
- **Title (`25/30` chars):** `Trailvex: Survival Skills` — Clean `[Brand]: [Core Function]`, 25/30 utilization, policy-compliant (`"3D"` or `"Outdoor"` could boost browse appeal!).
- **Short Description (`76/80` chars):** `Learn survival skills in short 3D drills. Every lesson links to its sources.` — **Standout, credible hook!** Unites interactive 3D drills + source citations (huge E-E-A-T trust signal for Ask Play!).
- **Full Description (`2,401/4,000` chars):** **Phenomenal storytelling!** Introduces **Pips the Red Panda**, 5 tactile drill mechanics (`Build it`, `Time it`, `Sort it`, `Order it`, `Call it`), **60 lessons**, and **185 source-linked field notes** citing **NPS, NWS, MedlinePlus, and EPA**!
  - **Pre-Launch Must-Add:** Explicitly explain **Free vs Trailvex Plus subscription (`trailvex_plus_monthly`), World Pass (`trailvex_world_pass`), and optional gem packs**, **medical/emergency disclaimer** (*"educational preparedness drills—not a substitute for professional medical/rescue training"*), **offline access**, and **Home Screen Campfire Widget**!
- **Release Notes (`1.1.0`):** Currently empty (`{}`) — draft punchy launch notes before promoting to `production`.
- **Primary Category & Tags:** `MISSING_FROM_MCP`. Recommend **Education** (high organic discovery for Duolingo-style skill apps!) or **Adventure/Educational Game**; tags: `Survival`, `Education`, `3D`, `Outdoor`.

### 2026 AI Discovery & Pre-Launch Parity Checklist
- **Registry Gap:** Add `Trailvex` (`Quazmoz/Trailvex`) to `/Users/quinnfavo/Documents/git/android-portfolio/registry/apps.yaml`!
- **Localization Opportunity:** Currently **English-only (`1` locale)** — fine for a focused US/UK/CA/AU `1.1.0` launch, then localize into `es-419`, `de-DE`, `fr-FR`, `pt-BR`, `ja-JP` once retention validates!
- **Website Parity:** Update `consultant.quinnfavo.com/apps/trailvex` to `live` + Play URL + demo video simultaneously on public launch day!

### Proposed Copy Upgrades (Pre-Production Launch Polish)
- **Title (`29/30` chars):** `Trailvex: 3D Survival Skills` *(adds `"3D"` visual hook while staying crisp at 29/30!)*
- **Short Description Variant A (`79/80` chars):** `Bite-sized 3D survival & first-aid drills with Pips the red panda. Source-cited`
- **Short Description Variant B (`78/80` chars):** `Interactive 3D outdoor survival & emergency drills—60 lessons, 185 real notes.`
- **AI-Discovery Full Description Opener + Bullets:**
  > **Master real-world outdoor survival, weather safety, and emergency preparedness in 3-minute interactive 3D drills—guided by Pips the red panda around a campfire that grows with every skill you learn.**
  > - **Hands-On 3D Drills, Not Dry Flashcards:** Build fires, shelters, and water filters piece by piece; time sparks; sequence rescue steps; and make rapid weather decisions across **60 lessons**.
  > - **185 Verified Source-Cited Field Notes:** Every lesson links directly to authoritative references (National Park Service, National Weather Service, MedlinePlus, EPA) so you can verify every step. *(Educational drills only—not certified medical or emergency rescue advice.)*
  > - **Flexible Access & Zero Ads:** Play free core lessons offline with the **Campfire Home Widget**; optional Trailvex Plus, World Pass, or gem packs support ongoing 3D content—no intrusive ads.

---

## Pillar B — Visual Assets & Creative Audit

- **Live Play Assets (`en-US`, internal):** Icon (`1`), Feature Graphic (`1`), Phone Screenshots (`8/8` — PASS!), **Demo Video: MISSING (`""`)!**
- **#1 Pre-Launch Creative Must-Have:** Record a **30–45s YouTube Shorts launch trailer** starring Pips the Red Panda lighting the 3D campfire + 3 quick interactive drills (`Build a Shelter`, `Strike a Spark`, `Weather Call`) + tapping a source-cited NPS Field Note!
- **Android XR / PICO Module (`:pico`, `com.trailvex.pico`):** When publishing an Android XR track on Google Play, remember the mandatory **Android XR screenshot spec:** `4–8` screenshots at **`8:5` aspect ratio** (`1920×1200` minimum, `3840×2400` recommended, zero alpha)! Also plan 3 phone foldable screenshots + 4 tablet screenshots before April 2027!

---

## Pillar C — In-Code Marketing, Retention & Monetization Hooks

1. **In-App Review API (`ReviewManager`):** **PRESENT** — `app/src/main/kotlin/com/trailvex/app/review/PlayReviewCoordinator.kt:17` (`ReviewManagerFactory.create`)! Trigger right after lighting the campfire / completing Lesson 3 for a 4.8★+ launch wave!
2. **Onboarding & Time-to-Value:** Instant interactive hook (*"Pips has the first fire laid. Lighting it is your first lesson"*) — Duolingo-caliber time-to-aha!
3. **Monetization & Store Labels:** **Most sophisticated monetization stack in the entire Quazmoz portfolio!** Live Play catalog already configured with:
   - Subscription: `trailvex_plus_monthly`
   - One-time unlock: `trailvex_world_pass`
   - Consumables: `gems_pouch_120`, `gems_satchel_400`, `gems_chest_1200`
   - Zero ads (`AD_ID` absent -> clean `"In-app purchases"` badge!), `restorePurchases()` wired (`PlayBillingManager.kt:171,201`). **Pricing Strategy Tip:** Consider adding an **Annual `trailvex_plus_yearly` plan** (typically 2–3× LTV of monthly in Education apps!) alongside `trailvex_plus_monthly` and `trailvex_world_pass`!
4. **Retention & Re-engagement:** **Full retention suite already built** — Home Screen Widget (`CampfireWidgetProvider.kt:25`), Reminders (`CampfireReminders.kt:54`), NightWatch progression (`NightWatchEngine.kt`), and Cloud Sign-In (`GoogleCloudSignIn.kt:5` using `CredentialManager`!).
5. **BEST VIRAL LOOP READY AT LAUNCH (`CampPostcardSharer.kt:29-66`):** Built-in zero-backend **Campfire Postcard ShareSheet**! Ensure the shared postcard includes a clean Play Store link (`play.google.com/store/apps/details?id=com.trailvex.app`) and Pips mascot art!
6. **Instrumentation:** Zero invasive ad SDKs; note `GoogleCloudSignIn.kt` uses `CredentialManager` — verify **Restore Credentials / Zero-Tap Sign-In** compliance ahead of Google Play's **April 2027** deadline!

---

## Pillar D — Technical Quality Signals (Android Vitals & Bloat)

- **CRITICAL PRE-LAUNCH APK BLOAT FLAGGED (`5.31 MB` OF PNG DRAWABLES!):**
  - `pico/src/main/res/mipmap-xxxhdpi/ic_spatial_launcher.png`: **`1,675.2 KB`** (1.68 MB!)
  - `pico/src/main/res/drawable/icon_3d_layer_0.png`: **`1,121.1 KB`** (1.12 MB!)
  - `pico/src/main/res/drawable/icon_3d_layer_1.png`: **`798.8 KB`**
  - `app/src/main/res/drawable-xxxhdpi/ic_launcher_background.png`: **`149.6 KB`**
  - Converting those huge PNGs to lossless/lossy WebP can shave **3–4 MB** off download size immediately, directly lifting Play Store install conversion!
- **3D Engine, NDK & 2027 Readiness:**
  - Custom OpenGL ES 3D engine (`TrailvexGLRenderer.kt:1061`, `NightWatchEngine.kt:53`, `CampSoundPlayer.kt:106` `while (true)` loops) + `:benchmark` module (awesome!). Verify render/sound loops pause completely on `onPause` and profile **P90 RAM & GPU usage** ahead of **Feb 15, 2027** memory thresholds!
  - `:pico` references `ndk` — verify **64-bit + 16 KB page-size alignment** for all native libs!
  - Both `:app` and `:pico` enable `targetSdk=36`, `isMinifyEnabled=true`, `isShrinkResources=true`.

---

## Pillar E — Launch Plan, Growth Levers & Editorial Path

- **Launch Readiness Gate:** Still on `internal` (`1.1.0`). Before pushing to `production`: (1) compress 5.3 MB PNG bloat, (2) attach a 30s Pips 3D campfire Shorts trailer, (3) add `Trailvex` to `apps.yaml`, (4) flip `consultant.quinnfavo.com/apps/trailvex` to `live`.
- **Store Listing Experiments (Post-Launch):**
  1. **Icon test:** Expressive closeup of Pips the Red Panda beside the campfire vs geometric trail badge (character mascots crush Education CTR!).
  2. **Screenshot 1 test:** 3D Campfire + Pips + `"60 Source-Cited Survival Drills"` headline vs quiz screen.
- **Custom Store Listings (3 Post-Launch):**
  1. **Hiking / Backpacking / Camping Safety** (`wilderness survival app`, `camping first aid drills`).
  2. **Emergency Preparedness / Power Outage & Weather** (`emergency preparedness app offline`).
  3. **Gamified Learning / Duolingo-Style Skill Drills** (`learn survival skills app 3d`).
- **Editorial / Featuring Path:** **#1 EDITORIAL SHOWCASE BET IN THE ENTIRE PORTFOLIO!** Immediately after hitting `3.0★+` post-launch (`<4` months old), nominate for **Google Play New-Launch Featuring** AND **Apps Innovation Corner** (once `4.0★+`) — original 3D engine, lovable mascot, NPS/NWS/EPA source citations, zero ads, Widget, Camp Postcards, and XR expansion!
