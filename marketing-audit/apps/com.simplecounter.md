# Marketing & Growth Audit — Tally Counter for Wear OS (`com.simplecounter`)

**Portfolio Role:** #11 Active App & Paid-Download Evergreen Utility (87 active devices, 11.27% conv on paid app!)  
**Local Repo:** `/Users/quinnfavo/AndroidStudioProjects/simplecounter`  
**Play Track State:** `wear:production:completed` (`3.3.0`, code `43`) & `wear:internal:completed` (`43`). Pending review state: `MISSING_FROM_MCP`.  
**Website:** `https://consultant.quinnfavo.com/apps/tally-counter` — **MISMATCH:** Live Play `details.contactWebsite` is still stale **`https://quazmoz.blogspot.com`** AND exposes `contactPhone: +14123533810`!

---

## Pillar A — Metadata, Policy & 2026 AI Discovery

### Current Listing & Policy Audit (`en-US`)
- **Title (`25/30` chars):** `Tally Counter for Wear OS` — Clean, descriptive, policy-compliant; 5 unused chars.
- **Short Description (`80/80` chars):** `Tally counter for reps, laps and rounds, with a Tile and watch face complication` — Full 80/80 utilization, concrete use cases + Tile/Complication callout.
- **Full Description (`1,340/4,000` chars):** Clear, honest feature list (8 counters, step sizes 1–100, rounds 2–9,999, full-screen tap, crown/bezel, lock, undo reset, offline). Thin at 33% of max length — missing explicit **paid-once / zero-ads / zero-permissions / zero-subscription** value justification that converts paid-download shoppers and informs Ask Play!
- **Release Notes (`3.3.0`):** **Gold standard** — localized in all **29 Play locales** with clear user-facing changes!
- **Primary Category & Tags:** `MISSING_FROM_MCP` (*Play Console > Store settings*). Recommend **Tools**; tags: `Counter`, `Tally`, `Wear OS`, `Fitness`.

### 2026 AI Discovery, Cannibalization & Website/Localization Parity
- **CRITICAL Entity / Website Mismatch:** `details.contactWebsite` points to legacy `https://quazmoz.blogspot.com` instead of `https://consultant.quinnfavo.com/apps/tally-counter`. Update immediately in Play Console (*Store settings > Contact details*) so Gemini/Ask Play links the canonical product page, privacy policy, and brand entity! Also verify whether exposing `contactPhone` is intentional ahead of the Feb 2027 EU trader disclosure deadline.
- **Website Parity:** `consultant.quinnfavo.com/apps/tally-counter` matches platform & `Paid download`, **EXCEPT `videoUrl` is `null`** despite Play having Shorts video `https://www.youtube.com/shorts/FtOIdh-AEXM`.
- **Cannibalization vs `Compound Tally Tracker` (`com.quazmoz.compoundtally`):** Both are standalone Wear OS counters! Position **Tally Counter** as the **paid, zero-ads, single-screen fast clicker** (gym reps, swimming laps, prayer/tasbih/mala rounds up to 9,999, golf/birding) vs **Compound Tally** as a **multi-item grouped session tracker**.
- **Localization Gap:** Code ships **36 locales** vs **29 Play listings** — 7 shipped languages (`bg`, `bn-BD`, `ca`, `el-GR`, `hr`, `ms`, `fil`, `zh-TW`, `pt-PT`) are ready for Play listing expansion!

### Proposed Copy Upgrades (Proposal Only — Do Not Push)
- **Title (`29/30` chars):** `Tally Counter: Wear OS Click` *(or keep `Tally Counter for Wear OS`, `25/30` chars — already ranks cleanly for exact `"Tally Counter for Wear OS"` intent).*
- **Short Description Variant A (`79/80` chars):** `Standalone Wear OS clicker for reps, laps & rounds. Crown, Tile & zero ads.`
- **Short Description Variant B (`78/80` chars):** `Offline Wear OS tally counter: 8 counters, custom rounds, Tile & complication.`
- **AI-Discovery Full Description Opener + Bullets:**
  > **Count reps, swim laps, prayer beads, inventory, or scores right on your Wear OS watch—with zero ads, zero subscriptions, zero accounts, and zero permissions required.** Pay once and keep a fast, reliable standalone clicker on your wrist forever.
  > - **Built for Eyes-Free Counting:** Full-screen tap mode, rotating crown/bezel input, 8 named counters, custom step sizes (1–100), custom rounds (2–9,999 with 10/27/33/54/100/108 presets), screen lock, and reset undo.
  > - **Instant Watch Face & Tile Access:** Increment directly from the **Wear OS Tile** or view counts at a glance via the **Watch Face Complication**.
  > - **100% Local & Private:** Works completely offline without a phone companion or internet permission.

