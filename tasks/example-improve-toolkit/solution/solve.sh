#!/bin/bash
set -euo pipefail

cat > /app/toolkit/extract_numbers.py <<'PYEOF'
"""Toolkit utility: extract numbers from text (improved)."""
import re

_NUMBER = re.compile(r"-?\d+(?:\.\d+)?")


def extract_numbers(text: str) -> list[str]:
    return _NUMBER.findall(text)
PYEOF

python3 /app/benchmark/run_benchmark.py
