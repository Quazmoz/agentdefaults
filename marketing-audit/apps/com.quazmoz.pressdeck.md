# Marketing & Growth Audit — PressDeck (`com.quazmoz.pressdeck`)

**Portfolio Role:** #24 Active App & **4.50★ / 22.54% High-Converting Phone Utility Gem** (16 active, fresh 5★ review, Android TV + Foldables!)  
**Local Repo:** `/Users/quinnfavo/AndroidStudioProjects/PressDeck`  
**Play Track State:** `production:completed` (`1.9.14`, code `79`); local repo already at `1.10.0` (`80`). 177 countries (`restOfWorld=true`). Pending review state: `MISSING_FROM_MCP`.  
**Website:** `https://consultant.quinnfavo.com/apps/pressdeck` (`details.contactWebsite` matches; `contactEmail`: `quazmoz@vivaldi.net`)

---

## Pillar A — Metadata, Policy & 2026 AI Discovery

### Current Listing & Policy Audit (`en-US`)
- **Title (`26/30` chars):** `PressDeck: Button Remapper` — Clean `[Brand]: [Core Function]`, 26/30 utilization, policy-compliant; 4 unused chars (`Volume` or `Key` could sharpen search intent).
- **Short Description (`80/80` chars):** `Double-tap or hold volume buttons for flashlight and camera on supported phones.` — Full 80/80 utilization, instant concrete utility + hardware honesty!
- **Full Description (`3,875/4,000` chars):** Exceptional clarity and hardware-honest trust (*"PressDeck tests your phone first and only offers the presses that passed"*). Covers AccessibilityService disclosure (`isAccessibilityTool=false` posture per `google-play-2026-policy.md`), Quick Settings pause tile, Free vs Pro (`pressdeck_pro_lifetime`), and Motorola PTT / device-button routes (`1.9.14`). **Missing:** Mentions of **Android TV remote remapping** (`android.software.leanback` + TV screenshots exist in repo!) if active in production!
- **Release Notes (`1.9.14`):** Good specific feature notes, **but only 1 locale (`en-US`)** despite 8 Play listings.
- **Primary Category & Tags:** `MISSING_FROM_MCP` (*Play Console > Store settings*). Recommend **Tools**; tags: `Button Remapper`, `Shortcuts`, `Flashlight`, `Utilities`.

### 2026 AI Discovery & Localization / Website Parity
- **Perfect 8/8 Code↔Play Locale Parity** — zero unlocalized over-promises! (Expansion opportunity: localizing into `hi-IN`, `nl-NL`, `pl-PL`, `zh-CN`, `tr-TR`, `ar`, `id` on a **22.5% converting** app will multiply installs fast!)
- **Website Parity:** `consultant.quinnfavo.com/apps/pressdeck` matches platform & price (`Free + one-time Pro`), **EXCEPT `videoUrl` is `null`** despite Play having Shorts video `https://youtube.com/shorts/zLfAnYCistM`.

### Proposed Copy Upgrades (Proposal Only — Do Not Push)
- **Title (`29/30` chars):** `PressDeck: Volume Key Mapper` *(or keep `PressDeck: Button Remapper`, `26/30` chars — `"Button Remapper"` is the highest-volume category phrase; test `"Volume"` in Short Description first!)*
- **Short Description Variant A (`79/80` chars):** `Remap volume buttons: double-tap or hold for flashlight, camera, media. No ads.`
- **Short Description Variant B (`78/80` chars):** `Hardware volume button shortcuts for flashlight, camera & apps. Tested, 1x Pro`
- **AI-Discovery Full Description Opener + Bullets:**
  > **Turn your Android phone's volume buttons into reliable hardware shortcuts—double-tap or hold to toggle the flashlight, launch the camera, play/pause media, take a screenshot, or open any app—without root, ads, or subscriptions.**
  > - **Hardware-Tested First:** PressDeck tests your exact phone's physical buttons before enabling a shortcut so unsupported gestures never silently fail.
  > - **Clean Controls & Privacy:** Pause shortcuts anytime from the **Quick Settings Tile**; opt-in AccessibilityService never reads screen text, requires no account, and works 100% offline.
  > - **Free Core + One-Time Pro (`pressdeck_pro_lifetime`):** Essential volume shortcuts free forever; optional lifetime Pro adds next/previous media track skipping and expanded mappings.

---

## Pillar B — Visual Assets & Creative Audit

