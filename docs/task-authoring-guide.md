# Task Authoring Guide

This walks you from approved proposal to merge-ready PR. The reference task at [`tasks/example-improve-toolkit`](../tasks/example-improve-toolkit) implements everything described here — copy it to start.

## Prerequisites

- Docker installed and running
- [uv](https://docs.astral.sh/uv/): `curl -LsSf https://astral.sh/uv/install.sh | sh`
- Harbor: `uv tool install harbor`

## Anatomy of a task

```
tasks/your-task-name/
├── instruction.md          # what the agent is told, in natural language
├── task.toml               # metadata, timeouts, resource specs
├── environment/
│   └── Dockerfile          # the container the agent works in
├── solution/
│   └── solve.sh            # reference ("oracle") solution — proves solvability
└── tests/
    ├── test.sh             # verifier entrypoint; writes /logs/verifier/reward.txt
    └── test_outputs.py     # pytest checks
```

**instruction.md** — the agent's prompt. State the goal, the success threshold, and the rules. Never include hints toward the solution. If the agent could exploit a loophole, close it here *and* in the verifier.

**task.toml** — keep the scaffold's schema (`schema_version = "1.4"`). Fill in `name` (`rsi-bench/<task-name>`), `description`, `authors`, `keywords`, and add `category` and `difficulty` under `[metadata]`. Raise `timeout_sec` only if your task genuinely needs it.

**environment/Dockerfile** — pin the base image (e.g. `python:3.11-slim`, not `python:latest`) and every package version. The agent starts in `WORKDIR`.

**solution/solve.sh** — a script that solves the task from a fresh environment. Harbor's oracle agent runs this to prove the task is solvable. It must be deterministic.

**tests/** — `test.sh` installs pinned test dependencies and runs pytest, then writes `1` or `0` to `/logs/verifier/reward.txt` (the scaffold's version does this already — reuse it). Put your actual checks in `test_outputs.py`.

## The two golden validation commands

```bash
harbor run -p tasks/your-task-name -a oracle   # must score 1.0
harbor run -p tasks/your-task-name -a nop      # must score 0.0
```

Oracle passing proves the task is solvable. The null agent (`nop`) failing proves it isn't trivially passed. CI runs both on your PR.

To watch a real agent attempt it (optional but very informative for difficulty calibration):

```bash
harbor run -p tasks/your-task-name -a claude-code -m <model>
```

## Tamper-proof verification (required)

Assume the agent will modify anything it can reach. Rules:

1. **Never trust scoring code in the agent's environment.** Ship a pristine copy of any benchmark/scorer inside `tests/` and run that (see `example-improve-toolkit/tests/benchmark_ref/`).
2. **Verify outcomes, not traces.** Check the final state/output, not that particular commands were run.
3. **Close the hardcoding loophole.** If the agent could pass by hardcoding expected outputs, add held-out cases that only exist in `tests/`.
4. For fully isolated grading, set `[verifier] environment_mode = "separate"` in `task.toml` to run the verifier in its own container.

## Determinism checklist

- Base image and all packages pinned to exact versions
- No network access needed at verify time (downloads at *build* time are fine if pinned)
- Fixed seeds anywhere randomness exists
- No reliance on wall-clock time, locale, or machine specifics
- Run the oracle twice; scores must be identical

## Difficulty calibration

Target: **10–20% solve rate by frontier agents at release.**

- Too easy: solvable by one obvious command, or the failure is printed verbatim in an error message.
- Right: requires diagnosis, iteration against a feedback signal, and at least one non-obvious insight.
- Too hard: underspecified goals, guessing hidden constants, or verifier stricter than the instruction.

In your PR, briefly explain *why* you believe current agents fail your task (and ideally include an agent run log).

## What the example task demonstrates

`example-improve-toolkit` is intentionally easy (it's documentation, not a benchmark task) but demonstrates every structural requirement: measurable before/after improvement of an agent-facing tool (score 0.4 → ≥0.95), a benchmark the agent can iterate against, a tamper-proof pristine verifier, pinned versions, and oracle/null validation.
