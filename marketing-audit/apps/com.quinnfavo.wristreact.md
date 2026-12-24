# Marketing & Growth Audit — WristReact (`com.quinnfavo.wristreact`)

**Portfolio Role:** #45 App & **Pre-Launch Wear OS Physiological Reaction Lab** (Local repo + MRA profile; NOT yet created in Play Console or website)  
**Local Repo:** `/Users/quinnfavo/AndroidStudioProjects/WristReact`  
**Play Track State:** **NOT FOUND (404)** in Google Play Developer API (not created in Play Console yet; `README.md` confirms M5 hardening complete, physical P0 blocked, checkout interlocked off).  
**Website:** **MISSING** from `consultant.quinnfavo.com/apps`!

---

## Pillar A — Pre-Launch Metadata, CRITICAL Policy Risk & 2026 AI Discovery

### CRITICAL PRE-LAUNCH POLICY WARNING (`README.md:19`)
- `README.md` proposes the launch title **`WristReact: Polygraph Lab`** (*"subject to brand/policy review"*).
- **Brutal Policy Assessment:** Using the word **`"Polygraph"`** (or `"Lie Detector"`) in a Google Play app title is a **high-risk rejection / suspension trigger** under Google Play's **Deceptive Behavior, Misleading Claims, and Health Content policies**, even with strong disclaimers (*"does not determine truthfulness, diagnose conditions or make psychological assessments"*).
- **Recommended Safe, High-Curiosity Positioning:** Frame WristReact honestly as a **Wear OS Heart-Rate & Motion Reaction Lab** (inspired by calm/stress/focus biofeedback & voluntary party/self-experiments) — zero deception claims, 100% policy-safe, and still instantly intriguing!

### Pre-Launch Copy Proposal (Ready for Play Console Creation)
- **Title (`27/30` chars):** `WristReact: HR Reaction Lab` *(alternative `29/30` chars: `WristReact: Stress & HR Lab` — zero `"Polygraph"` policy hazard!)*
- **Short Description Variant A (`79/80` chars):** `Wear OS heart-rate & motion reaction lab: guided prompts, Calm Challenge & logs`
- **Short Description Variant B (`78/80` chars):** `See real-time heart rate & motion shifts during timed watch experiments. Local.`
- **AI-Discovery Full Description Opener + Bullets:**
  > **Observe how your heart rate and wrist movement respond in real time during voluntary, timed experiments—standalone on Wear OS with an optional Android companion.** No account, no cloud uploads, no ads, and no proprietary watch-maker SDK required.
  > - **Three Bounded Lab Modes:** Guided Prompt Experiments (1–3 × 20-second windows after baseline rest), Calm Challenge (test breathing/steadiness), and Live Reaction Monitor—strictly capped at 210 seconds per session.
  > - **Privacy & Explicit Consent:** All readings stay on your watch. Optional live phone viewing or saved summary sharing requires explicit wearer approval on the watch, with local CSV export.
  > - **Honest Disclaimer:** WristReact measures heart rate and wrist motion changes only. It is **not** a lie detector, medical device, or diagnostic/psychological tool.
  > - **Free Core + Optional Lifetime Pro:** Zero ads, zero subscriptions.

### Localization & Website Pre-Launch Checklist
- **Code Locales (`11`):** Already ships `values`, `ar`, `de`, `es`, `fr`, `hi`, `it`, `ja`, `ko`, `pt-rBR`, `zh-rCN` — publish Play Store metadata in all **11** locales on day 1!
- **Website Parity:** Create a `consultant.quinnfavo.com/apps/wristreact` landing + privacy policy page before Play submission (required for `BODY_SENSORS` / `READ_HEART_RATE` Health Apps declaration!).

---

## Pillar B — Visual Assets & Creative Audit (Pre-Launch)

- **Local Asset Check:** `90` local store assets already exist with **`alpha=False`** (**PASS**)! Before creating the Play listing, confirm:
  - `512×512` icon (zero baked rounded corners, zero `"Polygraph"` text).
  - `1024×500` feature graphic (24-bit PNG/JPEG, zero alpha).
  - `4–8` square Wear OS screenshots (`>=384×384`, zero frames, zero marketing text, zero alpha) + `4–8` Phone screenshots (`1080px+`).
  - Record a 30s YouTube Shorts demo showing **Calm Challenge** live heart-rate line stabilizing while breathing!

---

## Pillar C — In-Code Marketing, Retention & Monetization Hooks

1. **In-App Review API (`ReviewManager`):** **MISSING** (`review` dependency absent in both `app` and `wear` Gradle) — add before v1.0 launch so early adopters generate ratings fast!
2. **Onboarding & Time-to-Value:** Watch is `wear_standalone=true` (wrist-first compliant!) and requires explicit wearer approval before phone live viewing (exceptional privacy design!).
3. **Missing Wear OS Surfaces:** Currently **`has_tile_service=False`** and **`has_complication_service=False`** (`wear/src/main/AndroidManifest.xml`) — adding a simple 1-tap **"Start Calm Challenge / Last Reaction Delta"** Wear OS Tile before launch will meaningfully lift Wear Store conversion and repeat usage!
4. **Monetization & Store Labels:** `PlayProBilling.kt:63` (`BillingClient` + `queryPurchasesAsync` restore at line 220) is built and currently interlocked off pending product creation; zero ads (`"In-app purchases"` only once enabled).
5. **Cross-Promo Hook:** Add `"More Wear OS Labs by Quazmoz"` (`8067447984067693441`) in phone About/Settings pointing to `WristSense`, `BaroGuard`, and `WalkReset`.

---

## Pillar D — Technical Quality Signals (Pre-Launch)

- **Health Permissions & 2026–2027 Policy:** Declares `BODY_SENSORS` and `android.permission.health.READ_HEART_RATE` on `:wear` (`wear/src/main/AndroidManifest.xml`). Complete Google Play's **Health Apps Declaration** honestly (*Fitness/Wellness experimentation — non-medical*) prior to review!
- **Battery & Bloat:** 210-second hard session cap prevents runaway heart-rate sensor battery drain (great built-in guard against March 2026 excessive wake lock penalties!). Both modules target `36`, `isMinifyEnabled=true`, `isShrinkResources=true`, 0 native libs, `0.0 KB` raster drawables (**ultra-lean!**).

---

## Pillar E — Pre-Launch Growth Plan

1. **Resolve Brand/Policy Name First:** Drop `"Polygraph"` → ship as **`WristReact: HR Reaction Lab`**.
2. **Complete Physical Watch P0 + Health Apps Declaration + Website Privacy Page.**
3. **Add `ReviewManager` + Wear Tile before public `1.0.0` launch** so it qualifies cleanly for **New-Launch Featuring** (`<4` months old, `3.0★+`)!
4. **External Launch Angle:** `"Calm Challenge"` biofeedback test on `r/WearOS` & YouTube Shorts (*"Can you keep your heart rate flat under a 20-second surprise question?"*) — fun, shareable, and 100% policy-compliant!
