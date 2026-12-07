#!/usr/bin/env python3
"""Estimate English-to-Japanese translation fees from source word count."""

from __future__ import annotations

import argparse
import json
import math
import re
import sys
from pathlib import Path

WORD_PATTERN = re.compile(r"[A-Za-z0-9]+(?:['’-][A-Za-z0-9]+)*")


def count_words(text: str) -> int:
    """Count English words, keeping hyphenated and apostrophized forms together."""
    return len(WORD_PATTERN.findall(text))


def estimate(words: int, rate: float = 0.05, minimum: float = 25.0, capacity: int = 2000) -> dict:
    """Return fee and turnaround estimates for a source word count."""
    if words < 0:
        raise ValueError("words must not be negative")
    if rate < 0 or minimum < 0:
        raise ValueError("rate and minimum must not be negative")
    if capacity <= 0:
        raise ValueError("capacity must be positive")

    fee = 0.0 if words == 0 else max(minimum, words * rate)
    days = 0 if words == 0 else math.ceil(words / capacity)
    return {
        "source_words": words,
        "rate_usd_per_word": rate,
        "minimum_fee_usd": minimum,
        "capacity_words_per_business_day": capacity,
        "estimated_fee_usd": round(fee, 2),
        "estimated_business_days": days,
    }


def main() -> int:
    parser = argparse.ArgumentParser(
        description="Estimate an English-to-Japanese translation fee."
    )
    parser.add_argument("file", nargs="?", help="UTF-8 text file; omit to read stdin")
    parser.add_argument("--rate", type=float, default=0.05, help="USD per source word")
    parser.add_argument("--minimum", type=float, default=25.0, help="minimum fee in USD")
    parser.add_argument("--capacity", type=int, default=2000, help="words per business day")
    parser.add_argument("--json", action="store_true", help="print JSON")
    args = parser.parse_args()

    text = Path(args.file).read_text(encoding="utf-8") if args.file else sys.stdin.read()
    result = estimate(count_words(text), args.rate, args.minimum, args.capacity)

    if args.json:
        print(json.dumps(result, ensure_ascii=False, indent=2))
    else:
        print("English-to-Japanese translation estimate")
        print(f"Source words: {result['source_words']:,}")
        print(f"Rate: ${result['rate_usd_per_word']:.3f} / word")
        print(f"Minimum fee: ${result['minimum_fee_usd']:,.2f}")
        print(f"Estimated fee: ${result['estimated_fee_usd']:,.2f}")
        print(f"Estimated turnaround: {result['estimated_business_days']} business day(s)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
