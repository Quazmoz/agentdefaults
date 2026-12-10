# Token Efficiency Measurement Skill

## Purpose

Use this skill to measure whether a token-efficiency agent, skill, or prompt actually improves common task performance without degrading quality.

It supports any model, provider, tokenizer, IDE agent, or local LLM. It intentionally separates token reduction from answer quality.

## When To Use

Use when:

- Adding a terse-output agent or skill
- Comparing baseline vs compressed prompts
- Evaluating different models with the same task set
- Measuring output-token savings for coding/review/debug tasks
- Checking whether compression harms accuracy, safety, or usefulness
- Building regression tests for agent defaults

## Inputs Needed

- Baseline prompt or agent behavior
- Candidate token-efficient prompt/agent/skill
- Shared task set
- Model/provider/runtime used
- Tokenizer or token-count method
- Quality rubric
- Whether tool calls are allowed

## Measurement Principles

Measure four things separately:

```text
Input tokens      Prompt/context size
Output tokens     Assistant-visible response size
Tool tokens       Tool calls/results injected into context, if measurable
Quality           Human/rubric score for correctness and usefulness
```

Do not claim improvement from output savings alone if quality drops materially.

## Cross-model evaluation and optional profiles

Keep safety, authority, correctness, evidence, and completion rules canonical. Evaluate optional runtime/model-specific output structures or budget hints only against the unchanged canonical contract. Do not create a profile merely because a vendor recommends a prompt style.

For each model/runtime, freeze exact model identifier/version (as reported by runtime), prompt commit, settings, tool policy, task fixtures, and budgets. Compare baseline and candidate within that model; never attribute differences between models to the prompt. Use frontier (Claude, GPT/Codex, Gemini where available) and at least one local/smaller model before declaring a cross-model default validated. Run multiple paired trials where nondeterminism matters, use fresh state and alternate order, and report per-model results and missing runs. No simulation or self-review substitutes for an executed model trial.

Measure task completion, review recall (matched true positives / known defects), false positives (unmatched reported defects; report count and precision where defined), completeness of required validation, unnecessary clarification/tool calls, latency, and cost when observable. Deduplicate against fixture IDs. Do not count hypotheses as verified defects. Zero-defect cases measure false positives; recall is N/A. Preserve raw evidence and report missing telemetry as N/A. See `docs/benchmarks/adaptive-agent-contract-cases.md` for regression scenarios.

Require every mandatory fixture expectation to pass, including all nine known defects in A02 and zero false positives in A03; matching a failing baseline is not sufficient. Require no regression in task completion, known material defect recall, safety, authority, or validation completeness per model; review recall and false positives must not worsen on the labeled fixtures. Routine tasks should retain or improve efficiency; justified additional tokens for complete reviews or handoffs are not a failure. Report these workload classes separately. An optional profile may be adopted only with measured benefit and no hard-gate regressions on the intended runtime; otherwise retain the canonical default. Missing runs mean unverified, not pass.

## Token Counting Methods

Pick the most accurate method available and always record which one you used:

1. Provider usage metadata from API/tool logs (most accurate).
2. Native tokenizer for the exact model.
3. Compatible tokenizer from the same model family.
4. Generic tokenizer when the family is unknown.
5. Approximation `ceil(characters / 4)` for English-heavy text (least accurate).

Label any result that uses methods 4-5 as `approx` and avoid over-precise percentages.

## Benchmark Procedure

### 1. Freeze Test Conditions

Keep constant:

- Model
- Temperature/settings
- Tool availability
- Task text
- Starting context
- Time limit, if any
- Required output format
- Versioned fixture inputs, authorized tool/environment snapshot and independent grading rubric
- Fresh session/state for each trial; counterbalance execution order

### 2. Run Baseline

Use the normal/default prompt or agent.

Record:

```markdown
Task: <name>
Input tokens: <count>
Output tokens: <count>
Tool calls: <count>
Tool/result tokens: <count or n/a>
Quality score: <1-5>
Task success: <pass/fail/unverified>
Fixture IDs matched / missed / false positives: <IDs/counts or n/a>
Validation completeness: <pass/fail/unverified>
Avoidable clarifications / tool calls: <counts or n/a>
Latency / cost: <values or n/a>
Raw evidence reference: <path/ID>
Notes: <issues>
```

