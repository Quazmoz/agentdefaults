# Mobile Release and Monetization Automation Quickstart

## Purpose

Set up and use agent-driven automation for Google Play, RevenueCat, and AdMob: uploading builds to internal testing, promoting releases, configuring monetization, and creating ad inventory.

## Canonical Stack

```text
agents/mobile-release-automation-engineer.md
skills/mobile-release-automation-orchestration.md
skills/android-portfolio-release-orchestration.md
skills/google-play-release-automation.md
skills/revenuecat-monetization-automation.md
skills/admob-inventory-automation.md
prompts/implementation/mobile-release-automation-task.md
prompts/implementation/android-portfolio-release-orchestration.md
schemas/mobile-release-automation-task.schema.json
examples/mobile-release-automation-task.yaml
docs/mobile-release-automation-acceptance-tests.md
tools/mobile-release-automation/
.github/agents/mobile-release-automation-engineer.agent.md
```

## Read This First: The Platforms Are Not Equal

| Platform | Authentication | Creation via API | First-party agent tooling |
|---|---|---|---|
| Google Play | GCP service account | Yes | None |
| RevenueCat | Browser OAuth through the official `rc` CLI | Yes | Official CLI and MCP |
| AdMob | OAuth user credentials only | Gated per account by Google | None |

RevenueCat secret API keys are project-specific and are not the bootstrap mechanism for MRA. MRA uses the official RevenueCat CLI browser OAuth session for account-level project discovery and creation, then continues using that OAuth session for project configuration.

Planning AdMob automation before probing access is the most common way this work goes wrong. Google documents that AdMob requires an authenticated user and supports no service-account authorization; creation methods remain limited access and may return 403 unless Google has enabled the account.

## Authoritative References

```text
https://developers.google.com/android-publisher/api-ref/rest/v3
https://developers.google.com/admob/api/reference/rest
https://developers.google.com/admob/api/v1/how-tos/authorizing
https://www.revenuecat.com/docs/api-v2
https://www.revenuecat.com/docs/tools/mcp
https://www.revenuecat.com/docs/tools/cli
```

## Fast Start

### 1. Install the toolkit

```bash
cd tools/mobile-release-automation
python3 -m venv .venv
.venv/bin/pip install -e ".[mcp]"
```

Install the official RevenueCat CLI on macOS:

```bash
brew install RevenueCat/tap/rc
```

### 2. Provision credentials and OAuth

Follow `tools/mobile-release-automation/SECURITY.md` and `INSTALL.md`.

Static Google credentials are resolved through Bitwarden Secrets Manager. The Bitwarden machine-account token remains in macOS Keychain. RevenueCat API authentication is different: the official RevenueCat CLI owns its browser OAuth session and token refresh.

Authenticate RevenueCat once:

```bash
rc auth login
rc auth status --scopes --json
```

Use browser OAuth. If `rc auth status --json` reports `method: api_key`, log out and authenticate again with OAuth:

```bash
rc auth logout
rc auth login
```

MRA intentionally removes `RC_API_KEY` and `REVENUECAT_V2_SECRET_KEY` from RevenueCat child processes so a stale project-scoped key cannot silently override OAuth.

The Google service account RevenueCat needs for Play purchase validation remains a separate credential and should still be bound through Bitwarden:

```bash
mra-agent auth bind-revenuecat-play --secret-id YOUR_REVENUECAT_PLAY_SERVICE_ACCOUNT_UUID
```

For AdMob:

```text
Desktop OAuth client JSON -> Bitwarden Secrets Manager
OAuth refresh token       -> OS credential store / macOS Keychain
access tokens              -> memory only
```

Bind the AdMob Desktop OAuth client UUID and perform browser consent once:

```bash
mra-agent auth bind-admob --secret-id YOUR_BITWARDEN_SECRET_UUID
mra admob login
```

### 3. Configure Android release signing when local agents build Play AABs

This is a one-time operator action, not an agent prompt:

