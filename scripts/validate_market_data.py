"""Validate cached market data. Usage: python scripts/validate_market_data.py"""

import csv
import json
import math
import sys
from datetime import date

from market_data_config import DATASETS, METADATA, PROCESSED

REQUIRED_METADATA = [
    "instrument", "provider", "symbol", "date_range", "downloaded_at", "frequency",
    "timezone", "currency", "price_adjustment", "license",
]


def validate_rows(name, columns, rows):
    """Return a list of problems; an empty list means the data is acceptable."""
    problems = []
    if columns != DATASETS[name]["columns"]:
        problems.append(f"unexpected columns {columns}")
    if len(rows) < DATASETS[name]["min_rows"]:
        problems.append(f"only {len(rows)} rows, expected at least {DATASETS[name]['min_rows']}")

    keys = [int(r[0]) if columns[0] == "open_time_ms" else r[0] for r in rows]
    if len(set(keys)) != len(keys):
        problems.append("duplicate timestamps")
    if keys != sorted(keys):
        problems.append("timestamps not in ascending order")

    for row in rows:
        if columns[0] == "date":
            try:
                date.fromisoformat(row[0])
            except ValueError:
                problems.append(f"bad date {row[0]!r}")
        try:
            values = dict(zip(columns[1:], map(float, row[1:]), strict=True))
        except ValueError:
            problems.append(f"missing or non-numeric value at {row[0]}")
            continue
        if not all(math.isfinite(v) for v in values.values()):
            problems.append(f"non-finite value at {row[0]}")
        if any(v <= 0 for k, v in values.items() if k != "volume"):
            problems.append(f"non-positive price at {row[0]}")
        if values.get("volume", 0) < 0:
            problems.append(f"negative volume at {row[0]}")
        if "high" in values:
            top = max(values["open"], values["close"], values["low"])
            bottom = min(values["open"], values["close"], values["high"])
            if values["high"] < top - 1e-3 or values["low"] > bottom + 1e-3:
                problems.append(f"high/low inconsistent with open/close at {row[0]}")
    return problems


def validate_file(name):
    path, meta_path = PROCESSED / f"{name}.csv", METADATA / f"{name}.json"
    if not path.exists() or not meta_path.exists():
        return ["dataset or metadata missing; run scripts/download_market_data.py"]
    with open(path, newline="", encoding="utf-8") as handle:
        columns, *rows = csv.reader(handle)
    problems = validate_rows(name, columns, rows)
    metadata = json.loads(meta_path.read_text(encoding="utf-8"))
    problems += [f"metadata missing {key}" for key in REQUIRED_METADATA if not metadata.get(key)]
    if metadata.get("rows") != len(rows):
        problems.append("metadata row count does not match file")
    return problems


def main():
    failed = False
    for name in DATASETS:
        problems = validate_file(name)
        failed = failed or bool(problems)
        print(f"{name}: {'OK' if not problems else 'FAILED - ' + '; '.join(problems[:5])}")
    return 1 if failed else 0


if __name__ == "__main__":
    sys.exit(main())