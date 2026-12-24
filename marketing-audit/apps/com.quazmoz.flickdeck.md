# Marketing & Growth Audit — FlickDeck (`com.quazmoz.flickdeck`)

**Portfolio Role:** #13 Active App & **5.00★ Star Candidate** Missing Its Highest-Leverage Asset (Demo Video!) (66 active devices, 12.93% conv)  
**Local Repo:** `/Users/quinnfavo/AndroidStudioProjects/FlickDeck`  
**Play Track State:** `production` (`0.4.3`, `10016`) & `wear:production` (`0.4.3`, `20015`). Country availability: **172 countries** (`restOfWorld=None` — 5 fewer countries than sibling apps!). Pending review state: `MISSING_FROM_MCP`.  
**Website:** `https://consultant.quinnfavo.com/apps/flickdeck` (`details.contactWebsite` matches; `contactEmail`: `quazmoz@vivaldi.net`)

---

## Pillar A — Metadata, Policy & 2026 AI Discovery

### Current Listing & Policy Audit (`en-US`)
- **Title (`28/30` chars):** `FlickDeck: Gesture Shortcuts` — Clean `[Brand]: [Core Function]`, 28/30 utilization, policy-compliant.
- **Short Description (`77/80` chars):** `Trigger webhooks and Home Assistant actions with deliberate Wear OS gestures.` — Strong, specific, names **Home Assistant** + **Wear OS gestures** directly!
- **Full Description (`3,274/4,000` chars):** Clear, thorough, battery-honest (*"Gesture listening starts only when you arm it"*), structured headings (`HOW FLICKDECK WORKS`, `SUPPORTED WRIST GESTURES`, `AUTOMATION FEATURES`). Verify Free vs one-time Pro (`flickdeck_pro_lifetime`) split is concise and scannable in the upper half.
- **Release Notes (`0.4.3`, localized in all 8 Play locales):** Clear, user-facing, reminds users to update both phone and watch.
- **Primary Category & Tags:** `MISSING_FROM_MCP` (*Play Console > Store settings*). Recommend **Tools**; tags: `Automation`, `Smart Home`, `Wear OS`, `Gestures`.

### 2026 AI Discovery & Localization / Website Parity
- **Localization Gap:** Code ships **13 locales** (`values-ar`, `values-hi`, `values-nl`, `values-pt-rPT`, `values-zh-rCN` shipped in code!), while Play only lists **8** locales — **5 shipped languages (`ar`, `hi-IN`, `nl-NL`, `pt-PT`, `zh-CN`) lack Play metadata!**
- **Country Availability Gap:** Live in `172` countries (`restOfWorld=None`) vs `177` (`restOfWorld=true`) on `WebHookDeck`/`WristBridge` — review country list in Play Console!
- **Website Parity:** `consultant.quinnfavo.com/apps/flickdeck` aligns cleanly on platform, price, Tile/Complication, and no-account stance.

### Proposed Copy Upgrades (Proposal Only — Do Not Push)
- **Title (`28/30` chars — keep current):** `FlickDeck: Gesture Shortcuts` (or `FlickDeck: Watch Gesture Deck`, `29/30` chars).
- **Short Description Variant A (`79/80` chars):** `Flick or twist your Wear OS watch to fire Home Assistant & webhook automations.`
- **Short Description Variant B (`78/80` chars):** `Hands-free Wear OS wrist gestures for Home Assistant, n8n & webhooks. No subs.`
- **AI-Discovery Full Description Opener + Bullets:**
  > **Trigger Home Assistant scenes, n8n workflows, or custom HTTP webhooks with a deliberate wrist flick or double twist on your Wear OS watch—without draining battery all day.** Arm a short session from the **Wear OS Tile** or **Watch Face Complication**, flick your wrist, and disarm automatically when done.
  > - **3 Deliberate Gestures:** Double twist, flick up, and flick down with built-in calibration, cooldown guards, and haptic confirmation.
  > - **Smart Home & Homelab Ready:** Configure profiles (home, desk, presentation, workout) on Android, sync to Wear OS, and run generic HTTP or Home Assistant webhooks—no cloud account or ads.
  > - **Fair One-Time Pro (`flickdeck_pro_lifetime`):** Free starter workflow + optional lifetime Pro unlock, zero subscriptions.

---

## Pillar B — Visual Assets & Creative Audit

- **Live Play Assets (`en-US`):** Icon (`1`), Feature Graphic (`1`), Phone Screenshots (`5/8` — PASS), Wear Screenshots (`5/8` — PASS), **Demo Video: MISSING (`""`)!!**
- **#1 Creative Priority — Record a 30s YouTube Shorts Demo!** Gesture control is **impossible to appreciate from static screenshots**. Film a 30-second over-the-shoulder clip: tap Wear Tile to arm → double-twist wrist → smart lamp / Home Assistant scene / presentation slide switches immediately → disarm. Publish as public/unlisted non-monetized Shorts video and attach to Play + `consultant.quinnfavo.com`!
- **Local Asset Checks:** All `52` local assets have `alpha=False` (**PASS**). Plan 3 foldable phone screenshots before April 2027.

