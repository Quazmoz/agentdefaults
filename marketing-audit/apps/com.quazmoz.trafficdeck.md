# Marketing & Growth Audit — TrafficDeck (`com.quazmoz.trafficdeck`)

**Portfolio Role:** #39 Active App & Rare Power-User Per-App Network Router Missing Video & 1.0 Polish (1 active, 0% conv on 14 visitors)  
**Local Repo:** `/Users/quinnfavo/AndroidStudioProjects/TrafficDeck`  
**Play Track State:** `production:completed` (`0.1.8`, code `9`), `internal:completed` (`0.1.7`, `8`). 177 countries (`restOfWorld=true`). Pending review state: `MISSING_FROM_MCP`.  
**Website:** `https://consultant.quinnfavo.com/apps/trafficdeck` (`details.contactWebsite` matches; `contactEmail`: `quazmoz@vivaldi.net`)

---

## Pillar A — Metadata, Policy & 2026 AI Discovery

### Current Listing & Policy Audit (`en-US`)
- **Title (`28/30` chars):** `TrafficDeck: Network Planner` — **POSITIONING MISMATCH:** `"Network Planner"` sounds like a diagram/IP-subnet planning tool, NOT a live **Per-App Wi-Fi / Mobile Data Router & Firewall**! Look at `0.1.7` release notes: *"TrafficDeck now routes apps."* Renaming the subtitle to **`Per-App Router`** or **`Wi-Fi/Data Router`** will instantly unlock real Android search demand (`force app to use mobile data`, `per app wifi router`, `no-root firewall`)!
- **Short Description (`76/80` chars):** `Send each app over Wi-Fi, mobile data or Ethernet. Rules stay on your phone.` — **Much better than the title!** Clearly explains per-app routing + local privacy!
- **Full Description (`2,532/4,000` chars):** Exceptionally honest, clear VPN privacy disclosure (*"There is no TrafficDeck server, TrafficDeck doesn't decrypt your traffic"*, one-VPN Android limit), Prefer/Only/Block rules, metered controls, local LAN device behavior. **Missing upfront:** Explicit **Free vs one-time Pro (`trafficdeck_pro`)** boundary and **no-root / no-ads / no-account** callouts!
- **Release Notes (`0.1.8`):** **Only 1 locale (`en-US`)** despite 8 Play listings; version `0.1.8` reads alpha for a VPN-level networking tool (users demand maturity before granting Android VPN permission!).
- **Primary Category & Tags:** `MISSING_FROM_MCP` (*Play Console > Store settings*). Recommend **Tools**; tags: `Network`, `Firewall`, `Wi-Fi`, `Utilities`.

### 2026 AI Discovery & Localization / Website Parity
- **MASSIVE Localization Gap (20 Code Locales vs Only 8 Play Listings):** Code ships **20 locales** (`ar`, `cs`, `hi`, `in`, `nl`, `pl`, `pt-PT`, `sv`, `tr`, `uk`, `zh-CN`, `zh-TW` + 8 listed) — release notes even announce *"Dutch and European Portuguese are new"*, YET Play has **NO `nl-NL` or `pt-PT` listing**! **12 shipped languages lack Play metadata!**
- **Website Parity:** `consultant.quinnfavo.com/apps/trafficdeck` matches platform & price, `accountRequired` is `null` (set explicitly to `false`).

### Proposed Copy Upgrades (Proposal Only — Do Not Push)
- **Title (`29/30` chars — huge search-intent upgrade!):** `TrafficDeck: Per-App Router` *(or `TrafficDeck: Wi-Fi & 5G Rules`, `29/30` chars — fixes the misleading `"Network Planner"` subtitle!)*
- **Short Description Variant A (`79/80` chars):** `Force any app onto Wi-Fi, 5G/mobile data, or Ethernet—no root, local VPN, 1x.`
- **Short Description Variant B (`78/80` chars):** `Per-app Wi-Fi, mobile data & Ethernet routing rules on Android. Local, no ads.`
- **AI-Discovery Full Description Opener + Bullets:**
  > **Route individual Android apps over Wi-Fi, mobile data (4G/5G), or Ethernet—or block metered data per app—without root, remote VPN servers, ads, or subscriptions.** Ideal for dashcams, local IoT/drone Wi-Fi networks (keeping messaging apps on 5G!), travel SIMs, and metered hotspots.
  > - **Per-App Prefer / Only / Block Rules:** Bind specific apps to Wi-Fi, cellular, or Ethernet with backup fallbacks and metered-connection limits.
  > - **100% Local On-Device Routing:** Uses Android's local VPN interface with zero remote servers, zero traffic decryption, and zero telemetry (note: Android permits one active VPN at a time).
  > - **Free Core + One-Time Pro (`trafficdeck_pro`):** Zero subscriptions, zero accounts.

---