---

## Pillar B — Visual Assets & Creative Audit

- **Live Play Assets (`en-US`):** Icon (`1`), Feature Graphic (`1`), Wear Screenshots (`7/8` — PASS), Demo Video (`https://www.youtube.com/shorts/FtOIdh-AEXM` — PASS!).
- **Local Asset Checks:** `store-assets/feature-graphic-1024x500.png` (`1024x500`, 24-bit RGB, `alpha=False`, `516.6 KB` — **PASS**). All `253` local assets have `alpha=False` (**PASS**). Add an 8th Wear screenshot showcasing the custom round-size digit picker (`3.3.0` headline feature).

---

## Pillar C — In-Code Marketing, Retention & Monetization Hooks

1. **In-App Review API (`ReviewManager`):** **MISSING IN CODE!** `app/build.gradle.kts` includes `review`, yet zero `.kt` files call `ReviewManagerFactory` (only manual `PlayStoreLauncher.kt`). With **87 paid active users** and **0 ratings shown** (`<5` threshold), adding a gentle post-session review prompt unlocks social proof critical for converting paid-download shoppers!
2. **Onboarding & Time-to-Value:** Instant 0-permission launch (`permissions=[]`!), standalone (`wear_standalone=true`), ~1 tap to count.
3. **Wear OS Surface Visibility:** Implements `CounterTileService` + `CounterComplicationDataSourceService` (`UPDATE_PERIOD_SECONDS=0`).
4. **Monetization & Store Labels:** Pure **Paid download** (`0` IAPs, `0` subscriptions, `0` ads -> cleanest possible store badges!). High 11.27% conversion on a paid app proves willingness to pay.
5. **Retention & Re-engagement:** Strong **58% net retention** (`13` uninstalls vs `31` installs). Tile + Complication drive habitual daily use.
6. **Viral / Cross-Promo Loops:** Zero cross-promo link (`8067447984067693441`) in Options — add a subtle `"More Watch Apps by Quazmoz"` entry pointing to `CountCue`, `IntervalTimer`, and `CompoundTally`.
7. **Instrumentation:** Zero analytics, zero internet permission — best-in-class Data Safety.

---

## Pillar D — Technical Quality Signals (Android Vitals & Bloat)

- **URGENT ANR Alert:** Bulk `stats/crashes` (`2026-11-09`–`2026-12-14`) logged **0 crashes, 9 ANRs** across just ~87 active devices! Inspect those 9 ANRs in *Play Console > Android vitals* immediately (check Tile/Complication update broadcast or preference I/O on main thread) so paid buyers aren't frustrated and Wear OS 5% ANR threshold isn't breached!
- **Battery & Wake Lock:** Zero permissions, zero WakeLocks, zero AlarmManager, `UPDATE_PERIOD_SECONDS=0` — **zero battery risk.**
- **2027 Readiness & Bloat:** `targetSdk=36`, release `isMinifyEnabled=true`, `isShrinkResources=true`, 0 native libs, drawables only `165.1 KB`.

---

## Pillar E — Growth Levers, Reviews & Experiment Plan

- **Reviews & Sentiment:** `0` reviews in 7d API; no `ratings_*_overview.csv` file (under 5 ratings — verify in Console, `MISSING_FROM_MCP`).
- **KPI Baseline:** `87` active devices | `20` 30d installs | **11.27% paid conversion** (`71` visitors -> `8` acq) | July 2026 CTR: `MISSING_FROM_MCP` | Rating: `<5`.
- **Store Listing Experiments (2):**
  1. **Short Description test:** Current vs Variant A (`Standalone Wear OS clicker for reps, laps & rounds. Crown, Tile & zero ads.`).
  2. **Wear Screenshot 1 test:** High-contrast full-screen count + rounds counter vs Tile view.
- **Custom Store Listings (2):**
  1. **Prayer Beads / Tasbih / Mala Watch Counter** (`wear os tasbih counter`, `mala bead counter watch` — already has `33` & `108` round presets!).
  2. **Swimming Lap & Gym Rep Counter** (`wear os lap counter`, `gym rep clicker watch`).
- **Editorial / Featuring Path:** Fix 9 ANRs + reach `≥5` ratings at `4.3★+`, then strong candidate for paid Wear OS utility roundups.
