"""Compare independent diamond color and clarity assessments in CSV data, identify discrepancies and invalid entries."""

import argparse
import csv
import json
from collections import Counter

COLORS = tuple("DEFGHIJKLMNOPQRSTUVWXYZ")
CLARITIES = ("FL","IF","VVS1","VVS2","VS1","VS2","SI1","SI2","I1","I2","I3")

def difference(first, second, scale):
    return abs(scale.index(str(first or "").strip().upper()) - scale.index(str(second or "").strip().upper()))

def audit(rows):
    """Audit paired grades; no grades are inferred or certified."""
    output = []
    seen = set()
    counts = Counter()
    for row in rows:
        item = str(row.get("sample_id", "")).strip()
        entry = {"sample_id":item}
        try:
            if not item or item in seen:
                raise ValueError("Missing or duplicate sample_id")
            seen.add(item)
            entry["color_steps"] = difference(row.get("color_a",""),row.get("color_b",""),COLORS)
            entry["clarity_steps"] = difference(row.get("clarity_a",""),row.get("clarity_b",""),CLARITIES)
            entry["status"] = "match" if entry["color_steps"] == entry["clarity_steps"] == 0 else "review"
        except ValueError as exc:
            entry["status"] = "invalid"
            entry["reason"] = str(exc)
        counts[entry["status"]] += 1
        output.append(entry)
    return {"total":len(output), "match":counts["match"], "review":counts["review"], "invalid":counts["invalid"],"rows":output}

def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument("csv_file")
    args=parser.parse_args()
    with open(args.csv_file, encoding="utf-8-sig",newline="") as stream:
        print(json.dumps(audit(csv.DictReader(stream)),indent=2))

if __name__ == "__main__":
    main()