## Pillar B — Visual Assets & Creative Audit

- **Live Play Assets (`en-US`):** Icon (`1`), Feature Graphic (`1`), Phone Screenshots (`4/8` — meets minimum; note **8 clean local phone screenshots exist**, upload all 6–8!), **10-inch Tablet Screenshots (`4`) — GREAT!**, **Demo Video: MISSING (`""`)!**
- **Local Asset Excellence:** All `18` local assets (Phone, 10" Tablet, AND all **3 April 2027 foldable screenshots**: `outer-10x16`, `inner-4x3`, `inner-1x1`) have `alpha=False` (**PASS**)!
- **Recommended 30s YouTube Shorts Demo:** *"Connected to a dashcam / drone / printer Wi-Fi with no internet? Keep Spotify & Maps on 5G with TrafficDeck"* — instant killer real-world use case!

---

## Pillar C — In-Code Marketing, Retention & Monetization Hooks

1. **In-App Review API (`ReviewManager`):** **MISSING IN CODE!** `app/build.gradle.kts` includes `review`, yet zero Kotlin files invoke `ReviewManagerFactory`! Prompt gently after 3 successful routing sessions!
2. **Onboarding & Time-to-Value:** Has `Onboarding.kt` + explicit pre-VPN privacy explanation (`0.1.7` notes).
3. **Platform Surfaces:** Phone + Tablet + Foldables. Adding a **Quick Settings Tile** ("Toggle TrafficDeck Routing") would be a massive power-user retention hook!
4. **Monetization & Store Labels:** Clean Play Billing one-time product (`trafficdeck_pro`), **zero ads** (`"In-app purchases"` only), `queryPurchasesAsync` restore (`ProBilling.kt:232`).
5. **Viral / Cross-Promo Loops:** Zero cross-promo link (`8067447984067693441`) — perfect power-user companion to **`WebHookDeck`**, **`PressDeck`**, and **`FetchAhead`**!
6. **Instrumentation:** Zero third-party analytics SDKs (essential trust signal for a local VPN router!).

---

## Pillar D — Technical Quality Signals (Android Vitals & Bloat)

- **Android Vitals:** Below Reporting API threshold (`{}`); zero crashes/ANRs (**clean!**).
- **2026–2027 Policy, NDK & Battery Watch:**
  - `RoutingService.kt:427` uses `FOREGROUND_SERVICE_TYPE_SYSTEM_EXEMPTED` + `BoundedTunIngressMonitor.kt:297` / `ForwardingCandidateEvaluation.kt:689` / `FlowOrchestration.kt:254` (`while (true)` / `while (isActive)`) — verify VPN service policy justification in Play Console AND confirm idle tunnel loops block on `poll()`/`select()` with zero busy-wait battery drain (March 2026 wake-lock threshold!).
  - `app/build.gradle.kts` references `ndk` — verify any compiled/transitive `.so` libraries are **16 KB page-size compliant**!
  - `targetSdk=36`, `isMinifyEnabled=true`, `isShrinkResources=true`. Drawables: `439.5 KB`.

---

## Pillar E — Growth Levers, Reviews & Experiment Plan

- **Reviews & Sentiment:** `0` reviews in 7d API; `<5` ratings (`MISSING_FROM_MCP`).
- **KPI Baseline:** `1` active device | `3` 30d installs | **0.0% conversion** (`14` visitors -> `0` acq — hurt by `"Network Planner"` title + `0.1.8` version + no video!) | Rating: `<5`.
- **Store Listing Experiments (2):**
  1. **Short Description test:** Current vs Variant A (`Force any app onto Wi-Fi, 5G/mobile data, or Ethernet—no root, local VPN, 1x.`).
  2. **Phone Screenshot 1 test:** Real-world visual rule table (*Dashcam App → Wi-Fi Only | Maps & WhatsApp → 5G Mobile Data*) instead of `01-onboarding.png`!
- **Custom Store Listings (3):**
  1. **Dashcam / Drone / Local IoT Wi-Fi + 5G Split** (`use mobile data while on wifi android`, `bind app to wifi no root`) — HUGE real-world Android pain point!
  2. **No-Root Per-App Data Blocker / Firewall** (`block app mobile data android`, `per app wifi only`).
  3. **12 Unlocalized Code Markets** (`nl-NL`, `pt-PT`, `zh-CN`, `zh-TW`, `pl-PL`, `sv-SE`, `tr-TR`, `cs-CZ`, `hi-IN`, `ar`, `id`, `uk`).
- **Editorial / Featuring Path:** **High-upside power-user niche** (like `NetGuard`!). Retitle from `"Network Planner"` → **`Per-App Router`**, ship `1.0.0`, record a 30s dashcam+5G Shorts demo, upload remaining local phone screenshots (`4 → 8`), and post to `r/Android`, `r/homelab`, and `r/selfhosted`!