```bash
mra-agent signing configure \
  --name play-upload \
  --keystore /path/to/upload-key.jks \
  --alias my-key-alias
mra-agent signing status --name play-upload
```

The passwords are entered with hidden local prompts and stored in macOS
Keychain. MRA does not import Android Studio Password Safe entries.

After this setup, an MCP-connected local agent can call:

```text
android_signing_status(identity="play-upload")
android_build_signed_bundles(
  repo_path="/absolute/path/to/repo",
  modules=["app"],
  identity="play-upload"
)
```

The build helper accepts only a clean Git worktree, creates release AABs through
the repository Gradle wrapper with Android Studio-compatible injected signing,
verifies the signer certificate, and returns no passwords.

### 4. Confirm what works

```bash
mra-agent doctor
mra admob probe
mra admob apps
mra admob adunits
```

A healthy RevenueCat entry from `mra-agent doctor` reports the source as `official-revenuecat-cli-oauth`. No RevenueCat `sk_...` key or Bitwarden RevenueCat API-key binding is required.

Record the AdMob probe result. It determines whether the monetization scope is accepted. App/ad-unit creation is separately gated by Google and can still return 403 even after the probe succeeds.

### 5. Register the local MCP server

```bash
claude mcp add mobile-release-automation -- \
  /absolute/path/to/tools/mobile-release-automation/.venv/bin/mra-agent-mcp
```

The local MCP server is risk-gated, not read-only. It can inspect state and perform contained automation directly. High-risk MCP actions use a native local approval dialog.

If the current user prompt already explicitly authorizes the exact high-risk
mutation, do not invoke the MCP path just to ask the same question again. Use
the operator CLI with `--yes` for the prompt's exact approved scope. Any scope
expansion still requires new authorization.

### 6. Create a profile

A brand-new app profile needs only the identifiers you already know. It does not need a RevenueCat project ID or RevenueCat secret key. Operators can use the CLI:

```bash
mra profile set --slug myapp \
  --package-name com.example.myapp
```

Agents connected to the risk-gated local MCP can create the same package-only profile without shell access:

```text
profile_create(profile="myapp", package_name="com.example.myapp")
```

Do not edit `~/.config/mobile-release-automation/profiles.json` directly. Profile creation is a contained local mutation and refuses to overwrite an existing slug.

The RevenueCat MCP tools can list every project visible to the authenticated OAuth account, create a missing project, then reconcile the returned project/app IDs with `profile_update_identifiers`.

If you maintain multiple official RevenueCat CLI profiles, select one for MRA before starting the MCP server:

```bash
export MRA_REVENUECAT_CLI_PROFILE=<revenuecat-cli-profile>
```

Agents should read profile identifiers with `profile_get` and reconcile verified non-secret IDs with `profile_update_identifiers`. Do not edit `~/.config/mobile-release-automation/profiles.json` directly.

The legacy commands `mra-agent profile bind-revenuecat` and `mra-agent auth bind-revenuecat-bootstrap` remain only as migration-safe deprecated no-ops. Do not use them for new setups.

### 7. Read Play listings safely

For translation/localization assessment, the operator CLI exposes read-only listing commands:

```bash
mra play listings --profile myapp
mra play listing --profile myapp --language en-US
```

For an exact listing change already authorized by the current user prompt, use
the drift-protected operator path rather than the high-risk MCP tool:

```bash
mra --yes play listing-update \
  --profile myapp \
  --language en-US \
  --expected-current /tmp/en-US-before.json \
  --body /tmp/en-US-after.json
```

The command aborts on live drift and performs immediate read-back verification.
For agent review, use `skills/google-play-listing-localization-review.md` plus
`prompts/review/google-play-listing-localization-audit.md`.

#### Create an absent locale without an app release

The existing `listing-update` command is for already-present translations.
For a missing locale, first verify live production features, native-language
copy and the absence of that locale, then validate an approved complete JSON
file. MRA checks absence inside the same Play edit as the create operation:

