# Contributing to rsi-bench

Thank you for contributing! This guide covers the full path from idea to merged task.

## Overview: the three stages

### Stage 1 — Proposal

1. Open a [task proposal issue](../../issues/new?template=task-proposal.yml). Proposals are cheap; build nothing yet.
2. Your proposal is scored against [`rubrics/proposal-rubric.md`](rubrics/proposal-rubric.md) and you get written feedback.
3. When approved, the issue is labeled `approved-to-build` and you can start implementing.

### Stage 2 — Build & review

1. Copy the reference task: `cp -r tasks/example-improve-toolkit tasks/<your-task-name>`
2. Implement your task (see "Task requirements" below).
3. Validate locally:
   - `harbor run -p tasks/<your-task-name> -a oracle` → must score 1.0
   - `harbor run -p tasks/<your-task-name> -a nop` → must score 0.0
4. Open a pull request. The PR template walks you through the required checklist and disclosures.
5. Your PR goes through three review layers:
   - **Domain review** — is the self-improvement scenario real and correctly specified?
   - **Technical review** — CI green, implementation rubric satisfied, code quality.
   - **Bar-raiser** — final quality pass by the project lead.
6. Iterate collaboratively until merge-ready. **Merged tasks earn contributor status and co-authorship on the rsi-bench paper.**

### Stage 3 — Reviewer & maintainer (optional)

Top contributors are invited to senior reviewing roles: elevated authorship credit, voting rights on approvals and merges, and area-chair eligibility.

## Task requirements

Every task must satisfy the [implementation rubric](rubrics/implementation-rubric.toml). In short:

- **Harbor format** — `instruction.md`, `task.toml`, `environment/Dockerfile`, `solution/solve.sh`, `tests/test.sh` (+ `tests/test_outputs.py`).
- **Oracle passes, null fails** — the reference solution must score 1.0; running no agent must score 0.0.
- **Deterministic** — pin all package versions, no network calls in the verifier, fixed seeds, repeated runs agree.
- **Tamper-proof verification** — the verifier must not trust anything the agent can modify. Ship pristine copies of any scoring code with the tests (see how `example-improve-toolkit` does it).
- **Clear instruction** — `instruction.md` is unambiguous, states the success threshold, and does not leak the solution.
- **Calibrated difficulty** — target a 10–20% frontier-agent solve rate. Not solvable with one obvious command; not impossible.
- **Self-improvement grounding** — the agent improves an agent-facing artifact (tool, scaffold, prompt pipeline, config) with measurable before/after performance.

See [`docs/task-authoring-guide.md`](docs/task-authoring-guide.md) for a full walkthrough.

## Authorship & credit

- **Contributors:** each merged task earns co-authorship on the rsi-bench paper and a listing on the contributors page. Author order is determined by the number and impact of accepted tasks.
- **Reviewers & maintainers:** elevated authorship credit and voting rights on approvals and merges.
- **Area chairs:** lead a task domain; senior authorship eligibility.

## Integrity & disclosure

With every proposal and PR, you must disclose:

- **Provenance** — where the task came from; whether it (or a close variant) has been published or used in another benchmark.
- **Conflicts of interest** — commercial affiliations or incentives relevant to the task.
- **Background** — your relevant qualifications, stated accurately.

The maintainers reserve the right to exclude a task from the benchmark and revoke its authorship credit if disclosure violations surface, including undisclosed prior use in other benchmarks or misleading background statements. Submitting related work to multiple benchmarks is allowed **only if disclosed** in both places.

## Getting help

- Discord: `<DISCORD_INVITE_LINK>` — use `#task-building-help`
- Office hours: see the calendar linked in the README
- Or comment on your proposal issue / PR
