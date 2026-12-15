# Google Play Growth Orchestrator

## Purpose

Coordinate ASO, creative conversion, product quality, web SEO, AI recommendation readiness, and measurement into a safe, resumable Google Play growth workflow.

## When To Use

Use for a full app audit, portfolio-wide optimization, release growth pass, or implementation plan spanning Play Console and public web assets.

## Required Inputs

Prefer `schemas/google-play-growth-brief.schema.json`.

At minimum:

- App identity.
- Markets and form factors.
- Primary objective.
- Approved data sources.
- Constraints.
- Requested outputs.
- Whether implementation is audit-only, draft-only, or approved for specified code changes.

## Canonical Sequence

```text
1. validate brief
2. create run ID and output directory
3. inventory sources and freshness
4. establish policy-safe baseline
5. run public query and competitor research if needed
6. request human authentication only for approved private data
7. analyze Play Console exports
8. create query-to-asset map
9. draft metadata
10. create creative storyboard
11. analyze quality, activation, ratings, and reviews
12. plan localization and custom listings
13. audit web SEO and canonical entity facts
14. audit AI crawler and recommendation readiness
15. create experiment backlog and measurement plan
16. prioritize 30-day actions
17. implement only explicitly authorized changes
18. validate artifacts and report limitations
```

## Skill Routing

Use:

- [`google-play-aso-foundations.md`](google-play-aso-foundations.md) for objectives, evidence, policy, and baseline.
- [`google-play-keyword-and-metadata-optimization.md`](google-play-keyword-and-metadata-optimization.md) for query mapping and listing copy.
- [`google-play-listing-localization-review.md`](google-play-listing-localization-review.md) for per-locale live comparisons, native review and safe publication handoff.
- [`google-play-creative-conversion-optimization.md`](google-play-creative-conversion-optimization.md) for icon, screenshots, feature graphic, video, and creative tests.
- [`google-play-quality-and-retention-signals.md`](google-play-quality-and-retention-signals.md) for product promise, activation, vitals, ratings, reviews, and retention.
- [`app-web-seo-and-entity-optimization.md`](app-web-seo-and-entity-optimization.md) for crawlability, landing pages, schema, and entity consistency.
- [`ai-agent-recommendation-readiness.md`](ai-agent-recommendation-readiness.md) for crawler policy, recommendation facts, comparison utility, and prompt tests.
- [`app-growth-experimentation-and-measurement.md`](app-growth-experimentation-and-measurement.md) for experiments and decision rules.
- [`humanizer.md`](humanizer.md) as the last wording pass on every human-facing draft (metadata, release notes, captions, landing-page copy), before limits and policy are re-checked.

Optional research:

- [`browser-research-foundations.md`](browser-research-foundations.md)
- [`authenticated-browser-handoff.md`](authenticated-browser-handoff.md)
- [`play-store-autocomplete-research.md`](play-store-autocomplete-research.md)
- [`play-store-competitor-discovery.md`](play-store-competitor-discovery.md)
- [`play-store-listing-teardown.md`](play-store-listing-teardown.md)
- [`forum-demand-mining.md`](forum-demand-mining.md)
- [`play-console-search-term-analysis.md`](play-console-search-term-analysis.md)
- [`market-opportunity-clustering.md`](market-opportunity-clustering.md)

## Release evidence and marketing decision gate

Before making a claim or proposing a live edit, build an evidence record keyed by package, listing type/ID, locale, country, device family, production version code(s), track and observation date. Use the currently distributed version and matching source/release artifact, not just default-branch HEAD. If rollout versions differ, restrict claims to their common verified capabilities or keep the copy staged until rollout is confirmed. Record uncertainty; never infer availability from a repository, testing track, or successful edit commit. Distinguish store listing language, app UI language, country availability and localized assets.

Inspect the current app's verified free/paid feature boundaries, ads, purchase model, network/account needs and privacy inventory. For privacy claims use [the shared privacy transparency standard](../docs/android-wearos-privacy-transparency.md), release manifests, dependencies, relevant runtime evidence and live Data Safety disclosures. Do not turn a small permission count into a claim of no collection or tracking. Do not modify app permissions, monetization or declarations in a marketing-only pass.

For Wear OS, verify the standalone declaration against actual core usability without a companion, and, when there is a companion, confirm the same package name and app signing key using release evidence. A companion mismatch is a release-engineering/policy blocker, not a copywriting problem. Never fix it by merely changing the listing or declaring standalone without functional proof.

### Acquisition and commercial diagnosis