```bash
shasum -a 256 /tmp/es-ES.json
mra play listing-create --profile myapp --language es-ES \
  --body /tmp/es-ES.json --sha256 <file-sha256> --dry-run
# Only after exact app/locale/file-hash approval:
mra --yes play listing-create --profile myapp --language es-ES \
  --body /tmp/es-ES.json --sha256 <approved-sha256>
```

Do not retry blindly after timeouts or commit conflicts. Read the locale
back, and verify public visibility separately in Play Console. Listing
translation is not the same as translating the in-app UI.

For a **read-only portfolio growth pass**, run
`prompts/review/google-play-no-build-portfolio-audit.md` with Codex.
It separates published apps from unreleased candidates, checks locale
coverage and pricing eligibility, and drafts explicit approval packets.
It does not automatically publish or apply price plans.

### 8. Portfolio-wide local release runs

For many local Android/Wear repositories, load `skills/android-portfolio-release-orchestration.md` and use `prompts/implementation/android-portfolio-release-orchestration.md`.

That workflow:

- discovers in-scope local checkouts;
- blocks dirty/diverged repositories instead of overwriting work;
- inspects each repository's actual Gradle tasks;
- uses the Keychain-backed signing broker for final signed release AABs;
- records Git SHA, applicationId, versionCode/versionName, AAB path, SHA-256 and signer fingerprint;
- uploads only qualified exact candidates to Internal Testing through MRA;
- reads the track back after upload;
- keeps production promotion as a separate approval-gated phase.

### 9. Give the agent a task

Fill in `prompts/implementation/mobile-release-automation-task.md`, or write a task document against `schemas/mobile-release-automation-task.schema.json`. `examples/mobile-release-automation-task.yaml` is a worked example.

Before mutation-heavy work, the agent should call the MCP `approval_policy` tool so it can explain which actions are automatic and which will require local approval.

For a brand-new RevenueCat app, list projects first through OAuth so an existing project is not duplicated. After project creation, immediately reconcile the returned project ID into the MRA profile.

For an existing RevenueCat project, read the complete offering/package/product and entitlement/product graph first:

```text
rc_inspect_wiring(profile="myapp")
```

Targeted read tools are also available:

```text
rc_list_projects
rc_list_packages
rc_list_package_products
rc_list_entitlement_products
```

Only invoke high-risk attachment tools when read-back proves a relationship is missing. After an approved mutation, call `rc_inspect_wiring` again and verify the relationship exists.

## Use It For

- Uploading an app bundle to internal testing
- Promoting a qualified build to a wider track
- Setting up a new app across Google Play, RevenueCat, and AdMob where APIs permit it
- Creating a brand-new RevenueCat project through account-level OAuth without first creating a project-specific API key
- Creating and reconciling RevenueCat products, entitlements, offerings, packages, and their relationships
- Creating AdMob apps and ad units where the account permits it
- Diagnosing why a release, product, entitlement, package, or ad unit did not appear
- Measuring how current each official Play reporting surface is, and which Play datasets
  have no public API at all, with `play_reporting_freshness` / `mra play freshness`
- Reconciling verified cross-platform identifiers into the MRA profile
- Deciding whether a given platform task can be automated at all

## Do Not Use It For

- Android or Wear OS application code and build correctness, which belongs to `agents/android-wearos-release-engineer.md`
- Store listing growth, ASO, and conversion, which belongs to `agents/google-play-growth-optimizer-agent.md`
- CI/CD pipeline design, which belongs to `agents/principal-devops-engineer.md` or `agents/github-actions-engineer.md`
- Release supply-chain security review, which belongs to `agents/devsecops-security-engineer.md`

## Permission Model

```text
observe      read tracks, products, inventory, RevenueCat wiring; dry-run a Play edit
contained    build signed local Android release AABs; publish to internal testing;
             create individual RevenueCat or AdMob objects; reconcile verified
             non-secret local profile identifiers
high         non-internal Play releases/promotions; current-offering changes;
             live entitlement/package wiring; backing-store creation; future
             destructive, financial, or broad multi-app mutations
```

