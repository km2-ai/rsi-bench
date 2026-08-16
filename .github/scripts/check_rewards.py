#!/usr/bin/env python3
"""Check the rewards produced by harbor runs in a jobs directory.

Usage: check_rewards.py <jobs-dir> --expect <0|1>

Scans the jobs directory for reward files (reward.txt / reward.json) that
Harbor collects from each trial's verifier and asserts every reward matches
the expected value. Exits nonzero (failing CI) on any mismatch or if no
rewards are found at all.
"""
import argparse
import json
import sys
from pathlib import Path


def find_rewards(jobs_dir: Path):
    rewards = []
    for p in jobs_dir.rglob("reward.txt"):
        try:
            rewards.append((p, float(p.read_text().strip())))
        except ValueError:
            rewards.append((p, None))
    for p in jobs_dir.rglob("reward.json"):
        try:
            data = json.loads(p.read_text())
            value = data.get("reward", data) if isinstance(data, dict) else data
            rewards.append((p, float(value)))
        except (ValueError, TypeError):
            rewards.append((p, None))
    # Fallback: harbor result files that embed a reward field
    if not rewards:
        for p in jobs_dir.rglob("result*.json"):
            try:
                text = p.read_text()
                data = json.loads(text)
            except (ValueError, OSError):
                continue
            stack = [data]
            while stack:
                node = stack.pop()
                if isinstance(node, dict):
                    if "reward" in node and isinstance(node["reward"], (int, float)):
                        rewards.append((p, float(node["reward"])))
                    stack.extend(node.values())
                elif isinstance(node, list):
                    stack.extend(node)
    return rewards


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("jobs_dir", type=Path)
    parser.add_argument("--expect", type=float, required=True)
    args = parser.parse_args()

    if not args.jobs_dir.is_dir():
        print(f"::error::jobs directory {args.jobs_dir} not found")
        return 1

    rewards = find_rewards(args.jobs_dir)
    if not rewards:
        print(f"::error::no rewards found under {args.jobs_dir}")
        return 1

    failed = False
    for path, value in rewards:
        ok = value is not None and abs(value - args.expect) < 1e-9
        status = "OK" if ok else "FAIL"
        print(f"[{status}] {path}: reward={value} expected={args.expect}")
        if not ok:
            failed = True
    return 1 if failed else 0


if __name__ == "__main__":
    sys.exit(main())