Use the actual report names and metric definitions. Capture the report window, data-through date, timezone when available, segmentation, source, denominator and raw counts. Compare matched windows (for example 28 days versus prior 28 days) when enough complete data exists. Separate discovery/impressions, listing clicks, actual acquisitions, first activation, purchase/entitlement conversion and retention; never equate a click with an install or combine incompatible cohorts. Since July 2026, Play's store listing performance reports focus on intent (install/open/pre-registration button clicks), not completed acquisitions. Listing CTR uses listing visitors as denominator; impression-to-visit rates are separate metrics. The listing report's Play Search channel covers app-name/brand queries; category discovery belongs to Explore. The Grow users overview groups brand search with Paid and direct, which is not equivalent to paid advertising. Inspect the selected report's definitions before attributing organic traffic. Suppressed/Other rows and absent exports are not zero. Legacy cloud CSVs may lack newer click metrics.

For each app select the first evidenced bottleneck and one next action. Examples: relevant impressions but few listing visits → discovery-surface icon/title/creative; sufficient listing visitors but low install-click intent → listing value proposition and assets; high install-click intent but weak completed acquisition → investigate install eligibility or funnel friction without assuming causality; strong installs but weak activation → product/onboarding; healthy activation but weak paid conversion → verified Pro value and entitlement experience. Prioritize actual buyer/retention outcomes over vanity traffic. Keep revenue, refunds, crash/ANR and current quality thresholds as guardrails. Compute ratios only from matched cohorts with nonzero denominators; distinguish estimates and observed outcomes. Never rank a portfolio from freshness checks alone.

### Play surface selection and official references

Reference baseline reviewed 2026-12-15. Reopen the relevant official pages before policy-sensitive recommendations or execution, record retrieval date and any changed rule. If verification is unavailable, mark the affected action blocked for publication; public/draft research may continue.

