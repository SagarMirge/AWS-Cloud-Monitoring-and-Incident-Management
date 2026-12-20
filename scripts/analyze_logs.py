#!/usr/bin/env python3
"""Count common severity markers in a text application log."""
from collections import Counter
from pathlib import Path
import sys

def main() -> int:
    if len(sys.argv) != 2:
        print(f"Usage: {Path(sys.argv[0]).name} <log-file>")
        return 2

    log_path = Path(sys.argv[1])
    if not log_path.is_file():
        print(f"Log file not found: {log_path}")
        return 1

    counts = Counter()
    examples = {"ERROR": [], "WARNING": []}

    for line_number, line in enumerate(
        log_path.read_text(encoding="utf-8", errors="replace").splitlines(), start=1
    ):
        upper = line.upper()
        for level in ("ERROR", "WARNING", "INFO"):
            if level in upper:
                counts[level] += 1
                if level in examples and len(examples[level]) < 3:
                    examples[level].append((line_number, line.strip()))
                break

    print(f"Log file: {log_path}")
    for level in ("ERROR", "WARNING", "INFO"):
        print(f"{level}: {counts[level]}")

    for level, rows in examples.items():
        if rows:
            print(f"\nSample {level} entries:")
            for number, message in rows:
                print(f"  line {number}: {message}")
    return 0

if __name__ == "__main__":
    raise SystemExit(main())
