# Android and Wear OS privacy transparency

## Purpose

Establish evidence-backed customer privacy communication across Android and Wear OS variants, without changing existing data practices. Use the app-local inventory to distinguish inspected source from observed release and runtime behavior.

## Scope and authority

Privacy transparency is a disclosure initiative, not permission minimization or a redesign. Preserve permissions, requests, network routes, VPN, Data Layer, persistence, backups, background execution, SDK initialization, advertising, billing and entitlements unless explicitly authorized in a separate task. Never add analytics, dependencies, deletion operations or live configuration changes merely to support disclosure. Report security weaknesses separately, with redacted evidence and approval boundaries.

## Evidence before copy

For each distributed device variant and release flavor, inspect current source, Gradle configuration, source manifests and actual merged release manifests (including transitive SDK declarations), resolved release dependencies, policy and Data Safety documents, settings/navigation, storage and backup rules, network call sites, authentication handling, paired-device paths, background work and SDK initialization. Trace data categories, purpose, processing location, destination, retention, user controls and failure paths. Verify representative runtime flows, including offline use, permission denial, vendor SDK behavior and cross-device transfer where applicable. Static review does not establish runtime results; source manifest is not merged manifest. Vendor policy and live configuration are independent evidence domains. Never capture or record secrets, private payloads or user content in evidence.

## Customer-facing content

Provide a free, offline-readable Privacy & Permissions entry in existing Settings/About on each supported surface, independent of purchase state. Lead with verified product-specific benefits; provide layered explanations of permissions (including special access), core and optional network flows, processors, storage, Android backups/device transfer, paired-device transfer, advertising/consent, purchase processing and existing controls. Explain third-party/user-selected endpoints separately and avoid unsupported retention/encryption promises. For VPNs distinguish local routing from remote tunnels; disclose traffic scope, inspection, retention, destinations and what happens when enabled. For camera/device sync explain commands versus actual media/data. For secret storage describe mechanism without exposing values.

Use resource-backed text and existing localization conventions; review every supported locale, avoid silent English fallbacks, and test text expansion, large fonts, TalkBack semantics, touch targets, scrolling and rotary input. Validate 192dp round and larger Wear screens using the existing Material stack; all essential content must be reachable and scroll indicators appropriate. Phone/tablet navigation follows existing product patterns. Do not introduce network fetches to read privacy content.

## Wording rules

- “No sensitive runtime permissions required for [feature]” only when verified; never equate this with no declared permissions. Explain normal and special permissions separately.
- “No dedicated application analytics” requires a release dependency and call-site review; it does not exclude collection by billing, advertising, crash reporting, OS or third-party services.
- “Local-first” means core data/processing is local with any external exceptions stated; “on-device processing” must identify the operation. Do not claim exclusively on-device when external processing exists.
- “Core [named feature] works offline” requires offline verification; identify purchase, ad, synchronization and live-data exceptions. “No account required” refers to app account, not necessarily platform accounts.
- “No advertising SDK” is variant-specific and needs release dependency evidence; absence of banners is not proof. “Privacy by Design” is not a certification or guarantee.
- Never use “zero data collection”, “nothing leaves your device”, “anonymous”, “encrypted”, “no tracking” or “no permissions” without evidence for the exact scope. Unknown is not absent.

## Inventory contract

Use [privacy-inventory.schema.json](../schemas/privacy-inventory.schema.json), version 1, preferably at app-local `.quazmoz/privacy-inventory.json`. One record per actual distributed variant; use module "." for non-Gradle root projects and record flavor distinctions. Each finding has a status, details, evidence paths or sanitized references, and verification level for affirmative/negative claims. Unknown/unverified must be explicit; do not use empty lists to imply absence. For advertising, analytics and crash SDK absence, declared Gradle dependencies alone are not sufficient: use unverified until the resolved release graph and relevant call sites are reviewed. Offline capability claims remain unverified until the named flow is exercised offline. A verified release permission baseline requires an explicit list (empty only when confirmed) and artifact evidence; source declarations are not that baseline. Record source revision, merged manifest evidence and disclosure resource keys. Keep volatile evidence in the app repository, not a central public inventory. Document declared permissions with purposes and explicitly note merged-only additions. Do not include live identifiers or credentials.

## Review-only regression checks

Run locally before a privacy-sensitive change. Validate the JSON against the versioned schema; check unique variant IDs, evidence path existence, known findings supported by evidence, and source revision freshness. For each variant, obtain the actual release merged manifest via its existing Gradle tasks or export tool; normalize uses-permission, uses-permission-sdk-23 and applicable special-access/service declarations, compare permission names against the inventory and review purpose coverage. Compare before/after normalized manifest declarations and resolved release dependency graphs; flag SDK additions/removals/version changes for human disclosure review. Compare inventory disclosure keys against base and each supported locale's resources (including split catalogs); report missing/empty keys and placeholder parity, and review translations for semantic accuracy. For non-Android resource systems use their native catalogs. Missing build artifacts are UNVERIFIED, not passing. Report differences without rewriting inventories, modifying manifests, changing runtime behavior, requiring CI changes or blocking unrelated releases automatically. Never infer data flow from dependencies alone. Review targeted runtime behavior and exact candidate separately.

### Optional local review utility

Run `python3 scripts/review-privacy-inventory.py --root /path/to/app` from an AgentDefaults checkout. Add `--manifest VARIANT=PATH` and `--previous-manifest VARIANT=PATH` for exact merged artifacts, and `--dependencies VARIANT=PATH` and `--previous-dependencies VARIANT=PATH` for comparable resolved dependency reports. It checks referenced local paths, inventoried Android XML string keys and format parity, merged permission names/attributes, protected component binding drift and dependency-report drift. It rejects unresolved manifest placeholders or merge directives, checks that each inventoried locale covers the default inventory key set, and detects duplicate references across split catalogs. The caller must still establish artifact provenance; XML contents alone do not prove the build variant or source revision. It reports absent evidence as UNVERIFIED. Exit 0 means no review findings (not release qualification); 1 means review findings; 2 means invalid input. It does not validate full JSON Schema, discover every supported locale, parse native catalogs, infer SDK data flows, or modify any files. Use existing app checks and native tools for those tasks. Do not wire it into app CI automatically.

## Marketing handoff

Reconcile each verified statement against app-local policy, Data Safety evidence, in-app wording and draft listing/website copy. Keep drafts unpublished until reviewed for the exact release and variant; no remote submissions or deployments by default. Report contradictions and unknowns rather than smoothing them over. Record source SHA, actual check results and remaining gaps; only use BUILT, TESTED or RELEASE-QUALIFIED for observed scope.
