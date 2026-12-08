"""Zero-dependency CSV column type inference and nullability profiler."""
from __future__ import annotations

import csv
from pathlib import Path


def infer_scalar_type(value: str) -> str:
    s = value.strip()
    if not s or s.lower() in {"null", "none", "na", "n/a"}:
        return "null"
    if s.lower() in {"true", "false"}:
        return "bool"
    try:
        int(s)
        return "int"
    except ValueError:
        pass
    try:
        float(s)
        return "float"
    except ValueError:
        return "str"


def profile_csv(path: str | Path, sample_rows: int = 500) -> dict[str, dict[str, object]]:
    with Path(path).open("r", encoding="utf-8", newline="") as fh:
        reader = csv.DictReader(fh)
        cols: dict[str, set[str]] = {c: set() for c in (reader.fieldnames or [])}
        nullable: set[str] = set()
        for idx, row in enumerate(reader):
            if idx >= sample_rows:
                break
            for col, raw in row.items():
                t = infer_scalar_type(raw or "")
                if t == "null":
                    nullable.add(col)
                else:
                    cols[col].add(t)
        return {
            col: {"types": sorted(types) or ["str"], "nullable": col in nullable}
            for col, types in cols.items()
        }
