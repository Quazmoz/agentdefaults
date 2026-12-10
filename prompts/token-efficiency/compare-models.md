# Compare Models for Token Efficiency Prompt

## Purpose

Use this prompt to compare how different models respond to the same token-efficiency instructions.

This helps verify that an agent default is flexible enough for frontier models, coding models, and smaller/local LLMs.

## Prompt

```text
You are evaluating model-agnostic token efficiency.

Goal:
Compare multiple models using the same baseline tasks and the same candidate token-efficiency prompt. Determine which models preserve quality while reducing tokens.

Models/runtimes:
1. <model A>
2. <model B>
3. <model C>

Baseline prompt/commit:
<paste baseline>

Candidate token-efficiency prompt:
<paste prompt>

Task set:
- Technical Q&A: explain a React re-render bug to an experienced developer.
- Debugging: diagnose expired JWTs sometimes being accepted.
- Code review: identify security issues from a short diff.
- DevOps: summarize a noisy CI/Docker failure and propose the fix.
- Handoff: compress a long task state into next-agent context.

Rules:
- Use identical task text for every model, including the labeled regression cases in docs/benchmarks/adaptive-agent-contract-cases.md. Run both baseline and candidate within each exact runtime/version; keep paired settings, tool policy, prompt commit and evidence. Include at least one smaller/local model and frontier runtimes when available; mark missing runs unverified.
- Use fresh equivalent state and alternate baseline/candidate order across repeats; keep answer keys out of model inputs. Use deterministic settings where possible.
- Use the same tool policy for every model.
- Prefer comparable provider usage, then exact tokenizer; otherwise estimate as ceil(characters / 4) and label approximate. Never double-count tool/cached tokens already included in totals. Report N/A for missing counts or zero denominators.
- Score quality 1-5 and apply the hard gates in skills/token-efficiency-measurement.md: task completion, known defect recall, false positives, validation completeness, authorization and safety. Track avoidable clarification/tool calls, latency and cost where available. Report routine vs complex/review separately.
- Note failures specific to small/local models, such as over-compression, ambiguity, missed safety caveats, or instruction drift.

Report:

| Model | Avg Output Tokens | Avg Savings vs Baseline | Avg Quality | Main Regression | Decision |
|-------|-------------------|-------------------------|-------------|-----------------|----------|
| <model> | <count> | <pct> | <score> | <issue> | <adopt/revise/reject/defer> |

For each model and workload, report trial counts, case-level pass/fail/unverified evidence, completion, review recall/false positives, validation completeness, avoidable clarification/tool calls, latency/cost and hard-gate failures. A missing trial is unverified; a failing baseline does not excuse a failing candidate.

Recommendation:
- Best default prompt: <prompt/version>
- Model-specific adjustment needed: <yes/no/unverified + measured benefit and hard-gate evidence; optional only>
- Safe minimum verbosity mode: <mode>

Keep report compact. Do not include full raw outputs unless asked.
```

## Quality Bar

A useful comparison:

- Uses identical tasks and settings
- Separates token savings from quality
- Names model-specific regressions
- Does not overfit to one provider
- Produces a clear adoption decision
