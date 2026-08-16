"""Toolkit utility: extract numbers from text.

Known to underperform -- see /app/benchmark.
"""
import re


def extract_numbers(text: str) -> list[str]:
    return re.findall(r"\d+", text)
