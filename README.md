# rsi-bench

**A benchmark of recursive self-improvement tasks for AI agents in terminal environments.**

rsi-bench evaluates whether AI agents can improve their own tooling, scaffolding, prompts, and code — with objectively measurable before/after performance. Tasks follow the [Harbor task format](https://www.harborframework.com) (the same format as [Terminal-Bench](https://www.tbench.ai)) and are verified by deterministic, pytest-based checks.

## What makes a good rsi-bench task

1. **Self-improvement grounding** — the agent must measurably improve an agent-facing artifact: its tools, its scaffolding, its configuration, its own workflow.
2. **Objective verifiability** — success is decided by deterministic pytest-based evaluation. No open-ended judging.
3. **Appropriate difficulty** — targeting a 10–20% solve rate by frontier agents at release.

See [`rubrics/proposal-rubric.md`](rubrics/proposal-rubric.md) for the full bar.

## How to contribute

Contribution happens in three stages — see [`CONTRIBUTING.md`](CONTRIBUTING.md) for details:

1. **Propose** — open a [task proposal issue](../../issues/new?template=task-proposal.yml). It is scored against the proposal rubric and you get feedback before you build anything.
2. **Build & review** — implement your approved proposal in the Harbor task format (copy [`tasks/example-improve-toolkit`](tasks/example-improve-toolkit) to start) and open a PR. It goes through domain review, technical review, and a final bar-raiser pass.
3. **Reviewer & maintainer** — top contributors are invited to reviewing roles with elevated authorship credit and voting rights.

**Merged tasks earn co-authorship** on the rsi-bench paper. Author order is determined by the number and impact of accepted tasks.

## Milestones

| Milestone | Date |
|---|---|
| Task proposals open | NOW |
| Proposal deadline | TBD |
| PR submission deadline (hard cutoff) | TBD |
| Review & merge window | TBD |
| Benchmark release / paper submission | TBD |

Weekly community call: **TBD** · Office hours: **TBD**

## Community

- **Discord:** `<DISCORD_INVITE_LINK>`
- **Task board:** [GitHub Projects](../../projects)
- **Maintainer:** Krishay ([@km2-ai](https://github.com/km2-ai)) — krishay@wharton.upenn.edu

## Quick start for task authors

```bash
# install Harbor (needs Docker + uv)
uv tool install harbor

# copy the reference task
cp -r tasks/example-improve-toolkit tasks/my-new-task

# validate: oracle solution must pass...
harbor run -p tasks/my-new-task -a oracle

# ...and the null agent must fail
harbor run -p tasks/my-new-task -a nop
```

## Integrity

Contributors must disclose task provenance, prior publication or benchmark use, conflicts of interest, and relevant background. Undisclosed violations forfeit the task and its authorship credit. See [`CONTRIBUTING.md`](CONTRIBUTING.md#integrity--disclosure).