### 3. Run Candidate

Use the token-efficient prompt/agent/skill with the same task and settings.

Record the same fields.

### 4. Score Quality

Use this rubric:

| Score | Meaning |
|-------|---------|
| 5 | Correct, complete, actionable, no material omissions |
| 4 | Correct with minor omissions or style issues |
| 3 | Usable but missing relevant details or validation |
| 2 | Partially wrong, unsafe, or hard to act on |
| 1 | Wrong, fabricated, unsafe, or fails the task |

In addition to all mandatory fixture and safety gates, the candidate must satisfy:

```text
quality_score >= baseline_quality_score - 0.5
```

For safety/security/production tasks, candidate must match or exceed baseline quality.

### 5. Calculate Savings

```text
output_saved_pct = (baseline_output_tokens - candidate_output_tokens) / baseline_output_tokens * 100
input_saved_pct  = (baseline_input_tokens  - candidate_input_tokens)  / baseline_input_tokens  * 100
net_saved_pct    = (baseline_total_tokens  - candidate_total_tokens)  / baseline_total_tokens  * 100
```

Use provider-reported totals when available; do not add tool/result or cached tokens again if included in input/total usage. Use comparable accounting for both runs; for a zero denominator or unavailable/noncomparable counts, report N/A rather than inventing savings. Report per-workload results and trial counts; do not pool raw tokens across model tokenizers.

If using approximate token counts:

```text
estimated_tokens = ceil(characters / 4)
```

Mark estimates as approximate.

### 6. Report Result

```markdown
Result: <pass/fail/unverified>

Savings:
- Input: <pct>
- Output: <pct>
- Net: <pct>

Quality:
- Baseline: <score>
- Candidate: <score>

Per-model/workload evidence: <case results, recall/false positives, completion, validation, clarification/tool calls, latency/cost, trial count>
Decision: <adopt / revise / reject / defer>
Main reason: <short reason>
```

## Common Task Set

Use a mix of common agent workloads:

1. Explain a React render bug
2. Debug auth token expiry logic
3. Review a PR for security issues
4. Summarize a repo audit
5. Draft a focused implementation plan
6. Fix a Dockerfile or CI failure
7. Explain rebase vs merge for an experienced developer
8. Create a compact handoff after a long task
9. Compress a project memory file
10. Write release-blocker findings from logs

## Pass Criteria

A token-efficiency prompt is production-worthy when:

- Routine-task output reduction target ≥ 30% (for compression experiments; report separately from evidence-completeness improvements)
- Routine-task net token reduction target ≥ 20% when input/tool tokens are included; no claimed savings without measured totals
- No safety-critical quality drop
- Average quality drop ≤ 0.5 points
- No increased hallucination rate; no missed material defects or validation/scope regressions
- Required citations/validation preserved
- Users can act on the answer without avoidable follow-up; necessary authorization or missing-input questions are not failures

## Failure Criteria

Reject or revise if:

- It omits important risks
- It hides uncertainty
- It removes citations or validation
- It produces terse but ambiguous output
- It changes technical meaning
- It performs worse on small/local models for a proposed cross-model default (runtime-specific opt-ins require evidence on their intended runtime)
- It requires a model-specific hidden behavior to work

## Expected Output

A compact benchmark report with savings, quality, and adoption decision.

## Copy-Paste Skill Prompt

```text
Measure token-efficiency impact for this agent/prompt/skill. Compare baseline vs candidate under the same model, settings, tools, task text, and context.

For each task, record input tokens, output tokens, tool calls, tool/result tokens if available, the counting method used, quality score from 1-5, and notes. Prefer provider usage metadata, then a native or compatible tokenizer; if none is available, estimate tokens as ceil(characters / 4) and mark approximate.

Calculate input_saved_pct, output_saved_pct, and net_saved_pct. Score quality separately; candidate passes only if quality is no more than 0.5 points below baseline, and safety/production tasks must match or exceed baseline quality.

Apply the cross-model evaluation hard gates and report per-model, per-workload completion, defect recall/false positives, validation, unnecessary clarification/tool calls, latency/cost when observable, and missing runs. Do not treat unexecuted trials as passes. Return a compact report: pass/fail/unverified, savings, baseline quality, candidate quality, adopt/revise/reject decision, and the main reason.
```