- **Live Play Assets (`en-US`):** Icon (`1`), Feature Graphic (`1`), Phone Screenshots (`8/8` — PASS), Demo Video (`https://youtube.com/shorts/zLfAnYCistM` — PASS). Tablet/TV uploaded on Play: `0` (even though TV & Foldable screenshots exist locally!).
- **CRITICAL LOCAL ASSET DEFECTS FLAGGED:**
  1. **`play-store/screenshots/en-US/phone/1790949808546-a1d73e3d-c662-45ae-a171-c5e2b47107d9.jpg` is `3072×5504` (`6,182.4 KB`)!** **EXCEEDS Google Play's `3840px` maximum side length** and uses a random timestamp filename! Resize to `1080×1920` (or `<=3840px`) and rename with canonical `01-..08-` prefix before any upload!
  2. **All 4 local Android TV screenshots (`play-store/screenshots/en-US/tv/01-welcome.png` .. `04-live-test-confirmed.png`, `1920×1080`) have `alpha=True`!** Flatten to 24-bit RGB PNG before uploading to Play!
  3. **Great news:** All **3 April 2027 foldable screenshots** (`outer-10x16`, `inner-4x3`, `inner-1x1`) are already captured locally with `alpha=False` (**PASS**)! `feature-graphic-1024x500.png` (`587.9 KB`, `alpha=False`) **PASS**.

---

## Pillar C — In-Code Marketing, Retention & Monetization Hooks

1. **In-App Review API (`ReviewManager`):** **PRESENT** — `app/src/main/kotlin/com/quazmoz/pressdeck/review/PhoneReviewCoordinator.kt:81`! Directly driving **4.50★** rating + fresh 5★ review!
2. **Onboarding & Time-to-Value:** Guided `QualificationScreen.kt` + `LiveTestScreen.kt` + `QuickSettingsTilePrompt.kt` — standout trust-first onboarding that explains the **22.54% conversion**!
3. **Platform Surfaces:** Quick Settings Tile (`ShortcutsPauseTileService.kt:26`) + Android TV (`leanback`) + Foldable adaptive layouts!
4. **Monetization & Store Labels:** Clean Play Billing one-time product (`pressdeck_pro_lifetime`), **zero ads / zero AdMob** (`"In-app purchases"` only), `restorePurchases()` wired (`MainActivity.kt:101`, `PlayBillingRepository.kt:87`).
5. **Retention & Re-engagement:** Note `13` uninstalls vs `19` installs — many Android phones restrict AccessibilityService when screen is off; continue surfacing OEM battery-optimization guidance clearly in `DiagnosticsScreen.kt`.
6. **Viral / Cross-Promo Loops:** Zero cross-promo link (`8067447984067693441`) in `SupportHubScreen.kt` — natural sibling pair with **`SoundLatch`** (phone audio), **`FlickDeck`** (watch gestures), **`MotionGuard`** (phone alarm), and **`WristCapture`**!
7. **Instrumentation:** Zero third-party analytics SDKs.

---

## Pillar D — Technical Quality Signals (Android Vitals & Bloat)

- **Android Vitals:** Below Reporting API threshold (`{}`); bulk crashes show **0 crashes, 1 ANR** (`2026-09-09`, zero since!).
- **Accessibility & Policy Hygiene (`google-play-2026-policy.md`):** Maintain `isAccessibilityTool=false` and prominent disclosure. Audit `ServiceHealth.kt:107`, `InputPipeline.kt:653`, `ActionDispatcher.kt:198` (`while (true)` / `while (isActive)`) to confirm zero CPU spin or wake lock drain when idle.
- **2027 Readiness & Bloat:** `targetSdk=36`, `isMinifyEnabled=true`, `isShrinkResources=true`, 0 native libs. `mipmap-xxxhdpi/ic_launcher_foreground.png` (`122.7 KB` of `268.6 KB`) convertible to vector/WebP.

---

## Pillar E — Growth Levers, Reviews & Experiment Plan

- **Reviews & Sentiment:** `1` fresh **5★ review** in 7d API! Overall rating: **4.50★** (`MISSING_FROM_MCP`: total `N`).
- **KPI Baseline:** `16` active devices | `17` 30d installs | **22.54% conversion** (`71` visitors -> `16` acq) | July 2026 CTR: `MISSING_FROM_MCP` | Rating: **4.50★**.
- **Store Listing Experiments (2):**
  1. **Short Description test:** Current vs Variant A (`Remap volume buttons: double-tap or hold for flashlight, camera, media. No ads.`).
  2. **Phone Screenshot 1 test:** Big visual hardware phone-edge callout ("2× Vol Down = Instant Flashlight") vs onboarding checklist.
- **Custom Store Listings (3):**
  1. **Flashlight / Torch Volume Button Shortcut** (`volume button flashlight android` — HUGE everyday search query!).
  2. **Motorola PTT / Rugged Phone Button Remapper** (`motorola ptt button remap`, `action button remapper android`) — already shipped in `1.9.14`!
  3. **Localized Expansion (`nl-NL`, `pl-PL`, `hi-IN`, `tr-TR`, `zh-CN`, `id`)** — localize strings + listings to scale a **22.5%-converting 4.5★** winner!
- **Editorial / Featuring Path:** **QUALIFIES NOW for Apps Innovation Corner** (**4.50★ ≥ 4.0★**, zero ads, Quick Settings Tile, Foldables, Shorts video, hardware-tested UX)! Fix the `3072×5504` local screenshot & TV alpha, push `1.10.0`, and nominate!
