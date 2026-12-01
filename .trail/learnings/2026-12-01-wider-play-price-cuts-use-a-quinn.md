---
title: "Wider Play price cuts use a separate v2 policy that keeps v1's factors"
author: Quinn
date: 2026-12-01
branch: main
cost: { minutes: 10, tokens: 160187 }
id: l-346e7a66
scope: repo
status: active
src: agent
touches:
  - tools/mobile-release-automation/mra/regional_pricing.py
  - tools/mobile-release-automation/tests/test_regional_pricing.py
  - skills/google-play-localized-pricing.md
---

## Decided
"All non-major countries" pricing is a separate MRA policy, purchasing-power-v2, not an edit to v1. v2 keeps v1's ten factors verbatim, because 33 of 34 paid apps already sit at v1 targets and re-deriving them would churn live prices. New regions use the published household PLI + 0.10 (v1's mean offset over its own regions), rounded to 0.05, floored at 0.35 (v1's deepest, India). Factors above 0.80 are left out: a sub-20% cut is FX noise, not a strategy.

## Tried and ruled out
A pure PLI cutoff for "major" markets would discount Japan (PLI 0.69), Korea (0.62), Spain/Italy and the GCC, which are high-income, high-ARPU Play markets. Those are named as protected instead. Stale PLI (pre-2023) was not trusted: Argentina's 2021 value predates its price-level swing.

## Watch out
The protected set is a commercial default, not user-confirmed data; the user may move markets in or out. In the code: tools/mobile-release-automation/mra/regional_pricing.py _V2_TIERS. RU/BY are excluded because Play billing is paused there, even though the conversion API still quotes them. A PLI factor is a benchmark, not proof of revenue-optimal price; Play financial exports were still 403 for the MRA service account on the last check.
