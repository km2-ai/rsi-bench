"""Benchmark for the number-extraction toolkit utility.

Do not modify this file or cases.json. The verifier runs a pristine copy
of this benchmark, so local modifications cannot affect your score.

Usage: python3 run_benchmark.py [path/to/extract_numbers.py]
"""
import importlib.util
import json
import sys
from pathlib import Path

BENCH_DIR = Path(__file__).resolve().parent
TOOLKIT_PATH = Path(sys.argv[1]) if len(sys.argv) > 1 else Path("/app/toolkit/extract_numbers.py")


def load_toolkit(path):
    spec = importlib.util.spec_from_file_location("extract_numbers_mod", path)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


def main():
    cases = json.loads((BENCH_DIR / "cases.json").read_text())
    mod = load_toolkit(TOOLKIT_PATH)
    passed = 0
    for case in cases:
        try:
            got = list(mod.extract_numbers(case["text"]))
        except Exception:
            got = None
        if got == case["expected"]:
            passed += 1
    score = passed / len(cases)
    result = {"passed": passed, "total": len(cases), "score": round(score, 4)}
    try:
        (BENCH_DIR / "score.json").write_text(json.dumps(result, indent=2))
    except OSError:
        pass
    print(json.dumps(result))


if __name__ == "__main__":
    main()
