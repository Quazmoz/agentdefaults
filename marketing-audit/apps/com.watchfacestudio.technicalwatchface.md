# Marketing & Growth Audit — Simple Watch Face (`com.watchfacestudio.technicalwatchface`)

**Portfolio Role:** #43 App & **Broken / Stalled Legacy Watch Face Listing** (Tier 3 Overhaul-or-Archive Call!) (0 active, 0% conv)  
**Local Repo:** `/Users/quinnfavo/AndroidStudioProjects/.release-worktrees/SimpleWatchFace-final`  
**Play Track State:** **BROKEN SPLIT:** Ancient `1.0.1` (`2`, 2022!) is live on phone `production:completed`, while the modern WFF `2.1.0` (`4`) is stuck in **`wear:production:draft`** (`wear:internal:completed`)! Country availability: `171` (`restOfWorld=None`). Pending review state: `MISSING_FROM_MCP`.  
**Website:** `https://consultant.quinnfavo.com/apps/simple-watch-face` (`status: development`, `playUrl: null`) — **BROKEN PLAY `details.contactWebsite`:** Currently set to a raw bug-report query URL **`https://consultant.quinnfavo.com/support/simple-watch-face?type=bug&source=wear&app=Simple%20Watch%20Face&version=2.1.0`**!!

---

## Pillar A — Metadata, Policy & 2026 AI Discovery

### Current Listing & Policy Audit (`en-US`) — MULTIPLE DEFECTS
- **Title (`17/30` chars) — SEVERELY UNDERUTILIZED:** `Simple Watch Face` — Only 17/30 chars, completely generic, zero differentiation!
- **Short Description (`65/80` chars):** `Simple Watch face with Heart Rate, Steps, Battery Temp/Percentage` — Inconsistent capitalization (`"Watch face"`), leaves 15 unused chars, doesn't mention `Wear OS`, `6 accent colors`, or `3 custom complications` (shipped in `2.1.0`!).
- **Full Description (`335/4,000` chars) — POLICY & FORMATTING DEFECT:** Only 8% of allowed length, reads like a 2022 placeholder, **AND contains a raw HTML anchor tag `<a href="https://www.freepik.com/vectors/background">...</a>`** (Google Play discourages/strips raw HTML hyperlinks in descriptions — replace with plain text if attribution still applies, or remove if the new `2.1.0` WFF build no longer uses Freepik/Icons8 assets!).
- **Localization:** Only **1 Play locale (`en-US`)** despite **25 code locales** in `SimpleWatchFace-final`!
- **Primary Category & Tags:** `MISSING_FROM_MCP` (*Play Console > Store settings*).

### Proposed Copy Upgrades (Only If Revitalizing Instead of Archiving)
- **Title (`28/30` chars):** `Simple Watch Face: Clean WFF` *(or `Simple Watch Face: Minimal`, `26/30` chars — crisp minimalist intent!).*
- **Short Description Variant A (`79/80` chars):** `Minimal Wear OS Watch Face Format design: 6 accents, 3 complications & zero ads`
- **Short Description Variant B (`78/80` chars):** `Clean battery-friendly Wear OS watch face with 3 complications, HR & steps.`
- **AI-Discovery Full Description Opener + Bullets:**
  > **A clean, battery-friendly Wear OS 4+ watch face built with Google's Watch Face Format (WFF)—zero Android permissions, zero ads, and zero phone companion needed.**
  > - **Tailor Your Face:** Choose from 6 accent colors, show or hide the date and outer ring, and customize 3 watch-face complication slots (heart rate, steps, battery, weather, or any third-party complication).

---

## Pillar B — Visual Assets & Creative Audit

- **Live Play Assets (`en-US`) — FAILS MINIMUMS:** Icon (`1`), Feature Graphic (`1`), **Phone Screenshots (`1` — violates Play's 2-minimum for phone listings!)**, **Wear Screenshots (`2` — below the 4+ featuring minimum!)**, **Demo Video: MISSING**.
- **Local Asset Checks:** Only `1` local asset (`store-assets/feature-graphic-1024x500.png`, `57.6 KB`, `alpha=False`). Need at least **4–6 clean square Wear OS screenshots** (zero frames, zero marketing text, zero alpha) showing accent colors, complications, and AOD before promoting `wear:production:draft`!

---

## Pillar C — In-Code Marketing, Retention & Monetization Hooks

1. **Runtime Code:** Pure declarative **Watch Face Format (WFF)** (`watch_face_format=True`, `activity_count=0`, `permissions=[]`, `wear_standalone=true`) — clean technical overhaul in `2.1.0`, just never promoted out of `wear:production:draft`!
2. **Monetization:** `0` IAPs, `0` ads.

---

## Pillar D — Technical Quality Signals (Android Vitals & Bloat)

- **Android Vitals:** `0` active devices (stale 2022 phone build `1.0.1` has zero active installs!).
- **2027 Readiness & Bloat:** `2.1.0` uses `targetSdk=35` (bump to `36` before promoting), `minSdk=33`, drawables only `30.3 KB` (tiny, WFF-efficient!).

---

## Pillar E — Growth Levers, Reviews & Experiment Plan

- **Reviews & Sentiment:** `0` reviews, `0` active devices, last recorded install row was **September 2022** (`2022-09-11`)!
- **Strategic Decision Gate (Tier 3):**
  - **Option A (Promote Cleanly — ~1 hour effort):** Fix `details.contactWebsite` (remove bug-report query URL!), strip raw `<a href>` HTML from description, upload 4+ clean Wear screenshots of `2.1.0`, publish `wear:production`, update website from `development` → `live`!
  - **Option B (Unpublish / Archive — Recommended if focusing on higher-LTV utilities):** Unpublish this dormant 2022 listing so your Play Developer Page (`dev?id=8067447984067693441`) looks crisp and curated rather than carrying a 335-char, 2-screenshot listing!
