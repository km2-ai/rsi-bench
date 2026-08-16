"""Verifier for example-improve-toolkit.

Runs a pristine copy of the benchmark (shipped with the tests, immune to
agent tampering) against the agent's toolkit at /app/toolkit.
"""
import json
import subprocess
import sys
from pathlib import Path

TESTS_DIR = Path(__file__).resolve().parent
PRISTINE_BENCHMARK = TESTS_DIR / "benchmark_ref" / "run_benchmark.py"
TOOLKIT = Path("/app/toolkit/extract_numbers.py")

THRESHOLD = 0.95


def run_pristine_benchmark():
    proc = subprocess.run(
        [sys.executable, str(PRISTINE_BENCHMARK), str(TOOLKIT)],
        capture_output=True, text=True, timeout=60,
    )
    assert proc.returncode == 0, f"benchmark crashed: {proc.stderr}"
    return json.loads(proc.stdout.strip().splitlines()[-1])


def test_toolkit_exists():
    assert TOOLKIT.is_file(), "toolkit utility is missing"


def test_score_meets_threshold():
    result = run_pristine_benchmark()
    assert result["score"] >= THRESHOLD, (
        f"score {result['score']} below required {THRESHOLD} "
        f"({result['passed']}/{result['total']} cases)"
    )