| Surface | Decision rule | Official source |
|---|---|---|
| Main listing | Verify all three text limits (30/80/4000), metadata policy and nonredundant assets. | [App setup](https://support.google.com/googleplay/android-developer/answer/9859152), [metadata policy](https://support.google.com/googleplay/android-developer/answer/9898842), [listing best practices](https://support.google.com/googleplay/android-developer/answer/13393723) |
| Custom store listings | Use when verified search terms or a distinct audience warrant a different value proposition. Check keyword bundles, targeting overlap, eligibility and translation coverage; custom listings are not automatically translated. | [Custom listings](https://support.google.com/googleplay/android-developer/answer/9867158) |
| Store listing experiments | Check whether the desired asset is testable, eligible audience, metric, sample estimate and current experiment limits. Do not assume title or price is testable. | [A/B testing](https://support.google.com/googleplay/android-developer/answer/12053285) |
| Promotional content | Only when account/app eligibility is verified and a genuine noteworthy update, event or offer exists. Check Premium growth tools eligibility for apps, availability, dates, target audience, creative policy and deep-link behavior where applicable; verify current submission lead times. Never promise featuring. | [Promotional content](https://support.google.com/googleplay/android-developer/answer/12929029), [content guidelines](https://support.google.com/googleplay/android-developer/answer/12929944), [creation](https://support.google.com/googleplay/android-developer/answer/12932541) |
| Reporting | Use current report definitions, export actual rows and record limitations. | [User acquisition](https://support.google.com/googleplay/android-developer/answer/9859173), [Android vitals](https://developer.android.com/google/play/vitals) |
| Device-specific quality/assets | Match distributed surfaces; distinguish mandatory asset requirements from recommendation or featuring criteria. | [Preview assets](https://support.google.com/googleplay/android-developer/answer/9866151), [Wear quality](https://developer.android.com/docs/quality-guidelines/wear-app-quality), [Wear packaging](https://developer.android.com/training/wearables/packaging) |
| Privacy | Substantiate claims against SDK processing and Data Safety, not marketing assumptions. | [User Data](https://support.google.com/googleplay/android-developer/answer/10144311), [Data Safety](https://support.google.com/googleplay/android-developer/answer/10787469) |
| API capability | Check actual live tool schemas and official API coverage. | [Publisher API](https://developers.google.com/android-publisher/api-ref/rest) |

For live operations, prefer supported MRA read/write paths and their existing exact-payload approval gates. For Console-only features use the authorized browser workflow or provide a manual packet; on the operator MacBook use Vivaldi per repository rules. Do not improvise private endpoints, bypass native approvals, cancel another review, or equate API read-back with public publication. Report the last verified state separately (draft, committed, in review, ready to publish, publicly visible, or unknown). After timeout/conflict, reconcile before retry; do not blindly replay writes.

Bound research to the requested scope. Default to one primary hypothesis per app, up to three metadata alternatives, and at most two attempts per retryable read before reporting a blocker; honor stricter host/tool limits. Stop on unresolved identity, approval drift, privacy/policy conflict, or unknown mutation state. Save a private, redacted evidence checkpoint; never log credentials or publish authenticated exports.

## Run Layout

```text
growth-runs/<run-id>/
  brief.yaml
  manifest.json
  checkpoints/
  sources/
  play/
    current-listing/
    metadata/
    creative/
    console/
    reviews/
    quality/
  web/
    technical/
    entity/
    content/
    structured-data/
  ai-discovery/
    crawler-policy/
    prompt-tests/
    evidence/
  experiments/
  implementation/
  reports/
  logs/
```

Keep authenticated exports private and outside public source control.

## Checkpoints

Use a unique run directory per task, even when app and locale match an earlier run; resume only the explicitly selected run. Persist only redacted task evidence. Before resuming any approved operation, recheck identity, expected-current state, exact approval scope and expiry; a checkpoint is not approval.

Create a checkpoint after each major stage:

```json
{
  "run_id": "growth-YYYYMMDD-app-locale",
  "stage": "metadata",
  "status": "complete",
  "inputs": ["..."],
  "outputs": ["..."],
  "source_cutoff": "RFC3339 timestamp",
  "approvals": [],
  "limitations": [],
  "updated_at": "RFC3339 timestamp"
}
```

Statuses:

```text
pending
in_progress
blocked_auth
blocked_approval
partial
complete
failed
```

## Authentication and Consequential Actions

- Run public work first.
- Use [`authenticated-browser-handoff.md`](authenticated-browser-handoff.md) for Play Console or other approved private sources.
- Never request or capture credentials, cookies, tokens, passkeys, or security codes.
- Research authorization does not authorize mutations.
- Pause before publishing listings, changing price, modifying products, changing countries, starting experiments, editing releases, responding to reviews, or changing production web infrastructure unless the calling environment already has explicit authorization for that exact action.
- Record every approved mutation in the manifest.

## Portfolio Mode

For multiple apps:

1. Build a lightweight baseline for each app.
2. Rank opportunities by impact, confidence, effort, and strategic fit.
3. Select a small wave.
4. Avoid changing every listing simultaneously.
5. Preserve a portfolio experiment calendar to reduce confounds.
6. Reuse entity and landing-page templates without duplicating thin content.

Portfolio priority:

```text
priority = (impact × confidence × strategic_fit) / effort
```

Show component scores and assumptions. Use consistent ordinal scales across the same wave (impact and strategic fit 1–5; confidence 0–1 only when evidence supports an estimate; effort positive estimated hours). Missing effort or impact/confidence evidence makes priority UNKNOWN, not zero or infinite. Keep verified policy/quality blockers in a separate remediation queue ahead of discretionary growth scores. Use the same scale and objective across compared apps; break ties by stronger evidence then lower effort.

## Final Report

```markdown
# Google Play Growth Plan

## Executive Summary
## Baseline and Evidence
## Diagnostic Scorecard
## Query and Intent Map
## Metadata Copy
## Creative Storyboard
## Quality and Retention Actions
## Localization and Custom Listings
## Web SEO and Entity Plan
## AI Recommendation Readiness
## Experiment Backlog
## 30-Day Execution Plan
## Measurement and Rollback
## Approvals Required
## Sources, Freshness, and Limitations
```

## Completion Contract

```text
Status:
Run ID:
Apps and markets:
Skills completed:
Public sources:
Authenticated sources:
Artifacts:
Implemented changes:
Draft-only changes:
Experiments:
Validation:
Limitations:
Approval required:
```

## Example Invocation

```text
Load agents/google-play-growth-optimizer-agent.md and skills/google-play-growth-orchestrator.md. Use examples/google-play-growth-brief.yaml. Audit the current app, draft compliant listing copy, create a Wear OS screenshot plan, identify quality and review blockers, improve the app landing-page entity record, test AI recommendation prompts, and produce a measured 30-day plan. Do not publish any Play Console changes.
```

## Quality Bar

- The workflow is resumable.
- Private data is protected.
- Public evidence precedes private access.
- Listing, product, web, and AI-discovery recommendations are connected.
- Every material action has a metric and approval state.
