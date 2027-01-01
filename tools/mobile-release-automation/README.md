# Mobile Release Automation Toolkit

## Purpose

Mobile Release Automation (MRA) gives operators and coding agents a safe,
auditable way to automate Android release signing plus repetitive Google Play,
RevenueCat, and AdMob work without placing signing or vendor credentials in Git,
prompts, model context, or normal command output.

Every vendor operation uses a documented public API or an official vendor CLI.
MRA does not scrape vendor consoles or rely on private browser endpoints.

For the cross-platform desired-state workflow, start with
[`AUTOMATION.md`](AUTOMATION.md) and
[`desired-state.example.json`](desired-state.example.json).

**Video walkthrough:** [I Connected AI to Google Play Console Using MCP](https://www.youtube.com/watch?v=L4ACSLSWfvQ)
gives a short overview of what MRA does and how an agent uses it.

## At a glance

| | |
|---|---|
| What you get | An operator CLI (`mra`) and a local MCP server (`mra-agent-mcp`) that let Claude Code, Codex, or another MCP client read and change Google Play, RevenueCat, and AdMob state, with approval gates on risky writes |
| OS | macOS is the supported platform. Credential storage uses Keychain, and high-risk MCP writes need a native macOS approval dialog. Elsewhere, reads can work with `BWS_ACCESS_TOKEN` injected, but high-risk MCP writes are denied |
| Runtime | Python 3.10 or newer |
| External tools | Bitwarden Secrets Manager CLI (`bws`); RevenueCat CLI (`rc`) if you use RevenueCat |
| Accounts | A Google Play developer account and a Google Cloud project for the service account; RevenueCat and AdMob are optional |
| Setup docs | [INSTALL.md](INSTALL.md) (install and first-time credentials), [quickstart](../../docs/quickstarts/mobile-release-automation.md) (end-to-end tasks), [SECURITY.md](SECURITY.md) (trust boundary) |

MRA is an independent project. It is not affiliated with or endorsed by Google,
RevenueCat, or Bitwarden. It can publish releases and change live store and
monetization settings, so start with reads and dry-runs on an internal track.

## Which MRA command should I use?

MRA is **optional executable tooling**, not just an agent prompt. Use it only after installation and local authentication.

| Entry point | Who uses it | Typical use |
|---|---|---|
| `mra-agent` | Local operator or constrained agent | Credential readiness, binding Bitwarden UUID references, local signing setup/status/build |
| `mra` | Trusted **operator CLI** | App profiles, Play/AdMob operations, dry-runs, deliberate writes with exact `--yes` authorization |
| `mra-mcp` / `mra-agent-mcp` | MCP-capable AI client | Supported **risk-gated** local MCP server; reads/planning, contained writes, native approval for high-risk changes |
| `python -m mra.mcp_server` | Legacy compatibility only | **Do not use for new clients**; real mutations still require separate native approval |

### First successful run (macOS)

1. [Install/update MRA](INSTALL.md) in `tools/mobile-release-automation/.venv` and activate that environment or use the full `.venv/bin/` executable path. Install the official Bitwarden Secrets Manager `bws` CLI separately.
2. Set up [credential bindings](#secret-architecture) **locally**: Bitwarden machine account in Keychain, Google Play publisher credential by UUID, separate RevenueCat Play validation credential by UUID, official RevenueCat CLI **browser OAuth**, and optional AdMob desktop OAuth.
3. Diagnose before any mutations:

   ```bash
   # From tools/mobile-release-automation after activating .venv:
   mra-agent doctor
   mra --help
   mra-agent signing status --name play-upload
   ```

   Signing is optional; its status can report not configured until you set it up. Other checks may fail until their credentials have been provisioned.
4. Create a non-secret app profile and inspect current state:

   ```bash
   mra profile set --slug myapp --package-name com.example.myapp
   mra play listings --profile myapp
   ```

5. Connect your AI client to the **supported** risk-gated MCP server, then have it call `approval_policy`, `profile_get`, and the appropriate vendor read tools before proposing changes. For Claude Code, substitute the **absolute path** to your checkout:

   ```bash
   claude mcp add mobile-release-automation -- \
     /absolute/path/to/agentdefaults/tools/mobile-release-automation/.venv/bin/mra-agent-mcp
   ```

   Agent tool call example (not a shell command):

   ```text
   approval_policy()
   profile_get(profile="myapp")
   play_list_tracks(profile="myapp")
   ```

   For declarative changes, follow [`AUTOMATION.md`](AUTOMATION.md) and supply secret-free desired state to `mra_plan` → review → `mra_apply` → `mra_verify`. For end-to-end tasks, see the [mobile automation quickstart](../../docs/quickstarts/mobile-release-automation.md).

**Authorization:** reads, dry-runs, and some contained MCP changes can run directly; high-risk MCP writes require native local operator approval. The operator CLI's `--yes` is **not** a general-purpose agent bypass: use it only for the specific action and target the user explicitly authorized. Do not put plaintext credentials in MCP arguments, task prompts, Git, Gradle source, or logs. [Security model and shell-access limitation](SECURITY.md): MCP redaction does not isolate credentials from an agent with unrestricted same-user macOS shell/Keychain access.

## Platform model

| Platform | Authentication | Automation status |
|---|---|---|
| Android release signing | macOS Keychain + local JKS/upload key | Clean-worktree release AAB builds can use Android Studio-compatible injected signing properties without exposing passwords to the agent. |
| Google Play | Google Cloud service account | Releases, tracks, products, listings, documented API image types, tester groups, reviews/replies, country availability, and deobfuscation artifacts are API-driven. Dedicated foldable screenshots remain Console-only. |
| RevenueCat | Browser OAuth through the official RevenueCat CLI | Projects, apps, products, entitlements, offerings, packages, product wiring, and webhook integrations are automatable across projects authorized to the RevenueCat account. |
| AdMob | OAuth user credentials | Inventory and reporting are broadly automatable. App/ad-unit and mediation writes exist in the public API but are limited-access per AdMob account. |

AdMob service accounts do not work. A monetization OAuth scope also does not
bypass Google's account-level limited-access gate. MRA exposes those capabilities
conditionally and returns an explicit manual handoff when Google denies them.

RevenueCat is intentionally different from the old MRA design. MRA no longer
uses project-scoped RevenueCat `sk_...` keys for agent workflows. The official
RevenueCat CLI owns browser OAuth, token refresh, and local credential storage,
and MRA calls RevenueCat through that CLI's `rc api` surface.

## Install

```bash
cd tools/mobile-release-automation
python3 -m venv .venv
.venv/bin/pip install -e ".[mcp]"
```

Install Bitwarden's official Secrets Manager CLI (`bws`) separately and ensure it
is on `PATH`.

Install the official RevenueCat CLI and authenticate once:

```bash
brew install RevenueCat/tap/rc
rc auth login
rc auth status --json
```

Use the browser OAuth path. MRA rejects RevenueCat CLI profiles whose active
method is `api_key`.

Entry points:

```text
mra            operator CLI
mra-agent      agent-safe read/binding CLI
mra-mcp        risk-gated local MCP server
mra-agent-mcp  alias for the same risk-gated MCP server
```

The MCP server can be launched directly with:

```bash
.venv/bin/python -m mra.secure_mcp_server
```

For an MCP-capable client:

```bash
claude mcp add mobile-release-automation-agent -- \
  /absolute/path/to/agentdefaults/tools/mobile-release-automation/.venv/bin/python \
  -m mra.secure_mcp_server
```

## Secret architecture

Static credentials belong in **Bitwarden Secrets Manager**. Machine-local
rotating credentials belong in the vendor/OS credential store. App profiles
contain non-secret identifiers and, for backward compatibility, may still contain
old secret-reference fields that current RevenueCat automation ignores.

Recommended Bitwarden project:

```text
mobile-release-automation
```

Example secret names:

```text
mra/google-play/publisher-service-account
mra/google-play/revenuecat-service-account
mra/admob/oauth-client
mra/webhooks/backend/authorization-header
```

Do not create a RevenueCat bootstrap API key for MRA. Do not create one
RevenueCat secret key per app merely to let Claude or another coding agent manage
RevenueCat. Browser OAuth is the account-level authorization mechanism for this
workflow.

### Bitwarden machine account

Use a read-only machine account for routine automation. Store its machine access
token in macOS Keychain rather than Git, shell startup files, profiles, or agent
prompts.

MRA looks for:

```text
service: com.quazmoz.mobile-release-automation.bitwarden
account: mra-machine-account
```

One safe way to store it without putting the value in shell history is:

```bash
read -s BWS_TOKEN
security add-generic-password -U \
  -a mra-machine-account \
  -s com.quazmoz.mobile-release-automation.bitwarden \
  -w "$BWS_TOKEN"
unset BWS_TOKEN
```

For trusted CI or another non-macOS environment,
`BWS_ACCESS_TOKEN` may be injected by that platform's secret store. Do not export
it into an unrestricted coding-agent environment.

### Global credential bindings

Bind immutable Bitwarden UUIDs, never secret values:

```bash
mra-agent auth bind-play --secret-id <PLAY_PUBLISHER_SERVICE_ACCOUNT_UUID>
mra-agent auth bind-revenuecat-play --secret-id <RC_PLAY_SERVICE_ACCOUNT_UUID>
mra-agent auth bind-admob --secret-id <ADMOB_DESKTOP_OAUTH_CLIENT_UUID>
```

These references are written to the private local MRA config directory.

Google Play uses separate service-account material for:

1. publishing to Google Play; and
2. the credential RevenueCat receives for Google Play purchase validation.

Keep those bindings distinct.

### RevenueCat OAuth

RevenueCat account authorization is owned by the official `rc` CLI:

```bash
rc auth login
rc auth status --json
```

The browser OAuth session is account-level and can reach the projects and scopes
granted to that RevenueCat account. MRA does not read or copy the OAuth access or
refresh token. Instead it runs `rc api` as a child process and consumes only the
JSON response.

MRA removes these environment variables from the RevenueCat child process:

```text
RC_API_KEY
REVENUECAT_V2_SECRET_KEY
```

That prevents a stale project-scoped API key from silently taking precedence over
the OAuth session.

If you use multiple RevenueCat CLI profiles, select one for MRA with:

```bash
export MRA_REVENUECAT_CLI_PROFILE=<profile-name>
```

The selected CLI profile still must report `method: oauth`.

### Android release signing

MRA 1.9.0 can broker an existing Android upload key from macOS Keychain into a
release build without giving the coding agent either password.

One-time setup is intentionally operator-interactive:

```bash
mra-agent signing configure \
  --name play-upload \
  --keystore /path/to/upload-key.jks \
  --alias my-key-alias
```

The command prompts locally for the keystore password and key password. Press
Enter at the key-password prompt to reuse the keystore password. Passwords are
stored in the OS credential store; `android-signing.json` stores only the
keystore path, alias, and certificate SHA-256 fingerprint.

Check readiness without exposing a password:

```bash
mra-agent signing status --name play-upload
```

Agents may then build through MCP:

```text
android_signing_status(identity="play-upload")
android_build_signed_bundles(
  repo_path="/path/to/repo",
  modules=["app"],
  identity="play-upload"
)
```

or through the local agent CLI:

```bash
mra-agent signing build \
  --name play-upload \
  --repo /path/to/repo \
  --module app
```

Repeat `--module` for a phone/Wear repository that ships separate application
bundles. The helper refuses dirty worktrees before reading Keychain secrets,
disables the Gradle daemon for the signing invocation, redacts captured Gradle
output, verifies the AAB JAR signature, and requires the bundle signer
fingerprint to match the configured upload key.

MRA does not import or extract Android Studio Password Safe entries. If Android
Studio already remembers the password, enter it once through the local
`signing configure` prompt.

### AdMob OAuth

The static Desktop OAuth client comes from Bitwarden. The long-lived refresh
token is generated by the local browser-consent flow and stored in the OS
credential store.

Run once, or again after a grant is revoked/scopes change:

```bash
mra admob login
```

Normal calls reconstruct short-lived Google credentials in memory. No authorized
user JSON needs to be persisted.

## Profiles

A profile maps one app across the vendors. Example conceptual shape:

```json
{
  "webhookdeck": {
    "package_name": "com.quazmoz.webhookdeck",
    "admob_app_id": "ca-app-pub-...~...",
    "admob_publisher_id": "pub-...",
    "revenuecat_project_id": "proj_...",
    "revenuecat_app_id": "app_..."
  }
}
```

A new profile can begin with only the Android package name. It does not need a
RevenueCat project id or RevenueCat API key before `rc_list_projects` or
`rc_create_project` can run. The OAuth account is the authorization boundary.
Agents using the risk-gated MCP can create that package-only mapping with
`profile_create(profile, package_name)`; operators can use `mra profile set`.
Neither path requires direct editing of `profiles.json`.

Older `profiles.json` files may contain `revenuecat_secret_id`, and older
`secret-refs.json` files may contain `revenuecat_bootstrap_secret_id`. MRA keeps
those fields parseable for migration safety but does not resolve or use them.
The old `mra-agent profile bind-revenuecat` and
`mra-agent auth bind-revenuecat-bootstrap` commands return a deprecation notice
and do not persist new bindings.

## MCP risk model

The agent chooses an operation and non-secret parameters. The local MCP process
enforces the action boundary.

### Observe

Examples:

- diagnostics and capability discovery
- Play/RevenueCat/AdMob reads
- AdMob reporting
- desired-state planning and verification
- Play edit dry-runs
- portfolio audits

### Contained mutation

Examples:

- internal Play release
- creating one RevenueCat project/app/product/empty entitlement/package/offering
- creating an unlinked AdMob app or one ad unit where Google permits it
- reconciling verified non-secret IDs into a local profile
- building verified signed Android release AABs from clean local Git worktrees

### High-risk mutation

Examples:

- non-internal Play releases/promotions
- public Play Store metadata/images/tester changes
- public review replies
- irreversible AdMob app-store linking
- live mediation/mapping/experiment changes
- RevenueCat current-offering changes
- RevenueCat entitlement/package wiring
- RevenueCat webhook create/update/delete
- backing-store product creation
- destructive, financial, or broad multi-app changes

High-risk MCP actions do **not** accept an agent-controlled `confirm=true` bypass.
They invoke the native local human-approval gate and fail closed if the operator
declines, times out, or the approval UI is unavailable.

When the current user prompt explicitly preauthorizes an exact mutation, the
prompt itself is the human authorization. Agents with the local operator CLI
should use `mra --yes` for only those named actions instead of invoking the
high-risk MCP tool and forcing a redundant popup. Any scope expansion requires
new authorization.

The operator `mra` CLI is therefore the prompt-preauthorized trust surface;
`--yes` means "execute the exact action already authorized by the operator",
not "approve arbitrary future mutations".

## Plan, apply, verify

The MCP exposes:

```text
mra_plan(profile, desired_state)
mra_apply(profile, desired_state)
mra_verify(profile, desired_state)
```

Desired state is secret-free JSON. Literal fields such as `api_key`,
`private_key`, `authorization_header`, OAuth tokens, or passwords are rejected.
Where a non-RevenueCat secret is needed, use an immutable `*_secret_id`
reference.

`mra_apply` re-plans after each attempted write. That allows a newly created
RevenueCat project/app or AdMob app to unblock later resources in the same run.
Actions that are declined, denied, or fail are not blindly retried in that
invocation.

For the full schema and example, see [`AUTOMATION.md`](AUTOMATION.md).

## Portfolio audit

Use:

```text
mra_audit_profile(profile)
mra_audit_portfolio()
```

The audit reads each configured vendor independently so one broken credential or
vendor binding does not abort every app. A Play package configures Play; RevenueCat
and AdMob are audited only when their own profile identifiers are present. Merely
having an Android package does not opt an app into those vendors. Desired-state
setup can still request unbound RevenueCat or AdMob discovery explicitly. It can
surface, among other things:

- vendor read/auth failures
- unanswered one- or two-star Play reviews
- a RevenueCat app missing for the configured package
- products with no observed current RevenueCat offering
- AdMob `ACTION_REQUIRED` and `IN_REVIEW` states
- a configured AdMob app ID absent from inventory
- a matched AdMob app with no ad units

Snapshots returned through MCP are defensively redacted.

## Google Play

MRA currently automates:

- single- and multi-AAB upload
- atomic same-track multi-AAB releases
- atomic multi-track form-factor releases within one Play edit
- track reads and releases
- promotion between tracks
- staged rollout fractions
- release notes
- subscriptions and one-time products
- approval-bound localized one-time-product pricing plans
- localized store listings
- read-only listing inventory/single-locale fetch for translation audits
- screenshots/images; `play_image_capabilities` and the `google_play_images`
  field in `doctor` expose the documented image-type matrix without an account probe.
  `play_replace_image_set` swaps one locale's whole phone, 7-inch tablet,
  10-inch tablet or Wear carousel in a single edit: it checks the live set against
  the caller's sha256 snapshot, uploads in filename order, verifies hashes
  in the edit, validates, commits once and reads back. An identical set is
  skipped; pre-commit failures discard the edit. Dry-run first, then pass its
  `before` hashes as `expected_current`. The approved local file hashes are checked
  again before opening the edit. A post-commit read-back failure reports
  `committed_readback_unavailable`; do not retry the write without fresh state.
- Google Group tester configuration
- country availability
- reviews and developer replies
- ProGuard/R8 and native deobfuscation uploads

**Foldable screenshots: no public API backend.** Google's [AppImageType enum](https://developers.google.com/android-publisher/api-ref/rest/v3/AppImageType)
does not expose the dedicated foldable screenshot section. The supported
list/upload types are phone, 7-inch tablet, 10-inch tablet, Wear, TV, icon,
feature graphic and TV banner; atomic screenshot replacement supports only
the four sets listed above. The capability matrix is documented support,
not proof of account permissions.

All three image tools reject foldable types (even dry runs) before credentials,
file access, approval or a Play edit. The result has
`status: unsupported_by_api`, `api_backend: false`, `retryable: false`,
`executed: false` and `committed: false`. It is not an empty inventory,
an authorization issue or a successful upload. Never map foldable captures to
phone/tablet slots or call private endpoints. Stage genuine emulator captures
and provenance with [android-foldable-capture](../android-foldable-capture/README.md).
After visual review, use the returned `fallback.execution_surface: browser_automation`:
the agent uses the authenticated Google Play Console UI, outside MRA, to upload
and read back the exact authorized package, locale, ordered files and dedicated
foldable section. Do not guess selectors or call undocumented endpoints; inspect
the rendered UI, verify identity and existing assets before changing them, save
only the approved changes, then revisit the section to confirm the result.
Never bypass sign-in, MFA, permissions, review gates or approval. Do not submit
unrelated changes or send for review without separate authority. If the browser,
local files, authorization or correct Console section is unavailable, stop and
provide a manual operator handoff. Mark staged assets as staged, not uploaded;
only observed Console UI read-back can confirm the foldable listing state,
and saved changes are not necessarily published. Keep adaptive-layout QA separate.

Read-only operations discard their temporary edit. Supported dry-run edit mutations are
validated and discarded. A committed public-facing change is approval-gated.

For separate phone and Wear AABs that share one Play package, publish both in
one edit/release:

```bash
mra --yes play publish \
  --profile wristbridge \
  --track internal \
  --aab /path/to/app-release.aab \
  --aab /path/to/wear-release.aab
```

The MCP equivalent is
`play_publish_bundles(profile, aab_paths, track="internal", dry_run=false)`.

If Play has dedicated Wear tracks enabled, do not force the Wear AAB into the
mobile track. Read the live track IDs and publish the coordinated set inside one
edit instead:

```bash
mra --yes play publish-set \
  --profile jetlag \
  --track-aab internal=/path/to/phone-release.aab \
  --track-aab wear:internal=/path/to/wear-release.aab
```

MCP:

```text
play_publish_track_set(
  profile="jetlag",
  track_aab_paths={
    "internal": ["/path/to/phone-release.aab"],
    "wear:internal": ["/path/to/wear-release.aab"]
  },
  dry_run=false
)
```

Use the exact form-factor track IDs returned by Play for that app. The complete
set is uploaded, validated, and committed under one package edit.

For read-only listing/localization assessment from the operator CLI:

```bash
mra play listings --profile medtick
mra play listing --profile medtick --language en-US
```

These commands never commit an edit. Agent-side translation review should use `skills/google-play-listing-localization-review.md`.

MRA 1.10.0 also exposes an operator listing mutation designed for prompt-preauthorized work:

```bash
mra --yes play listing-update \
  --profile medtick \
  --language de-DE \
  --expected-current /tmp/medtick-de-before.json \
  --body /tmp/medtick-de-after.json
```

Both JSON files contain the complete `language`, `title`, `shortDescription`,
and `fullDescription`. The command refuses the write if live text differs from
the expected-current snapshot, commits the update only after `--yes`, then
re-reads Play and returns `status: verified` only on an exact match.

### Safely create a missing Play Store locale

`edits.listings.update` supports both create and update; the ordinary
`listing-update` CLI intentionally covers **existing** locales only.
Use the distinct, absence-checked `listing-create` command for genuinely
missing translations. Create an approved complete JSON payload with exact
`language`, `title`, `shortDescription`, and `fullDescription`.
Do not claim the app UI is translated unless that shipped build is localized.

```bash
shasum -a 256 /tmp/es-ES.json
mra play listing-create --profile wristrandom --language es-ES \
  --body /tmp/es-ES.json --sha256 <sha256-of-exact-file> --dry-run
# Only after specific authorization for package, locale, and exact SHA-256:
mra --yes play listing-create --profile wristrandom --language es-ES \
  --body /tmp/es-ES.json --sha256 <approved-sha256>
```

The command checks absence **inside the same Play edit as the PUT**,
validates text lengths, refuses modified payloads, uses Play validation in
dry-run, and reads the committed text back. It never overwrites an existing
locale. On concurrent edits or uncertain writes, re-read Play before any
retry. A successful API commit does **not** prove public publication; verify
Play Console Publishing overview and public locale propagation. Neither the
CLI's `--yes` nor this documentation grants blanket authorization.

### Play edits, concurrency, and review state

Every Play call that touches listings, tracks, images or testers runs inside a
Play edit, reads included. Play allows one open edit per identity per app and
[deletes the older edit](https://developers.google.com/android-publisher/edits)
when another is created or when anyone commits a change. All MRA processes act
as the same service account, so MRA holds a per-app lock
(`$MRA_HOME/locks/play-edit-<package>.lock`) for each edit's lifetime.
Concurrent `mra` calls for one app take turns. Different apps still run in
parallel, so portfolio-wide reads can fan out across apps safely.

The lock only covers this machine. An edit opened on another machine, by
another tool using the same identity, or a Play Console change can still
delete an MRA edit. MRA reports that as `classification: edit_invalidated`.
Nothing from that edit was committed: retry a read, but re-read live state
before retrying a write.

Every MRA commit (listings, images, releases, testers and deobfuscation files)
sends `changesInReviewBehavior=ERROR_IF_IN_REVIEW`, unless the caller asks Play not to send the
changes for review, so MRA never cancels a submission already in review. Play's default would cancel it and
resubmit everything. Two related refusals have their own classifications:

- `changes_in_review`: a submission is in review. Nothing was committed. Wait,
  or resolve it in Publishing overview.
- `review_submission_blocked`: Play will not send this edit for review
  automatically, which usually follows a rejection or a Console state that
  needs a manual send. Nothing was committed. Resolve it in Publishing overview
  and Policy status first. Listing writes never set `changesNotSentForReview`
  on their own, because that queues the change unsent behind other pending
  work. The one exception is the MCP tool `play_submit_release` with
  `send_for_review=false`: the approval dialog says the changes are not sent,
  and the operator must then use Send for review in Publishing overview.

To change several locales, or listings plus a release, use the MCP tool
`play_submit_release`. It makes one commit, so a review started by the first
change cannot block the rest.

### No-build portfolio growth audit — live MRA verification required

For Codex, Claude Code, or another agent with shell/MRA access, load
`prompts/review/google-play-no-build-portfolio-audit.md` with
`agents/google-play-growth-optimizer-agent.md`. The **first deliverable is
not a recommendation**: complete the live Google Play baseline using the
**already-authorized** local MRA session.

```bash
mra profile list
mra doctor
mra play tracks --profile <actual-profile>
mra play listings --profile <actual-profile>
mra play listing --profile <actual-profile> --language en-US
mra play products --profile <actual-profile>
mra play freshness --profile <actual-profile>
```

Inspect the real available locale set, product type, production track,
MRA permissions and per-app errors before preparing recommendations. A
doctor probe or GitHub draft alone **does not** prove live Play access.
The installed profile/credentials are reused; agents must not request or
relocate secret keys. If running remotely without the existing authorized
environment, return `LIVE_AUDIT_BLOCKED` with exact access blockers, not
fabricated live status. Only include fully live-verified actions in the
single, later-approved immutable growth batch.
`mra play freshness` checks export availability/recency, **not actual
conversion or sales performance**; the agent must parse authorized reporting
rows to rank business impact or flag the missing data.

## One approval for an entire no-build Play growth batch

For multi-app localization and supported localized OneTimeProduct price
changes, Codex should use one **immutable, exact-SHA-256 manifest** instead
of invoking per-item secure MCP tools and causing repeated native dialogs.

```bash
shasum -a 256 /tmp/play-growth-approved.json
mra play growth-batch-check --manifest /tmp/play-growth-approved.json \
  --sha256 <exact-manifest-sha256>
# After the operator approves exactly: APPROVE PLAY GROWTH BATCH <sha256>
mra --yes play growth-batch-apply --manifest /tmp/play-growth-approved.json \
  --sha256 <approved-manifest-sha256>
```

The check is read-only, verifies all targets and proposed changes, and
provides the exact review hash. Applying rechecks the entire batch before
mutation, executes the approved actions one by one, stops on drift/error,
and verifies read-back. **Cross-app changes are not atomic**: on failure
report partial results and reconcile remotely before retrying. No automatic
rollback and no silent new plans. Play Console managed publishing and
public propagation require separate checks.

Supported batch kinds: `listing-create`, `listing-update`, and
`pricing-apply`. The manifest has at most 50 actions and a maximum
seven-day validity window. No price amounts can be supplied outside a
persisted, integrity-checked pricing plan. It does not authorize publishing
an app, replacing screenshots, replying to reviews, changing subscriptions,
or mutating RevenueCat/AdMob.

For the exact schema, a representative manifest, and the single approval
conversation contract, see
`docs/quickstarts/google-play-one-approval-batch.md`.
The operator CLI's `--yes` is a trust surface: it **does not verify**
that the agent faithfully observed human approval. Codex must validate
approval provenance from the current conversation before using it.
The per-action secure MCP native dialogs remain intact when used outside
this preauthorized operator batch.

## Localized one-time-product pricing

MRA 1.8.0 adds a deterministic pricing-plan workflow for modern Google Play `OneTimeProduct` purchase options. Planning reads live Play state and uses Google's `convertRegionPrices` calculation endpoint; it does not mutate catalog state. The resulting plan is persisted and content-addressed by `plan_id`.

```bash
mra play pricing-plan --profile medtick \
  --product-id <product-id> \
  --purchase-option-id <purchase-option-id>
```

A live apply accepts only that persisted plan id:

```bash
mra --yes play pricing-apply --profile medtick --plan-id <approved-plan-id>
```

The apply path additionally invokes the native human approval dialog, rejects product or Play region-version drift, and re-reads the product after mutation. It reports success only when every approved regional price matches live Play state. See [`skills/google-play-localized-pricing.md`](../../skills/google-play-localized-pricing.md).

## Play analytics and reporting freshness

Play Console appears to lag. `play freshness` answers how much of that lag is
Google's data pipeline and how much is only the Console UI, using official
Google surfaces alone. It is observe-only: it mutates nothing, needs no
approval, and never scrapes the Console.

```bash
mra play freshness --profile motionguard
mra play freshness --profile motionguard --skip-financial
```

```text
play_reporting_freshness(profile, include_financial=true)
```

### Which surface carries which dataset

| Dataset | Official source | Available? |
|---|---|---|
| Daily installs / user acquisitions | bulk report `stats/installs/` | yes |
| Daily uninstalls | bulk report `stats/installs/` (uninstall columns) | yes |
| Store-listing visitors / clicks | bulk report `stats/store_performance/` | yes |
| Acquisitions / installers | bulk report `acquisition/retained_installers/` | only where Play generates it for the account |
| Store conversion rate | `Store listing conversion rate` in `stats/store_performance/` | published, plus a derived aggregate |
| In-app purchases / sales | bulk report `sales/salesreport_YYYYMM.zip` | yes |
| Refunds | `Financial Status` in estimated sales; `Refund Type` in earnings | yes |
| Subscriptions | bulk report `financial-stats/subscriptions/` | only where Play generates it for the account |
| ANRs, crashes, errors, memory, wakeups, startup | Play Developer Reporting API | yes |

The Play Developer Reporting API is the only one of these that is a real API.
Its entire published surface is Android vitals metric sets. It exposes **no**
installs, uninstalls, acquisitions, store-listing, purchase, refund, or
subscription metric set, so no scope, role, or service account can obtain
acquisition data from it. The Android Publisher API used for releases exposes no
analytics at all. Everything except vitals arrives as monthly CSV/ZIP objects in
the developer's Play bulk-report Cloud Storage bucket.

### Reporting bucket configuration

The bucket id is per developer account, is shown in Play Console under
**Download reports** as a Cloud Storage URI, and is not a secret. No public API
exposes it, so it is operator-supplied. Copy the id Console shows rather than
constructing one: older accounts use `pubsite_prod_rev_<developer account id>`
and newer accounts use `pubsite_prod_<developer account id>`.

```bash
mra profile set --slug motionguard --play-reporting-bucket pubsite_prod_0123456789
export MRA_PLAY_REPORTING_BUCKET=pubsite_prod_0123456789   # account-wide default
```

The per-profile value wins over the environment default, which matters only if
you publish under more than one developer account. It is stored with the other
non-secret profile identifiers, never in the secret-reference file, and a value
that is not a valid bucket name is refused rather than sent.

### Required scopes and permissions

| Surface | OAuth scope | Google-side requirement |
|---|---|---|
| Play Developer Reporting API | `.../auth/playdeveloperreporting` | Play Developer Reporting API enabled in the service account's Cloud project |
| Bulk and financial reports | `.../auth/devstorage.read_only` | Play Console user "View app information" set to **Global**; financial exports also need "View financial data" |

Both are read-only and are requested separately from the `androidpublisher`
publishing scope, so a freshness probe never holds a token that could publish.
MRA does not change Google permissions. A denial is reported with the exact
manual Console step instead.

Listing the bucket and reading an object are separate grants, and Play
enforces them separately: a service account with "View app information" can
enumerate every report yet receive 403 `storage.objects.get` on
`sales/` and `earnings/` until "View financial data" is also Global. The probe
reports that as `permission_denied` against the named object rather than as a
missing report.

Failures are classified rather than merged: `authentication_failed`,
`permission_denied`, `api_not_enabled`, `not_found`, `rate_limited`,
`server_error`, `bucket_not_configured`, `report_not_generated`,
`report_not_generated_for_recent_months`, `empty_report`, `no_date_column`,
`no_parsable_dates`, `malformed_report`, and `report_too_large`.

### Time-zone semantics

Google states report dates in different zones, so a date is never compared
against a bare UTC clock. Each report carries its `timezone` and a
`timezone_basis` of `documented` or `assumed`:

| Report | Zone | Basis |
|---|---|---|
| Subscriptions | UTC | documented |
| Earnings | America/Los_Angeles | documented |
| Retained installers, buyers | America/Los_Angeles | documented |
| Installs, store performance, ratings, crashes | America/Los_Angeles | assumed |
| Estimated sales | UTC | assumed |
| Developer Reporting metric sets | whatever `latestEndTime.timeZone` states | returned by Google |

A daily row dated D is complete only once D has ended in the report's own zone,
so `lag_hours` is measured from the end of D, and `lag_days` compares D against
today in that same zone. Metric-set freshness needs no such reconstruction
because `latestEndTime` is already an exclusive instant.

### Store-listing conversion rate

Google changed this model on 10 July 2026. Store-listing acquisitions, store
listing visitors, and the legacy conversion rate were replaced by unique
install/open/pre-registration clicks and a click-through rate: intent, not
outcome.

The bulk export and the Console are not on the same schedule: as of September
2026 data, the `store_performance` CSVs on the maintainer's account still carry the legacy
`Store listing acquisitions`, `Store listing visitors`, and
`Store listing conversion rate` columns. So MRA reads the report's actual header
rather than assuming either schema:

- legacy columns present: Google's own `Store listing conversion rate` is echoed
  for a single row, and for a breakdown MRA reports
  `sum(acquisitions) ÷ sum(visitors)` across **all rows of the newest date**.
  Play writes no dimensionless overview for store performance, only `_country`
  and `_traffic_source` breakdowns, so one row is one country and a per-row rate
  is not the app's rate. Summing the counts is correct where the breakdown
  partitions the population; averaging the per-row rates would weight a country
  with five visitors like one with five thousand, so MRA never does that.
- 2026 click columns present: the available columns are reported and no rate is
  computed, because clicks and installs are different events and combining them
  with anything from the retired model would manufacture a number.

### Expected Google-side latency

Google documents bulk report data as "captured daily and posted within 3 to 7
days", and the earnings report as monthly, typically available by the fifth of
the following month. Measured lag is reported per source so the documented
figure never has to be trusted on its own.

### Known limitations

- API availability does not imply fresher data than Play Console. Both the
  Console and these surfaces read the same Google pipeline, so a dataset that is
  delayed upstream is delayed in both. Measure before claiming otherwise.
- MRA cannot read the Play Console UI. `console_visible_through` is always
  `operator_input_required`, and the probe prints exactly which Console values
  to read for the comparison.
- The bulk reports are monthly files of daily rows. There is no intraday
  official surface for installs or revenue.
- Report families are generated per account, not guaranteed. An account can
  legitimately have no `acquisition/` or `financial-stats/` directory at all,
  which MRA reports as `report_not_generated` rather than as a failure.
- Bulk report families do not advance together. Measured on one account,
  ratings were two days behind while the installs export had not been rewritten
  in eight and its newest row was thirteen days old. Probe each family; do not
  infer one from another.
- Financial reports are summarized, never returned. Buyer rows carry location
  data and do not cross the agent boundary.

## RevenueCat

MRA automates the project/app/catalog setup needed for Android monetization:

- account-wide project list/create through RevenueCat OAuth
- Play app creation using the dedicated Google Play validation credential
- products and backing-store creation
- entitlements and product attachment
- offerings/packages and product attachment
- current-offering changes
- webhook list/get/create/update/delete

The transport is the official RevenueCat CLI `rc api` command. That keeps OAuth
client registration, browser consent, access-token refresh, and refresh-token
rotation inside RevenueCat's maintained tooling rather than duplicating them in
MRA.

If a RevenueCat operation is denied, first inspect:

```bash
rc auth status --scopes --json
```

Re-authenticate with browser OAuth if needed. Do not work around an OAuth scope
problem by pasting an `sk_...` key into MRA.

RevenueCat webhook authorization material is still passed as a Bitwarden UUID.
RevenueCat may return a webhook `signing_secret`; MRA redacts that field before it
reaches agent-visible output.

## AdMob

AdMob inventory/reporting and limited-access monetization management are modeled
separately.

Broadly useful reads include:

- accounts/apps/ad units
- app approval state
- ad sources and adapters
- network report
- mediation report
- campaign report
- monetization-health report by app version, GMA SDK, format, and serving restriction

Where Google enables the account, MRA also implements:

- app creation
- ad-unit creation
- mediation group create/update
- ad-unit mapping create/batch create
- mediation A/B experiment create/stop

`admob_capabilities` reports observed/documented capability state. MRA does not
create dummy objects just to probe write access.

If an actual required write receives Google's limited-access denial,
reconciliation returns `manual_required` with the exact remaining console action.
Complete that single step and run `mra_verify` again.

Do not add private Console APIs, cookie replay, or browser automation to bypass
Google's account gate.

## Defensive redaction

Secret isolation is the primary control; redaction is defense in depth. Vendor
responses handled by the management/reconciliation paths are recursively scrubbed
for common sensitive fields and credential formats such as bearer tokens,
RevenueCat `sk_...` keys, private keys, refresh tokens, client secrets, and
webhook signing secrets.

Provider retrieval failures also avoid echoing secret-provider stdout/stderr.
RevenueCat OAuth tokens never enter MRA command arguments or model-visible output.

## Trust boundary

The native approval gate protects the MCP path. It does **not** make unrestricted
shell execution under the same OS user safe.

An unrestricted local agent running as the same macOS user may be able to invoke
`bws`, `security`, the RevenueCat CLI, Python keyring, or operator CLIs directly.
Where the credential and approval boundary matters, expose the MCP surface while
restricting direct agent access to those facilities.

## Legacy compatibility

MRA 1.8.0 keeps old RevenueCat key-reference fields parseable so upgrading does
not break an existing local profile file. Those fields are ignored by active
RevenueCat authentication. The official RevenueCat CLI OAuth session is now the
only supported agent authentication path.

## Tests

```bash
.venv/bin/python -m unittest discover -s tests -t .
```

The suite is offline and covers vendor request shapes, edit cleanup, risk gates,
secret-provider behavior, RevenueCat OAuth transport and API-key override
suppression, AdMob access classification/reporting, webhook redaction, and
desired-state planning. Repository CI also runs the full AgentDefaults contract
validation before the MRA unit suite.
