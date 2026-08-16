# Task Proposal Rubric

Each proposal is scored 1–5 on five criteria. **Acceptance bar: average ≥ 3.5 with no criterion below 2.**

## 1. Self-improvement grounding

Does the task reflect a real self-improvement scenario — an agent measurably improving its own tools, scaffolding, prompts, configuration, or workflow?

- **5** — Directly mirrors a self-improvement loop practitioners actually run, with a clear before/after performance metric.
- **3** — Plausible self-improvement framing; metric exists but the scenario is somewhat contrived.
- **1** — Generic coding puzzle with "self-improvement" only in the flavor text.

## 2. Verifiability

Can success be decided fully by deterministic pytest-based checks?

- **5** — Crisp numeric threshold or exact-output check; verifier can be made tamper-proof (pristine scoring copy shipped with tests).
- **3** — Verifiable, but requires care (tolerance windows, multiple acceptable outputs).
- **1** — Requires judgment, open-ended evaluation, or human review.

## 3. Difficulty

Is the task plausibly in the 10–20% frontier-agent solve band?

- **5** — Requires multi-step diagnosis, iteration against a feedback signal, and non-obvious insight; author articulates why current agents fail.
- **3** — Challenging but the path is fairly linear once spotted.
- **1** — Solvable with one or two obvious commands, or effectively impossible / underspecified.

## 4. Novelty

Is this meaningfully different from existing tasks?

- **5** — No overlap with existing rsi-bench tasks or Terminal-Bench/TB-Science tasks; unlikely to be memorized from public solutions.
- **3** — Related to an existing task but exercises a distinct capability.
- **1** — Near-duplicate of an existing task, or the solution is a well-known public artifact.

## 5. Feasibility

Can this be built and run reliably?

- **5** — Standard Docker container, pinned dependencies, no network needed at verify time, modest CPU/memory, runs in minutes.
- **3** — Buildable with effort (large image, GPU desirable but not required, longer runtime).
- **1** — Needs external accounts/APIs at test time, nondeterministic services, or unreasonable resources.

## Required disclosures (not scored, but required for approval)

- Task provenance and prior publication/benchmark history
- Conflicts of interest
- Author background relevant to the task
