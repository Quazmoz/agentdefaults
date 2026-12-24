# Marketing & Growth Audit — Diagonal Stats Watch Face (`com.watchfacestudio.slatsstats`)

**Portfolio Role:** #42 App & Watch Face Format (WFF) Utility Face Needing Asset Hygiene & Website Cleanup (0 recent installs, 2 visitors)  
**Local Repo:** `/Users/quinnfavo/AndroidStudioProjects/.release-worktrees/DiagonalStats-final`  
**Play Track State:** `wear:production:completed` (`2.1.2`, code `10003`), `production:completed` (`blank` legacy track!), `alpha:draft`, `wear:beta:draft`. Country availability: `171` (`restOfWorld=None`). Pending review state: `MISSING_FROM_MCP`.  
**Website:** `https://consultant.quinnfavo.com/apps/diagonal-stats` — **MISMATCH:** Play `details.contactWebsite` is STILL legacy **`https://quazmoz.blogspot.com`**!

---

## Pillar A — Metadata, Policy & 2026 AI Discovery

### Current Listing & Policy Audit (`en-US`)
- **Title (`25/30` chars):** `Diagonal Stats Watch Face` — Clean, descriptive, policy-compliant; 5 unused chars (`Wear OS` or `Digital`).
- **Short Description (`75/80` chars):** `Diagonal digital time with steps, heart rate and battery on your watch face` — Clear, policy-safe, leaves 5 chars (`AOD` / `WFF` / `no ads`).
- **Full Description (`563/4,000` chars) — EXTREMELY THIN (14% OF LIMIT!):** Only 3 short sentences plus third-party icon/vector attributions! Fails to mention **Watch Face Format (WFF)** battery efficiency, **Always-On Display (AOD)** ambient mode (`06-ambient.png` exists!), **color accents** (`01-default-cyan.png`, `04-red-accent.png`, `05-monochrome-accent.png`), **optional seconds toggle** (`03-seconds-on.png`), **zero permissions**, **no ads**, or **Wear OS 4+ (`minSdk=33`) compatibility**!
- **Release Notes (`2.1.2`):** Generic 5-word line (`"Brand new release and overhaul"`) in only 1 locale despite 8 Play listings.
- **Primary Category & Tags:** `MISSING_FROM_MCP` (*Play Console > Store settings*). Recommend **Personalization**; tags: `Watch Face`, `Digital`, `Minimalist`, `Wear OS`.

### 2026 AI Discovery & Localization / Website Parity
- **MASSIVE Localization Gap (37 Code Locales vs Only 8 Play Listings):** Code ships **37 locales**, while Play lists only **8** — **29 shipped languages lack Play metadata!**
- **Website Parity Failures:**
  1. Play `details.contactWebsite` points to stale `https://quazmoz.blogspot.com` instead of `https://consultant.quinnfavo.com/apps/diagonal-stats`.
  2. `consultant.quinnfavo.com/apps/diagonal-stats` has **`price: null` AND `purchaseModel: null`**!

### Proposed Copy Upgrades (Proposal Only — Do Not Push)
- **Title (`29/30` chars):** `Diagonal Stats: Digital Face` *(or keep `Diagonal Stats Watch Face`, `25/30` chars — `"Watch Face"` is the mandatory head keyword in Personalization!).*
- **Short Description Variant A (`79/80` chars):** `Diagonal Wear OS digital watch face: steps, HR, battery, color themes & low-AOD`
- **Short Description Variant B (`78/80` chars):** `Battery-friendly WFF Wear OS watch face with diagonal time, HR, steps & themes`
- **AI-Discovery Full Description Opener + Bullets:**
  > **A crisp, high-contrast diagonal digital watch face built on Google's battery-efficient Watch Face Format (WFF) for Wear OS 4+ watches—zero permissions, zero phone companion, zero ads, and zero subscriptions.**
  > - **Glanceable Diagonal Layout:** Splits hours and minutes across a bold dark diagonal flanked by date, battery %, heart rate, and daily steps.
  > - **Customizable Styles & Low-Power AOD:** Switch accent themes (Cyan, Red, Monochrome, and more), toggle seconds display, and enjoy a clean battery-saving Always-On Display.
  > - **Compatibility:** Requires Wear OS 4+ (API 33+); available health metrics depend on watch hardware.

---

## Pillar B — Visual Assets & Creative Audit

- **Live Play Assets (`en-US`):** Icon (`1`), Feature Graphic (`1`), Wear Screenshots (`8/8` — PASS), **Demo Video: MISSING (`""`)**.
- **CRITICAL LOCAL ASSET DEFECTS FLAGGED:**
  1. **22 local Wear screenshots have `alpha=True` (`alpha_count=22`)** (`play-store/screenshots/wear/01-default-cyan.png` .. `06-ambient.png`) AND live in non-canonical `play-store/screenshots/wear/` (missing `<play-locale>/` folder!). Flatten alpha to 24-bit RGB PNG with opaque black background before any upload!
  2. **Single Watch Face Icon Policy Check:** `play-store/icon/icon-512.png` (`512x512`, `alpha=False`, `54.2 KB`) — visually verify the circular watch face scales cleanly to touch the outer edges with **zero added text, bezels, or decorative frames**!
  3. `play-store/feature-graphic/diagonal_stats_feature_graphic_1024x500.png` (`93.9 KB`, `alpha=False`) **PASS**.

---

## Pillar C — In-Code Marketing, Retention & Monetization Hooks

1. **In-App Review API:** N/A — pure declarative **Watch Face Format (WFF)** XML package (`activity_count=0`, zero Kotlin/Java runtime code!).
2. **Watch Face Format & Permissions:** `watch_face_format=True`, `wear_standalone=true`, `permissions=[]` — **gold-standard WFF compliance!**
3. **Monetization & Store Labels:** Pure **Free or Paid download** (`0` IAPs, `0` ads — confirm exact Play price and sync to `consultant.quinnfavo.com`!).

---

## Pillar D — Technical Quality Signals (Android Vitals & Bloat)

- **Android Vitals:** Zero crashes/ANRs. Pure WFF automatically complies with Wear OS's **1% watch-face battery threshold** (verify AOD pixel-on ratio `<15%` in WFF validator!).
- **2027 Readiness & Bloat:** **`targetSdk=35`** (`watchface/build.gradle.kts`) — bump to `36` when next updated; `isShrinkResources=false` (optional enable, though total drawables are only `7.3 KB` — ultra-tiny!).

---

## Pillar E — Growth Levers, Reviews & Experiment Plan

- **Reviews & Sentiment:** `0` reviews; `<5` ratings (`MISSING_FROM_MCP`).
- **KPI Baseline:** `2` visitors -> `0` acquisitions in 30d.
- **Store Listing Experiments (1):**
  1. **Icon test:** High-contrast Cyan/Amber diagonal circular watch face touching 512px edges vs darker variant.
- **Custom Store Listings (1):**
  1. **Battery-Friendly Digital Watch Face** (`minimalist wff watch face wear os`, `high contrast digital watch face`) — expand Play metadata to top 10 of its 37 already-translated code locales!
- **Editorial / Featuring Path:** **Tier 3 Low-Effort Maintenance** — fix `blogspot.com` URL, website blank `price`, thin description, and flatten local Wear PNG alpha, then keep on autopilot while focusing growth energy on utility apps!
