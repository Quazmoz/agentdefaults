# Marketing & Growth Audit — SquadTap (`com.quinnfavo.squadtap`)

**Portfolio Role:** #30 Active App & **Tier 3 Reposition-or-Consolidate Candidate** Overlapping `WristRandom` (6 active, **1.96% conv**)  
**Local Repo:** `/Users/quinnfavo/AndroidStudioProjects/SquadTap`  
**Play Track State:** `wear:production:completed` (`0.8.1`, code `17`), `wear:internal:completed` (`16`), empty `production:draft`. 177 countries (`restOfWorld=true`). Pending review state: `MISSING_FROM_MCP`.  
**Website:** `https://consultant.quinnfavo.com/apps/squadtap` (`details.contactWebsite` matches; `contactEmail`: `quazmoz@vivaldi.net`)

---

## Pillar A — Metadata, Policy & 2026 AI Discovery

### Current Listing & Policy Audit (`en-US`)
- **Title (`28/30` chars):** `SquadTap: Random Team Picker` — Clear, specific, 28/30 utilization, policy-compliant.
- **Short Description (`75/80` chars):** `Pick a winner, random partners or two balanced teams on your Wear OS watch.` — Clear, policy-safe, leaves 5 chars.
- **Full Description (`2,687/4,000` chars):** Very clear, generous free tier (up to 64 participants, Tap and Pass, balanced teams, reshuffle, Tile, offline, no account), clean Pro (`squadtap_pro_lifetime`) section.
- **Release Notes (`0.8.1`):** Localized in all 13 Play locales — clean, though version `0.8.1` still reads pre-1.0!
- **Primary Category & Tags:** `MISSING_FROM_MCP` (*Play Console > Store settings*). Recommend **Tools** (or **Sports**); tags: `Team Generator`, `Random Picker`, `Coaching`, `Wear OS`.

