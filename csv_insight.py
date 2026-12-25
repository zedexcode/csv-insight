#!/usr/bin/env python3
"""Profile a CSV file using only the standard library."""
import argparse, csv, collections, statistics, sys

def profile(path, top=3):
    with open(path, newline="", encoding="utf-8") as f:
        rows = list(csv.DictReader(f))
    if not rows:
        return {"rows": 0, "columns": []}
    cols = []
    for name in rows[0].keys():
        values = [(r.get(name) or "").strip() for r in rows]
        present = [v for v in values if v != ""]
        nums = []
        for v in present:
            try: nums.append(float(v))
            except ValueError: pass
        col = {"name": name, "missing": len(values)-len(present),
               "unique": len(set(present))}
        if present and len(nums) == len(present):
            col.update(kind="numeric", min=min(nums), max=max(nums),
                       mean=statistics.mean(nums))
        else:
            col.update(kind="text",
                       top=collections.Counter(present).most_common(top))
        cols.append(col)
    return {"rows": len(rows), "columns": cols}

def render(p):
    lines = [f"Rows: {p['rows']}  Columns: {len(p['columns'])}"]
    for c in p["columns"]:
        if c["kind"] == "numeric":
            lines.append(f"- {c['name']}: numeric, missing {c['missing']}, "
                         f"min {c['min']:g}, max {c['max']:g}, mean {c['mean']:.2f}")
        else:
            top = ", ".join(f"{v} ({n})" for v, n in c["top"]) or "none"
            lines.append(f"- {c['name']}: text, missing {c['missing']}, "
                         f"unique {c['unique']}, top: {top}")
    return "\n".join(lines)

if __name__ == "__main__":
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("csv"); ap.add_argument("--top", type=int, default=3)
    a = ap.parse_args()
    print(render(profile(a.csv, a.top)))