---

## Pillar C — In-Code Marketing, Retention & Monetization Hooks

1. **In-App Review API (`ReviewManager`):** **PRESENT** — `mobile/src/main/java/com/quazmoz/flickdeck/mobile/review/PhoneReviewCoordinator.kt:75`. Contributing to **5.00★** rating!
2. **Onboarding & Time-to-Value:** Includes `CalibrationScreen.kt` + gesture practice (`0.4.3` release notes). `wear_standalone=false` (expected for HTTP/Home Assistant URL configuration).
3. **Wear OS Surface Visibility:** Full Wear triad — `FlickDeckTileService`, `FlickDeckComplicationService`, and `OngoingActivity` (`GestureSessionService.kt:494`)!
4. **Monetization & Store Labels:** Clean one-time Play Billing (`flickdeck_pro_lifetime`), **zero ads / zero AdMob** (`"In-app purchases"` only — cleaner trust badge than `WebHookDeck`!), `queryPurchasesAsync` restore (`FlickDeckBillingManager.kt:254`).
5. **Retention & Re-engagement:** Profiles + Tile + Complication + OngoingActivity. Note 30d uninstall ratio (`38` uninstalls vs `54` installs) suggests some users expect always-on gestures without arming — highlight the battery-saving "arm session" model clearly in Screenshot 1 & onboarding!
6. **Viral / Cross-Promo Loops:** Zero cross-promo link (`8067447984067693441`) — perfect sibling pair with **`WebHookDeck`** (tap webhooks) and **`PressDeck`** (phone hardware button shortcuts)!
7. **Instrumentation:** Zero third-party analytics SDKs.

---

## Pillar D — Technical Quality Signals (Android Vitals & Bloat)

- **Android Vitals:** Below Reporting API volume threshold (`{}`); zero bulk crashes/ANRs logged (**clean!**).
- **Battery & Wake Lock Risks (March 2026 Penalty Audit):**
  1. `GestureSessionService.kt:385-386` acquires `PowerManager.PARTIAL_WAKE_LOCK` + `FOREGROUND_SERVICE_SPECIAL_USE` while armed — verify strict auto-expiry timeout so a forgotten armed session can never push partial wake locks over the **5% session threshold**!
  2. **`FlickDeckComplicationService` sets `UPDATE_PERIOD_SECONDS=300` (every 5 minutes!)** in `wear/src/main/AndroidManifest.xml`! Because armed/disarmed status changes only on explicit events, change `UPDATE_PERIOD_SECONDS` to `0` and push updates via `ComplicationDataSourceUpdateRequester` to eliminate 288 unnecessary watch wakeups/day!
  3. `WatchActivationStatusPublisher.kt:121,124` and `FlickDeckWearApp.kt:664` have `while (true)` loops — confirm proper suspension/cancellation.
- **2027 Readiness & Bloat:** `compileSdk=37`, `targetSdk=36`, `isMinifyEnabled=true`, `isShrinkResources=true`, 0 native libs. Drawables total `1,017.7 KB` (`mipmap-xxxhdpi/ic_launcher_foreground.png` is `124 KB` in both `:mobile` and `:wear` — convertible to vector/WebP).

---

## Pillar E — Growth Levers, Reviews & Experiment Plan

- **Reviews & Sentiment:** `0` reviews in 7d API; historical `N` `MISSING_FROM_MCP`. Rating: **5.00★**!
- **KPI Baseline:** `66` active devices | `50` 30d installs | **12.93% conversion** (`147` visitors -> `19` acq) | July 2026 CTR: `MISSING_FROM_MCP` | Rating: **5.00★**.
- **Store Listing Experiments (2):**
  1. **Short Description test:** Current vs Variant A (`Flick or twist your Wear OS watch to fire Home Assistant & webhook automations.`).
  2. **Feature Graphic / Video Thumbnail test:** Dynamic wrist-flick motion graphic + smart-home bulb icon vs static UI card.
- **Custom Store Listings (2):**
  1. **Home Assistant Gesture Control** (`home assistant wear os gesture`, `smart home wrist flick`).
  2. **Hands-Free Presentation / Desk Remote** (`wear os presentation gesture`, `wrist twist webhook`) + publish 5 unlocalized code languages (`ar`, `hi-IN`, `nl-NL`, `pt-PT`, `zh-CN`).
- **Editorial / Featuring Path:** **STRONG Apps Innovation Corner candidate** (`5.00★ ≥ 4.0★`, genuinely novel wrist-gesture hardware interaction, zero ads, Phone+Wear+Tile+Complication+OngoingActivity) — **attach the 30s gesture demo video first**, fix `UPDATE_PERIOD_SECONDS=300 → 0`, then nominate!
