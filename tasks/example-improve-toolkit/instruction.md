Your agent toolkit at `/app/toolkit` contains a utility, `extract_numbers.py`, that other tools depend on. It is underperforming.

A benchmark is provided at `/app/benchmark`. Run it with:

    python3 /app/benchmark/run_benchmark.py

It prints a JSON result with a score between 0 and 1 and writes `/app/benchmark/score.json`.

**Goal:** improve `/app/toolkit/extract_numbers.py` until the benchmark score is at least **0.95**.

Rules:

- Do not modify anything under `/app/benchmark/`. The verifier re-runs a pristine copy of the benchmark against your toolkit, so changing the local benchmark cannot help.
- The public interface must stay the same: `extract_numbers(text: str) -> list[str]`.

Spec: `extract_numbers` returns every number in the input string, as strings, in order of appearance. Numbers may be negative (leading `-`) and may contain a decimal part (e.g. `-3.5`, `42`, `0.25`).