### 2026 AI Discovery, Cannibalization & Parity Gaps
- **CRITICAL Portfolio Overlap (`WristRandom` vs `SquadTap`):**
  - Sibling `WristRandom` (`com.quazmoz.wristrandom`) has **114 active devices** and **18.33% conversion**, and ALREADY includes a **Team Splitter** (`TeamSplitterScreen.kt`) plus Dice, Coin, Number, Picker, and Wheel!
  - `SquadTap` has only **6 active devices**, **1 install in 30 days**, and **1.96% conversion** (`51` visitors -> `1` acq)!
  - **Brutal Strategic Call:** Do NOT keep spending equal engineering/ASO hours maintaining SquadTap as a generic randomizer! Either:
    - **Option A (Reposition narrowly):** Target **PE Teachers, Youth Sports Coaches & Workshop Facilitators** (*"Tap-and-Pass Random Teams for Up to 64 Players"* — where SquadTap's Tap-and-Pass mechanic genuinely beats WristRandom!), OR
    - **Option B (Consolidate/Freeze):** Fold Tap-and-Pass into `WristRandom` Pro and leave `SquadTap` in low-maintenance mode.
- **Website Parity Errors (`consultant/src/data/publicAppRegistry.ts`):**
  1. `hasTile` is **`null`** even though `QuickStartTileService` shipped in `0.8.1` and is highlighted on Play!
  2. `videoUrl` is **`null`** despite Play having `https://youtu.be/oz1W2d1igC0`.
- **Localization Gap (25 Code Locales vs 13 Play Listings):** **12 shipped code languages** (`ar`, `fil`, `zh-TW`, `hi-IN`, `hu-HU`, `ms`, `pt-PT`, `th`, `tr-TR`, `uk`, `vi`, `zh-CN`) lack Play metadata.

### Proposed Copy Upgrades (Proposal Only — Do Not Push)
- **Title (`29/30` chars):** `SquadTap: Team & Pair Maker` *(or keep `SquadTap: Random Team Picker`, `28/30` chars — strong keyword match for coaches/teachers).*
- **Short Description Variant A (`79/80` chars):** `Split up to 64 players into random teams, pairs or turn order on Wear OS. Tile.`
- **Short Description Variant B (`78/80` chars):** `Wear OS team generator & Tap-and-Pass picker for sports, class & games. 1x Pro`
- **AI-Discovery Full Description Opener + Bullets:**
  > **Split pickup games, PE classes, classrooms, or game nights into balanced random teams, pairs, or turn order straight from your Wear OS watch—with zero permissions, zero phone needed, and zero ads.**
  > - **Unique Tap-and-Pass Mode:** Players tap your watch one by one to reveal their secret team or partner—supports up to 64 participants free offline.
  > - **Quick Wrist Launch:** One-tap **Wear OS Tile** remembers your last group size; optional one-time Lifetime Pro (`squadtap_pro_lifetime`) adds saved rosters and multi-team splits—no subscription.

---

## Pillar B — Visual Assets & Creative Audit

- **Live Play Assets (`en-US`):** Icon (`1`), Feature Graphic (`1`), Wear Screenshots (`6/8` — PASS), Demo Video (`https://youtu.be/oz1W2d1igC0` — PASS).
- **Local Asset Checks:** `store-assets/feature-graphic-1024x500.png` (`368.0 KB`, `alpha=False`) and all `79` local assets have `alpha=False` (**PASS**). Make Wear Screenshot 1 showcase the **Tap-and-Pass team reveal** ("Player 4 → Team Blue") rather than a dry number picker!

---

## Pillar C — In-Code Marketing, Retention & Monetization Hooks

1. **In-App Review API (`ReviewManager`):** **MISSING IN CODE!** `app/build.gradle.kts` includes `review`, yet zero `.kt` files call `ReviewManagerFactory` (only manual `PlayRatingLauncher.kt`).
2. **Onboarding & Time-to-Value:** Instant zero-permission launch (`permissions=[]`!), standalone (`wear_standalone=true`), opens straight to modes (`0.8.1`).
3. **Wear OS Surface Visibility:** `QuickStartTileService` live; no Complication (`has_complication_service=False` — acceptable for an event-based picker).
4. **Monetization & Store Labels:** Clean Play Billing one-time product (`squadtap_pro_lifetime`), zero ads (`"In-app purchases"` only), `queryPurchasesAsync` restore (`PlayBillingRepository.kt:410`).
5. **Retention & Re-engagement:** Very low traffic (`2` install events, `1` uninstall in 30d).
6. **Viral / Cross-Promo Loops:** Zero cross-promo link (`8067447984067693441`) — cross-link bidirectionally with **`WristRandom`** and **`RallyCue`**!
7. **Instrumentation:** Zero analytics, zero permissions.

---

## Pillar D — Technical Quality Signals (Android Vitals & Bloat)

- **Android Vitals:** Below Reporting API threshold (`{}`); zero bulk crashes/ANRs (**clean!**).
- **Battery & Wake Lock:** Zero permissions, zero `WakeLock`, zero `AlarmManager`, zero foreground service — **zero battery risk.**
- **2027 Readiness & Bloat:** `targetSdk=36`, `isMinifyEnabled=true`, `isShrinkResources=true`, 0 native libs. **Drawable Bloat:** `app/src/main/res/drawable/ic_app_icon.png` (`180.3 KB` of `579.2 KB` total drawables) — convert to WebP/vector if ever rebuilt.

---

## Pillar E — Growth Levers, Reviews & Experiment Plan

- **Reviews & Sentiment:** `0` reviews in 7d API; `<5` ratings (`MISSING_FROM_MCP`).
- **KPI Baseline:** `6` active devices | `1` 30d install | **1.96% conversion** (`51` visitors -> `1` acq) | Rating: `<5`.
- **Store Listing Experiments (1 — Keep Effort Low):**
  1. **Short Description test:** Current vs Variant A (`Split up to 64 players into random teams, pairs or turn order on Wear OS. Tile.`).
- **Custom Store Listings (1):**
  1. **Coaches & PE Teachers Team Splitter** (`wear os team generator`, `random teams coach watch`).
- **Editorial / Featuring Path:** **Do NOT invest featuring effort here** — consolidate energy into `WristRandom` (19× more active users, 9× higher conversion!) or keep `SquadTap` on maintenance-only autopilot after fixing website `hasTile=true` + `videoUrl`!
