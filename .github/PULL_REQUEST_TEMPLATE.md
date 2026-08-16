# Task submission: <task-name>

**Linked proposal issue:** #

## Summary

<!-- One paragraph: what the agent must improve, and how success is measured. -->

## Difficulty rationale

<!-- Why do you believe frontier agents solve this 10-20% of the time? Agent run logs welcome. -->

## Author checklist (mirrors rubrics/implementation-rubric.toml)

- [ ] `harbor run -p tasks/<name> -a oracle` scores **1.0**
- [ ] `harbor run -p tasks/<name> -a nop` scores **0.0**
- [ ] All package versions pinned; no unpinned network access at verify time
- [ ] Repeated oracle runs produce identical scores (seeds fixed)
- [ ] `instruction.md` states the success threshold and does not leak the solution
- [ ] Verifier is tamper-proof (pristine scoring copies live in `tests/`, not trusted from the agent environment)
- [ ] The task involves measurable improvement of an agent-facing artifact
- [ ] `task.toml` metadata complete (name, description, authors, keywords, category, difficulty)

## Disclosures (required)

- **Provenance / prior use:** <!-- where this task came from; any prior publication or use in another benchmark, e.g. TB-Science -->
- **Conflicts of interest:** <!-- or "none" -->
- **Relevant background:** <!-- 1-2 lines -->

## Review sign-offs (filled by reviewers)

- [ ] Domain review — scenario is real and correctly specified
- [ ] Technical review — CI green, implementation rubric satisfied
- [ ] Bar-raiser approval
