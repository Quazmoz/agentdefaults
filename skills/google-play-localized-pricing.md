# Google Play Localized Pricing

## Purpose

Use MRA to lower Google Play prices in selected lower-purchasing-power markets while preserving reference-market pricing and requiring explicit operator approval for the exact live change.

## Scope

Initial implementation supports modern Google Play `OneTimeProduct` purchase options. Do not silently fall back to the legacy `inappproducts` API and do not change subscription prices through this workflow until subscription-specific migration/price-change semantics are implemented and tested.

## Canonical Policy

`purchasing-power-v1` derives target-market prices from the current US price and asks Google's `monetization.convertRegionPrices` endpoint to produce locally valid currencies and price patterns.

| Region | Factor |
|---|---:|
| India (IN) | 0.35 |
| Indonesia (ID) | 0.40 |
| Philippines (PH) | 0.45 |
| Turkey (TR) | 0.45 |
| Vietnam (VN) | 0.45 |
| Thailand (TH) | 0.50 |
| Brazil (BR) | 0.55 |
| Malaysia (MY) | 0.55 |
| Mexico (MX) | 0.60 |
| South Africa (ZA) | 0.60 |

US and GB are reference/protected markets and are not changed by this policy.

The factors are product policy, not foreign-exchange calculations. Google still determines the actual local currency amount and country-specific pricing pattern.

### `purchasing-power-v2` (all non-major markets)

`purchasing-power-v2` keeps v1's ten factors verbatim and adds every other non-major Play region (110 regions in all). New factors come from the World Bank household price-level index (`PA.NUS.PRVT.PLI`, US=100): `PLI/100 + 0.10` (v1's mean offset), rounded to 0.05, floored at 0.35 (v1's deepest). The table and its exclusions live in `tools/mobile-release-automation/mra/regional_pricing.py`.

Never targeted by v2: major markets (US, GB, CA, AU, NZ, IE, Western/Northern Europe including IT and ES, JP, KR, SG, HK, TW, MO, IL, GCC), regions whose factor would exceed 0.80, RU/BY (Play billing paused), and regions whose PLI is missing or older than 2023 (for example AR). The same lower-only, plan-id, drift and read-back rules apply. Select it with `--policy purchasing-power-v2`. Refresh the table from new World Bank data only as a reviewed code change.

## Workflow

1. Resolve the exact MRA profile, package, product ID, and purchase-option ID from live Play state.
2. Confirm the product is a modern `OneTimeProduct`. If it is legacy-only, stop and report the migration requirement.
3. Create a plan:
   ```bash
   mra play pricing-plan \
     --profile medtick \
     --product-id <product-id> \
     --purchase-option-id <purchase-option-id>
   ```
4. Review the persisted plan. It contains:
   - app/profile and package
   - exact product and purchase option
   - current and proposed price per changed region
   - skipped regions and reasons
   - Play `regionVersion`
   - source-state fingerprint
   - SHA-256 `plan_id`
5. Present the operator a final approval table. List every app affected and every exact regional price change. Do not call apply yet.
6. Stop and wait for explicit approval naming the plan/app.
7. After approval, apply only the approved `plan_id`:
   ```bash
   mra --yes play pricing-apply \
     --profile medtick \
     --plan-id <approved-plan-id>
   ```
   The trusted operator CLI uses explicit `--yes` authorization; the secure MCP mutation tool retains its native human approval gate. For multi-app work, prefer the single hash-bound batch above.
8. MRA re-reads Play before mutation. It refuses stale source state or a changed Play `regionVersion`.
9. MRA patches only the selected purchase option pricing field and then re-reads Play. Success is reportable only if all approved regional prices match the read-back.

## Safety Invariants

- Planning is read-only with respect to product state. `convertRegionPrices` is a calculation call, not a catalog mutation.
- The agent never supplies arbitrary live prices to the apply path.
- Apply accepts a persisted `plan_id`, not an agent-authored price map.
- Plan content is integrity-checked before use.
- Any purchase-option drift after planning invalidates the plan.
- Any Play `regionVersion` change invalidates the plan.
- The approved plan must lower each target-region price; equal/higher proposals are skipped.
- Regions that are missing or not currently `AVAILABLE` are skipped rather than activated.
- US/GB must not be modified by `purchasing-power-v1`.
- A successful PATCH is insufficient; read-back verification is mandatory.
- Never convert a user approval for one app into approval for another app or a portfolio batch.

## One review and approval for a whole portfolio batch

When multiple app/pricing plans are ready, the preferred Codex workflow is
`docs/quickstarts/google-play-one-approval-batch.md`. Bind exact
app/profile/package/`plan_id` pairs to one immutable, SHA-256-hashed
`growth-batch` manifest. Codex displays every affected region and before/
after price to the operator and **stops for one approval of the complete hash**.
Once the operator explicitly approves `APPROVE PLAY GROWTH BATCH <sha256>`
in the current conversation, Codex invokes the operator CLI
`mra --yes play growth-batch-apply` with the **original bytes and hash**.
It does not invoke per-app secure-MCP native dialogs. The existing per-plan
pricing integrity, source drift, regionVersion and read-back checks remain
mandatory. Unexpected drift, expiration, additions, omissions, or new prices
require a *new* exact batch review; partial success never justifies retrying
non-idempotent writes blindly. The batch CLI cannot authenticate the human
conversation itself, so Codex must only invoke it following genuine explicit
operator approval.

Single-plan `mra --yes play pricing-apply` remains available, but do not
require a native popup on top of an already approved batch. The high-risk
secure MCP tool continues to require native approval when it is called
separately without the trusted operator CLI batch.

## Multi-App Rollout

After the single-app pilot is verified, generate independent plans per app/product. Before asking for portfolio approval, show:

```text
APP
PACKAGE
PRODUCT
PURCHASE OPTION
PLAN ID
REGIONS CHANGED
CURRENT -> PROPOSED PRICES
SKIPPED/UNSUPPORTED
```

Approval must name every app being changed. If the operator approves only a subset, apply only those plan IDs.

## Pilot History and Reusable Rollout Rule

MedTick was the first production pilot for this workflow. That pilot established the plan -> exact approval -> apply -> read-back pattern; it is historical evidence, not a permanent scope restriction.

Do not mutate Play until the operator has explicitly approved the exact app + `plan_id` pair being applied.

For every future app or batch:

- do not assume package name, product ID, purchase-option ID, or current price from documentation or memory when live Play state can establish them;
- generate an independent persisted plan per app/product;
- inspect enough app billing source/documentation to determine whether the UI presents Google Play's localized price for the same product/purchase option used at checkout;
- treat hardcoded/stale/mismatched app-side price display as a `PRICING_UI_WARNING` to remediate separately; it does not by itself block a store-side pricing plan when the live Play package/product/purchase option are safely and uniquely resolved;
- block pricing only when live Play target identity or supported catalog state cannot be established safely enough to guarantee the intended product would be changed;
- end the planning session at the approval boundary;
- apply only exact app + plan_id pairs explicitly approved by the operator.

The reusable invocation is `prompts/implementation/google-play-localized-pricing-rollout.md`.
