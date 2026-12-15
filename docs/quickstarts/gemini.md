# Gemini Quickstart

## Purpose

Show how to use AgentDefaults with Gemini-oriented repository instructions.

## Files

```text
GEMINI.md
AGENTS.md
INDEX.md
```

## Use

1. Start with `GEMINI.md`.
2. Read `AGENTS.md` for shared repository rules.
3. Use `ENGINEERING_AGENTS_INDEX.md` for engineering or `INDEX.md` for other tasks if the correct owner is not already known.
4. Select only the task-relevant canonical agent and skills; read the README only for setup.

## Starter Prompt

```text
Use GEMINI.md and AGENTS.md as the instruction layer. Select the smallest correct owning agent and only its relevant skills; return a compact result with validation status.
```

## Validate

```bash
python3 scripts/validate-agentdefaults.py
```