Contained actions may execute through MCP. High-risk MCP actions fail closed unless the local operator approves the exact action in the native macOS approval dialog. The AI cannot self-authorize by setting a confirmation boolean.

A precise current user prompt can preauthorize named high-risk actions. For that
case, agents should use the operator CLI and `--yes` for those exact actions,
avoiding a duplicate popup. The prompt must name the target/scope; `--yes`
must never be generalized beyond it.

## Dedicated Foldable Screenshot Uploads

The public Android Publisher API has no dedicated foldable screenshot backend.
Call `play_image_capabilities` or inspect `doctor.google_play_images` for
documented support. Do not send foldable images to MRA. Stage reviewed native
assets using [android-foldable-capture](../../tools/android-foldable-capture/README.md),
then use authorized browser automation through the official Google Play Console
UI for that section only. Confirm exact app, locale, section, ordered files and
authority; save only approved changes and revisit the UI to verify the saved
set. Hand off manually if browser access, files, identity or authorization
is unavailable. Saved changes are not necessarily published. Never use private
endpoints, cookie replay or approval/review bypasses.

## What Is Not Automatable

State these plainly rather than working around them:

- Creating a brand-new app in Play Console, plus content rating, Data Safety, and target audience declarations. The Play Developer API cannot do this.
- AdMob app and ad unit creation on an account Google has not allowlisted.
- RevenueCat dashboard-only ad monetization settings that are not exposed by supported APIs, such as rewarded entitlement-duration configuration where no supported API is available.
- Reading Play installs, uninstalls, acquisitions, store-listing performance, purchases, refunds, or subscriptions from an API. The Play Developer Reporting API publishes Android vitals metric sets only; those datasets exist solely as monthly CSV/ZIP exports in the developer's Play bulk-report Cloud Storage bucket, whose id no public API exposes.
- Reading what the Play Console UI currently shows. Any "the API is fresher than Console" claim needs a Console cutoff the operator supplies.

Browser automation is not an approved workaround for the above operations. The narrow foldable screenshot exception is described separately; it never bypasses an account or review gate.

## Verification Baseline

Before claiming a result, read it back from the platform:

```bash
mra play tracks --profile myapp
mra play freshness --profile myapp
mra rc products --profile myapp
mra admob adunits
```

For RevenueCat relationship changes, MCP read-back is mandatory:

```text
rc_inspect_wiring(profile="myapp")
```

An HTTP 2xx response means the request was accepted. It is not proof the intended state was achieved.

## Validation of This Stack

```bash
python3 scripts/validate-agentdefaults.py
python3 scripts/validate-mobile-release-automation-stack.py
```

Toolkit tests are fully offline:

```bash
cd tools/mobile-release-automation
.venv/bin/python -m unittest discover -s tests -t .
```

## Expected Delivery

```text
STATUS
MODE
DISCOVERED
CAPABILITY
PLAN
IMPLEMENTED
VERIFIED
UNVERIFIED
IDENTIFIERS
RISKS
HANDOFF
USER ACTION
```

`CAPABILITY` states what this account can and cannot automate, with evidence. `IDENTIFIERS` lists every generated ID, flagging any AdMob ad unit ID that must reach source control before the next build.


## Localized Play pricing rollout

For regional one-time-product pricing, load [`skills/google-play-localized-pricing.md`](../../skills/google-play-localized-pricing.md) and use [`prompts/implementation/google-play-localized-pricing-rollout.md`](../../prompts/implementation/google-play-localized-pricing-rollout.md).

The reusable workflow is deliberately two-phase:

1. **PLAN_ONLY** — read live Play state, audit price-display readiness, generate independent persisted plans, present exact differences, then stop.
2. **APPLY_APPROVED** — only after the operator names exact app + `plan_id` pairs, apply those plans through the native human gate and verify authoritative Play read-back.

Do not guess package/product/purchase-option identifiers. Do not hardcode regional prices into app source. A stale plan or a materially misleading app-side price display returns the app to a blocked/planning state rather than broadening mutation authority.
