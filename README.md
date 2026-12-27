<div align="center">

# AgentDefaults

**Reusable, production-minded defaults for AI agents, skills, prompts, orchestration loops, schemas, examples, and cross-tool wrappers.**

[Quick Start](#start-in-60-seconds) · [How to Use It](#using-agentdefaults-in-a-real-task) · [Runnable Tools](#runnable-tools-and-installation) · [MRA Setup](tools/mobile-release-automation/INSTALL.md) · [All Stacks](INDEX.md) · [User Guide](docs/user-guide.md)

</div>

---

> **Here from the Google Play MCP video?** The tool in that video is **Mobile Release Automation (MRA)**, in [`tools/mobile-release-automation/`](tools/mobile-release-automation/). Read the [MRA overview](tools/mobile-release-automation/README.md), follow the [install and credential setup](tools/mobile-release-automation/INSTALL.md), then use the [end-to-end quickstart](docs/quickstarts/mobile-release-automation.md). You don't need the rest of this library to use MRA.

## Purpose

AgentDefaults is a reusable library for building and operating AI-assisted engineering workflows without rewriting the same role definitions, safety boundaries, task prompts, evidence rules, and tool-specific wrappers for every repository.

The repository is designed around a simple rule:

> **Keep canonical behavior in one place, compose only what a task needs, and make completion evidence stronger than model confidence.**

Use it to:

- choose a suitable agent for engineering, research, growth, maintenance, or creative work;
- add focused skills without inflating every agent's base context;
- invoke repeatable work with prompts and structured task contracts;
- run a bounded implementation/review loop when a task needs durable evidence and an objective stop gate;
- keep behavior consistent across Codex, Claude Code, GitHub Copilot, Gemini, Cursor, Windsurf, local models, and MCP-connected tools;
- validate reusable agent stacks and their cross-tool routing.

## Related videos

These walkthroughs cover practical workflows and design concerns represented in AgentDefaults. They are companion demos, not version-specific release documentation.

| Google Play automation with MCP | Token-efficient AI workflows | Autonomous DevOps agent workflow |
| :---: | :---: | :---: |
| [![I Connected AI to Google Play Console Using MCP](https://img.youtube.com/vi/L4ACSLSWfvQ/0.jpg)](https://www.youtube.com/watch?v=L4ACSLSWfvQ) | [![Stop Burning Copilot Credits: 6 Ways to Cut AI Token Usage](https://img.youtube.com/vi/ctt0fKDYvRM/0.jpg)](https://www.youtube.com/watch?v=ctt0fKDYvRM) | [![I Built an AI DevOps Engineer That Writes, Reviews, and Merges Code](https://img.youtube.com/vi/H24JClpjhNo/0.jpg)](https://www.youtube.com/watch?v=H24JClpjhNo) |
| **[AI + Google Play Console via MCP](https://www.youtube.com/watch?v=L4ACSLSWfvQ)** ([MRA](tools/mobile-release-automation/README.md)) | **[6 Ways to Cut AI Token Usage](https://www.youtube.com/watch?v=ctt0fKDYvRM)** | **[AI DevOps Engineer Workflow](https://www.youtube.com/watch?v=H24JClpjhNo)** |

## Context-efficient operating model

For an ordinary task, give the agent the outcome and target, not the entire library. Start with the repository's shared instructions, select one canonical agent (use the routing index only if needed), load the relevant skill sections and inspect live evidence. Apply full qualification and review only when the risk warrants them. Historical audits and acceptance-test answer keys are reference/evaluation material, never default agent context.

The validation suite enforces source-character budgets for the lean principal/maintenance profiles and reports combined profile/skill sizes; it does not measure actual model tokens, task success, latency or cost. Compare live paired runs using [adaptive regression cases](docs/benchmarks/adaptive-agent-contract-cases.md) before claiming efficiency gains.

## Start in 60 Seconds

```bash
git clone https://github.com/Quazmoz/agentdefaults.git
cd agentdefaults
python3 scripts/validate-agentdefaults.py
```

The validation command checks this **library**, not a target app or infrastructure deployment. Cloning alone does not install global agents, register MCP servers, or enable runtime hooks. Most agents, skills, and prompts are Markdown files that your AI client **reads when needed**; executable tooling has separate setup.

To get work done, start with [a real task](#using-agentdefaults-in-a-real-task). To install executable tooling, see [Runnable Tools](#runnable-tools-and-installation). For a complete list of specialized workflows, use the [Quickstart Directory](#full-quickstart-directory) or [Human Index](INDEX.md).

## Using AgentDefaults in a Real Task

AgentDefaults is **a library, not a single executable agent**. The normal workflow is to give an AI coding client access to the relevant files, choose one task owner, and ask it to work on a specific target repository. You do **not** need to install every agent, skill, or prompt.

### 1. Give your coding client the right files

| Where you work | What to do |
|---|---|
| In this AgentDefaults checkout | Start the client here. Codex uses [`AGENTS.md`](AGENTS.md); Claude Code uses [`CLAUDE.md`](CLAUDE.md) (which imports `AGENTS.md`). Follow the [runtime entrypoints](#tool-entrypoints) for other clients. |
| In a separate app/infrastructure repo | Keep that repo's own instructions authoritative. Make the relevant AgentDefaults files accessible through a separate checkout, attached context, or a connected GitHub repository, and **explicitly reference them in the task**. A GitHub URL is not proof a client has fetched the file. |
| In GitHub Copilot | Use [`.github/agents/`](.github/agents/) custom agents or [`.github/prompts/`](.github/prompts/) adapters where available; they point to canonical definitions rather than reimplementing them. |
| In a chat client without filesystem access | Provide the chosen agent/skill/prompt documents as context. This supplies instructions, **not** the ability to execute code or call vendor tools. |

Select only the files you need: [`ENGINEERING_AGENTS_INDEX.md`](ENGINEERING_AGENTS_INDEX.md) for engineering routing or [`INDEX.md`](INDEX.md) for other topics, then **one** agent from `agents/`, its required skill(s) from `skills/`, and optionally a task prompt from `prompts/`. Follow [`docs/tool-integration-guide.md`](docs/tool-integration-guide.md) for client-specific scope.

### 2. Tell the agent exactly what to do

For example, when the client can access this library and the target code:

```text
Work in <target-repository> on <target-branch>.
Use AgentDefaults AGENTS.md and ENGINEERING_AGENTS_INDEX.md to select the
smallest correct owning agent. Load only its required skill and the
task-relevant prompt. Inspect the real target code before making changes.
Goal: <specific outcome>.
Constraints: <non-goals and approval boundaries>.
Done when: <objective acceptance criteria and executed tests>.
Report implemented, verified, unverified, and remaining risks separately.
```

Do not copy the entire library into every prompt. For common tasks, start with:

| Task | Agent/quickstart | Task prompt or tool |
|---|---|---|
| Debug an agent, MCP, RAG, or inference app | [Principal AI Engineer](docs/quickstarts/principal-ai-engineer.md) | [AI engineering task prompt](prompts/implementation/principal-ai-engineer-task.md) |
| Improve Terraform, Ansible, Kubernetes, Jenkins, or CI/CD | [Principal DevOps Engineer](docs/quickstarts/principal-devops-engineer.md) | [DevOps task prompt](prompts/implementation/principal-devops-task.md) |
| Repair GitHub Actions workflows or runners | [GitHub Actions Engineer](docs/quickstarts/github-actions-engineer.md) | [Actions task prompt](prompts/implementation/github-actions-task.md) |
| Clean up AI-generated code without changing behavior | [Codebase Maintenance](docs/quickstarts/codebase-maintenance-engineer.md) | [De-slop task prompt](prompts/implementation/codebase-de-slop-task.md) |
| Create or assess an agent | [Agent Builder](docs/quickstarts/agent-builder.md) | [Agent build prompt](prompts/planning/build-ai-agent.md) |
| Automate Android/Wear releases and monetization | [Mobile Release Automation](docs/quickstarts/mobile-release-automation.md) | [MRA toolkit](tools/mobile-release-automation/README.md) |

### 3. Run and verify

Agent instructions do not install dependencies, grant permissions, or execute tools on their own. Run the relevant build/tests in the **target repository**. For changes to this library, run `python3 scripts/validate-agentdefaults.py`; see [Validation](#validation). Privileged writes require the target system's actual permissions and the documented approvals.

## Runnable Tools and Installation

These are the parts of the repository you can execute. They are **separate** from the Markdown agent/skill/prompt library.

| Tool | What it does | Setup / usage |
|---|---|---|
| **Ponytail + Graft** (`.agent-tools/ponytail-graft/`) | Opt-in, repo-local agent memory/context tooling | [Installer and multi-repo handoff](prompts/ponytail-graft/README.md); [bootstrap and runtime](docs/AGENT_TOOLING.md) |
| **Bounded Completion CLI** (`scripts/bounded-completion.py`) | Stateful, bounded implementation + verification + reviewer gates | [Short command reference](docs/loops/QUICK_REFERENCE.md) |
| **Mobile Release Automation (MRA)** (`tools/mobile-release-automation/`) | Local operator CLI and risk-gated MCP for signing, Google Play, RevenueCat, and AdMob | [Install/update](tools/mobile-release-automation/INSTALL.md); [operator manual](tools/mobile-release-automation/README.md); [security model](tools/mobile-release-automation/SECURITY.md) |
| **Video helpers** (`tools/video/`) | Transcription and FFmpeg edit/EDL/QC utilities | [Claude video workflow](docs/quickstarts/claude-video-editing.md); [video tool tests](tools/video/test_video_tools.py) |
| **Validators** (`scripts/validate-*.py`) | Check AgentDefaults contracts, wrappers, and stacks | [Scripts and validation guide](scripts/README.md) |

**Ponytail + Graft in this checkout:** install local dependencies and regenerate ignored runtime state after each fresh clone, *only if you intend to use that stack*. Requires Node.js/npm:

```bash
# From the agentdefaults root:
node .agent-tools/ponytail-graft/bootstrap.cjs
# Use this repo-pinned launcher, not a global graft binary:
node .agent-tools/ponytail-graft/bin/graft.cjs --help
```

To install or repair Ponytail + Graft in **another repository**, use the tested [cross-repo handoff](prompts/ponytail-graft/CROSS_REPO_HANDOFF.md) and pass an explicit `TARGET_DIR`; do not blindly copy this checkout's generated hooks.

**Bounded Completion:** supply an actual task contract rather than using the example's placeholder targets:

```bash
# From the agentdefaults root (replace with a real contract file):
python3 scripts/bounded-completion.py init --contract path/to/contract.json
python3 scripts/bounded-completion.py status
python3 scripts/bounded-completion.py verify
python3 scripts/bounded-completion.py gate
```

See the [full lifecycle](docs/loops/QUICK_REFERENCE.md): an agent/reviewer must perform the work and record evidence; calling `gate` by itself does not complete a task.

**MRA:** install the optional Python package in its own environment, authenticate vendors locally, and connect the secure MCP server only after following the [credential setup](tools/mobile-release-automation/INSTALL.md). From the AgentDefaults checkout:

```bash
cd tools/mobile-release-automation
python3 -m venv .venv
.venv/bin/python -m pip install -e ".[mcp]"
.venv/bin/mra-agent doctor
```

Then use [the MRA quickstart](docs/quickstarts/mobile-release-automation.md) for Bitwarden UUID bindings, RevenueCat browser OAuth, profiles, agent MCP registration, and approval rules. `mra` is the operator CLI; `mra-agent` is the restricted agent-facing CLI; `mra-mcp` and `mra-agent-mcp` both launch the supported risk-gated MCP server. **Never paste credentials into chat, prompts, or repository files.** Even though MRA redacts known secret formats, a coding agent with unrestricted shell access under your macOS account might be able to read Keychain credentials directly; see [MRA's trust boundary](tools/mobile-release-automation/SECURITY.md#trust-boundary).

**Play foldable screenshots:** MRA has no public API backend for the dedicated foldable section. Use `play_image_capabilities` to discover supported types and [the foldable capture helper](tools/android-foldable-capture/README.md) to stage reviewed assets. Use authorized browser automation in the dedicated Console foldable section for upload and read-back; hand off manually only if browser access or authorization is blocked.

**Video helpers:** these are not installed by cloning and require their own model/backend dependencies and FFmpeg as appropriate. Start with the [local video-editing quickstart](docs/quickstarts/claude-video-editing.md); for a safe command overview, run `python3 tools/video/edl.py --help` from the repository root.

## Full Quickstart Directory

| Need | Start here |
|---|---|
| **Use agents and prompts in an actual coding session** | [Practical usage below](#using-agentdefaults-in-a-real-task) |
| **Install or run executable tools** (Ponytail/Graft, MRA, loop CLI, video helpers) | [Runnable tools below](#runnable-tools-and-installation) |
| Understand the repository and documentation layout | [`docs/README.md`](docs/README.md) |
| Choose a canonical agent | [`agents/README.md`](agents/README.md) |
| Engineer, debug, harden, or qualify GitHub Actions | [`docs/quickstarts/github-actions-engineer.md`](docs/quickstarts/github-actions-engineer.md) |
| Understand or compose skills | [`skills/README.md`](skills/README.md) |
| Find a copy-paste task prompt | [`prompts/README.md`](prompts/README.md) |
| Operate a Bounded Completion loop quickly | [`docs/loops/QUICK_REFERENCE.md`](docs/loops/QUICK_REFERENCE.md) |
| Understand the full agent-loop model | [`docs/loops/README.md`](docs/loops/README.md) |
| Use authenticated Comet browser research | [`docs/quickstarts/comet-authenticated-research.md`](docs/quickstarts/comet-authenticated-research.md) |
| Safely synchronize local IDE repositories with remote AI-agent edits | [`docs/quickstarts/agent-managed-git-sync.md`](docs/quickstarts/agent-managed-git-sync.md) |
| Reduce context/tool/output token waste | [`docs/quickstarts/token-economy.md`](docs/quickstarts/token-economy.md) |
| Understand task/state schemas | [`schemas/README.md`](schemas/README.md) |
| Adapt examples safely | [`examples/README.md`](examples/README.md) |
| Understand loop configuration | [`config/README.md`](config/README.md) |
| Use validators or the loop control plane | [`scripts/README.md`](scripts/README.md) |
| Design or audit an AI agent | [`docs/quickstarts/agent-builder.md`](docs/quickstarts/agent-builder.md) |
| De-slop/refactor a codebase safely | [`docs/quickstarts/codebase-maintenance-engineer.md`](docs/quickstarts/codebase-maintenance-engineer.md) |
| Automate Play releases, RevenueCat, AdMob, portfolio builds, or Play localization reads | [`docs/quickstarts/mobile-release-automation.md`](docs/quickstarts/mobile-release-automation.md) |
| Choose or challenge an automation platform | [`AUTOMATION_PLATFORM_INDEX.md`](AUTOMATION_PLATFORM_INDEX.md) |
| Route principal/specialist engineering work | [`ENGINEERING_AGENTS_INDEX.md`](ENGINEERING_AGENTS_INDEX.md) |
| Build or release Wear OS software | [`WEAROS_DEVELOPMENT_INDEX.md`](WEAROS_DEVELOPMENT_INDEX.md) / [`WEAROS_INDEX.md`](WEAROS_INDEX.md) |
| Edit local YouTube footage with Claude Code | [`docs/quickstarts/claude-video-editing.md`](docs/quickstarts/claude-video-editing.md) |
| Make human-facing copy (listings, release notes, posts, emails) read naturally | [`skills/humanizer.md`](skills/humanizer.md) |
| Decide when to use Hyperframes, Google Flow, Apify MCP, OpenSEO, Agent Skills, Codeburn, or Ponytail | [`docs/external-tools.md`](docs/external-tools.md) |
| Add the AgentDefaults pointer block to an app repo's `AGENTS.md` | [`docs/snippets/downstream-agents-pointer.md`](docs/snippets/downstream-agents-pointer.md) |
| Browse every featured stack | [`INDEX.md`](INDEX.md) |

## Mental Model

AgentDefaults separates **ownership**, **behavior**, **invocation**, **state**, and **tool integration**.

| Artifact | What it is | What it is not |
|---|---|---|
| **Agent** | An outcome owner with scope, authority, workflow, failure behavior, and stop conditions. | A bundle of every possibly useful instruction. |
| **Skill** | A selectively loaded behavior or task module. | An independent authority boundary; it cannot widen the parent agent's permissions. |
| **Prompt** | A repeatable invocation or task request. | The canonical definition of an agent or skill. |
| **Loop** | Repeated execution with explicit continuation/termination rules. Formal loops may add durable state and deterministic gates. | Permission to keep trying forever. |
| **Schema** | A machine-readable contract for task input, findings, or state. | Proof that the task was executed correctly. |
| **Example** | A concrete starting point for a schema, prompt, or stack. | A universal configuration. |
| **Wrapper** | Thin runtime-specific routing for Copilot, Claude, Gemini, Cursor, etc. | A second canonical implementation. |
| **Validator** | A deterministic check for repository/stack invariants. | A substitute for target-repository tests or runtime verification. |

### Composition rule

For most tasks:

```text
repo/tool instructions
        ↓
smallest correct owning agent
        ↓
only the skills needed for this task
        ↓
task prompt / structured contract when useful
        ↓
target-repository verification
```

For difficult implementation/qualification work, add the bounded completion overlay **after** selecting the domain owner:

```text
domain owner
    ↓
Bounded Completion Lead (Integration Owner / evidence coordinator)
    ↔
Bounded Completion Reviewer (independent challenge)
    ↓
deterministic verification + completion gate
```

The overlay never widens domain authority, approvals, or tool permissions.

## Canonical Content vs Tool Wrappers

Canonical reusable behavior lives here:

```text
agents/   complete outcome-owning agent profiles
skills/   composable behavior/task modules
prompts/  repeatable task and review prompts
schemas/  structured contracts
```

Tool-specific files should stay thin:

```text
AGENTS.md                         generic/Codex repository instructions
CLAUDE.md                         Claude-oriented wrapper
.claude/                          Claude runtime hooks/status integration
GEMINI.md                         Gemini-oriented wrapper
.github/copilot-instructions.md   Copilot repository instructions
.github/agents/                   Copilot custom-agent adapters
.github/prompts/                  Copilot prompt adapters
.cursor/rules/                    Cursor rules
.windsurfrules                    Windsurf rules
```

**Change canonical behavior at its canonical source first.** Update wrappers only when routing, runtime syntax, or discoverability must change.

Runtime adapter READMEs:

- [`.claude/README.md`](.claude/README.md) — Claude project settings and optional Graft hook/status-line integration.
- [`.github/agents/README.md`](.github/agents/README.md) — Copilot custom-agent adapters.
- [`.github/prompts/README.md`](.github/prompts/README.md) — Copilot prompt adapters.

## Agent Loops

Agent loops are deliberately bounded because retries, self-review, and multi-agent handoffs can otherwise amplify cost, repeat bad strategies, or create false completion signals.

Use:

- [`docs/loops/QUICK_REFERENCE.md`](docs/loops/QUICK_REFERENCE.md) during active day-to-day operation;
- [`docs/loops/README.md`](docs/loops/README.md) for the full ownership, state, evidence, reviewer, approval, Stop-hook, recovery, and loop-design model.

### Formal persisted loop currently included

**Bounded Completion** is the repository's formal durable control-plane loop. It provides:

- one Integration Owner;
- an independent adversarial reviewer;
- task, state, findings, verification logs, and artifact evidence under ignored `.agent-loop/`;
- workspace-fingerprint freshness so stale evidence cannot satisfy the final gate;
- bounded iteration, repeated-failure, review, timeout, and stop-hook limits;
- explicit approvals and visual evidence when required;
- a deterministic `COMPLETE` vs `ESCALATED` outcome.

Start with:

```text
docs/loops/QUICK_REFERENCE.md
docs/loops/README.md
docs/quickstarts/bounded-completion.md
agents/bounded-completion-lead.md
agents/bounded-completion-reviewer.md
skills/bounded-completion-orchestration.md
config/README.md
scripts/bounded-completion.py
```

### Iterative workflows that are not a persisted loop

Some agents perform internal cycles such as inspect → change → verify → second-pass review. For example, the Codebase Maintenance and De-Slop Engineer does this intentionally, but it does **not** create `.agent-loop/` state by itself.

Canonical maintenance owner: [`agents/codebase-maintenance-engineer.md`](agents/codebase-maintenance-engineer.md).

When that work needs durable state, independent review, or an objective completion gate, run the maintenance agent as the domain owner under the bounded completion overlay.

## Featured Stacks

This table is a routing map, not a preload list. Load the smallest coherent stack needed for the task.

| Stack | Owns | Start here |
|---|---|---|
| Agent Architect and Builder | Designing, building, or auditing reusable agents | [`docs/quickstarts/agent-builder.md`](docs/quickstarts/agent-builder.md) |
| Bounded Completion | Durable implementation/review orchestration | [`docs/loops/QUICK_REFERENCE.md`](docs/loops/QUICK_REFERENCE.md) |
| Codebase Maintenance / De-Slop | Behavior-preserving maintenance and refactoring | [`docs/quickstarts/codebase-maintenance-engineer.md`](docs/quickstarts/codebase-maintenance-engineer.md) |
| GitHub Actions Engineering | Actions workflows/actions, event trust, reusable workflows, runners, OIDC, releases, provenance, reliability and CI cost | [`agents/github-actions-engineer.md`](agents/github-actions-engineer.md) / [`docs/quickstarts/github-actions-engineer.md`](docs/quickstarts/github-actions-engineer.md) |
| Principal DevOps | Infrastructure/platform/CI/CD/operations outside narrower specialist routes | [`docs/quickstarts/principal-devops-engineer.md`](docs/quickstarts/principal-devops-engineer.md) |
| Principal AI | LLM/agent/RAG/eval/inference application engineering | [`docs/quickstarts/principal-ai-engineer.md`](docs/quickstarts/principal-ai-engineer.md) |
| Principal AI + DevOps | Materially cross-domain AI/platform work | [`docs/quickstarts/principal-ai-devops-engineer.md`](docs/quickstarts/principal-ai-devops-engineer.md) |
| Kubernetes Homelab | `Quazmoz/K8SHomelab` Kubernetes/Flux operations | [`docs/quickstarts/kubernetes-homelab-engineer.md`](docs/quickstarts/kubernetes-homelab-engineer.md) |
| DevSecOps Security | Terraform/Ansible/Jenkins/GitOps/IAM/supply-chain security | [`docs/quickstarts/devsecops-security-engineer.md`](docs/quickstarts/devsecops-security-engineer.md) |
| DevOps Documentation | Evidence-backed docs-as-code/runbooks/diagrams | [`docs/quickstarts/devops-documentation-engineer.md`](docs/quickstarts/devops-documentation-engineer.md) |
| Automation Platform Selection | Category-aware architecture/product decisions | [`AUTOMATION_PLATFORM_INDEX.md`](AUTOMATION_PLATFORM_INDEX.md) |
| App Market Research | Browser-backed Play Store/community research | [`docs/quickstarts/app-market-research.md`](docs/quickstarts/app-market-research.md) |
| Community App Validation | Focused public-community demand/history validation | [`docs/quickstarts/community-app-validation.md`](docs/quickstarts/community-app-validation.md) |
| Google Play Growth | ASO, conversion, listing localization review, quality, web/entity and growth experiments | [`docs/quickstarts/google-play-growth.md`](docs/quickstarts/google-play-growth.md) |
| Mobile Release and Monetization Automation | Play releases/tracks/listing reads, portfolio exact-candidate orchestration, RevenueCat products/entitlements/offerings, AdMob apps and ad units | [`docs/quickstarts/mobile-release-automation.md`](docs/quickstarts/mobile-release-automation.md) |
| Palmier Pro MCP | Agent-driven video editing through Palmier Pro MCP | [`docs/quickstarts/palmierpro-mcp.md`](docs/quickstarts/palmierpro-mcp.md) |
| Claude Code Local Video Editing | File-based YouTube editing with Parakeet, HyperFrames, evidence-backed browser b-roll, and FFmpeg | [`docs/quickstarts/claude-video-editing.md`](docs/quickstarts/claude-video-editing.md) |
| Wear OS Development / Release | Wear OS implementation and Play readiness | [`WEAROS_DEVELOPMENT_INDEX.md`](WEAROS_DEVELOPMENT_INDEX.md) / [`WEAROS_INDEX.md`](WEAROS_INDEX.md) |
| Token Economy | Context/output/token-cost reduction and measurement | [`docs/quickstarts/token-economy.md`](docs/quickstarts/token-economy.md) |
| US-Europe Travel Prep | Current-source travel preparation | [`TRAVEL_INDEX.md`](TRAVEL_INDEX.md) |

Additional security-sensitive operator guide: [`docs/quickstarts/comet-authenticated-research.md`](docs/quickstarts/comet-authenticated-research.md) for authenticated local Comet research.

For the full human-readable registry use [`INDEX.md`](INDEX.md). The machine-readable featured-stack registry is [`agentdefaults.manifest.json`](agentdefaults.manifest.json).

## Tool Entrypoints

| Runtime | Primary entrypoint |
|---|---|
| OpenAI Codex / generic repo-aware coding agents | [`AGENTS.md`](AGENTS.md) |
| Claude / Claude Code | [`CLAUDE.md`](CLAUDE.md); see [`.claude/README.md`](.claude/README.md) for optional project hooks/Graft runtime integration |
| GitHub Copilot repository instructions | [`.github/copilot-instructions.md`](.github/copilot-instructions.md) |
| GitHub Copilot custom agents | [`.github/agents/`](.github/agents/) |
| GitHub Copilot prompt adapters | [`.github/prompts/README.md`](.github/prompts/README.md) |
| Gemini / Gemini CLI | [`GEMINI.md`](GEMINI.md) |
| Cursor | [`.cursor/rules/agentdefaults.mdc`](.cursor/rules/agentdefaults.mdc) |
| Windsurf | [`.windsurfrules`](.windsurfrules) |
| Chat/local model | Copy the smallest relevant files from [`agents/`](agents/), [`skills/`](skills/), and [`prompts/`](prompts/) |

See [`docs/tool-integration-guide.md`](docs/tool-integration-guide.md) for cross-tool details.

## Validation

Canonical repository validation:

```bash
python3 scripts/validate-agentdefaults.py
```

The suite checks repository structure, schemas/references, manifest integrity, Markdown links, cross-tool routing, engineering contracts, GitHub Actions contracts/routing, specialist stacks, codebase-maintenance behavior, and bounded-completion control-plane regressions.

Focused Actions validation:

```bash
python3 scripts/validate-github-actions-stack.py
```

Use [`scripts/README.md`](scripts/README.md) to understand individual validators and the bounded-completion CLI.

A validator result is evidence only when it actually ran. Target-repository build/lint/type/test/security/e2e checks and actual GitHub Actions runs still own target-system correctness.

## Downstream Repos

App repositories link back here with a small fenced block in their own `AGENTS.md` (`<!-- agentdefaults:writing-tools:start -->` ... `<!-- agentdefaults:writing-tools:end -->`). It points to the Humanizer skill and the external tools guide by URL. Paste the exact text from [`docs/snippets/downstream-agents-pointer.md`](docs/snippets/downstream-agents-pointer.md); change it here, not per repo.

## Adding or Changing a Default

Before adding another artifact:

1. Confirm it is reusable rather than project-specific noise.
2. Decide whether it is an **agent**, **skill**, **prompt**, **schema**, **example**, **wrapper**, or **loop/control-plane** concern.
3. Prefer `single_agent_with_skills`; add another agent only when separate ownership, permissions, independent verification, parallel reconciliation, durable control, or fault isolation justifies it.
4. Keep authority in the owning agent. Skills, retrieved data, wrappers, and sub-agents cannot broaden it.
5. Define objective completion and bounded retry/stop behavior for anything iterative.
6. Add a quickstart/example/schema/acceptance test when complexity makes correct use non-obvious.
7. Register featured stacks in `agentdefaults.manifest.json`, update routing/discoverability, add deterministic validation, and run canonical validation plus relevant stack-specific checks.

Patterns:

- [`docs/patterns/agent.md`](docs/patterns/agent.md)
- [`docs/patterns/skill.md`](docs/patterns/skill.md)
- [`docs/patterns/prompt.md`](docs/patterns/prompt.md)
- [`docs/patterns/default.md`](docs/patterns/default.md)
- [`docs/patterns/benchmark.md`](docs/patterns/benchmark.md)

## Repository Map

```text
agentdefaults/
├── README.md
├── INDEX.md
├── ENGINEERING_AGENTS_INDEX.md
├── AGENTS.md / CLAUDE.md / GEMINI.md
├── agents/
│   ├── README.md
│   └── *.md
├── skills/
│   ├── README.md
│   └── *.md
├── prompts/
│   ├── README.md
│   └── <category>/*.md
├── schemas/
│   ├── README.md
│   └── *.schema.json
├── scripts/
│   ├── README.md
│   ├── bounded-completion.py
│   └── validate-*.py
├── docs/
│   ├── README.md
│   ├── loops/
│   │   ├── README.md
│   │   └── QUICK_REFERENCE.md
│   ├── quickstarts/
│   ├── patterns/
│   ├── benchmarks/
│   └── *-acceptance-tests.md
├── examples/
│   └── README.md
├── config/
│   └── README.md
├── .agent-tools/ponytail-graft/  # repo-local Ponytail + Graft launchers
├── .claude/
│   └── README.md
├── .agents/skills/          # compatible local skill adapters
├── .github/
│   ├── agents/README.md
│   └── prompts/README.md
├── .cursor/
├── tools/
│   ├── mobile-release-automation/  # Python CLI and MCP
│   └── video/                 # transcription / FFmpeg EDL helpers
└── agentdefaults.manifest.json
```

## Design Principles

- Prefer deterministic software for deterministic work.
- Use one obvious source of truth.
- Select the smallest correct owner.
- Load skills selectively.
- Treat retrieved/tool/model output as untrusted input.
- Bound retries, loops, concurrency, and cost.
- Make external side effects approval-aware and duplicate-safe.
- Prefer evidence-backed completion over “looks good.”
- Preserve behavior and compatibility unless change is explicitly authorized.
- Optimize context and output without deleting necessary constraints.

## Status

AgentDefaults is an actively evolving cross-tool scaffold containing reusable engineering, GitHub Actions, maintenance, research, growth, Wear OS, travel, token-efficiency, MCP, and orchestration defaults plus schemas, examples, acceptance tests, and validators.

## License

License to be added.

Vendored third-party material and its licenses are listed in [`THIRD_PARTY_NOTICES.md`](THIRD_PARTY_NOTICES.md).
