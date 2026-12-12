"""Export terms.csv to JSONL (one term per line) for ML / NLP pipelines.

Usage: python scripts/export_jsonl.py [terms.csv] [out.jsonl] [--reviewed-only]
"""
import csv
import json
import sys


def export(src="data/terms.csv", dst="terms.jsonl", reviewed_only=False):
    n = 0
    with open(src, newline="", encoding="utf-8") as fh, open(dst, "w", encoding="utf-8") as out:
        for row in csv.DictReader(fh):
            if reviewed_only and row["status"] != "reviewed":
                continue
            rec = {"id": row["id"], "en": row["en"], "bn_common": row["bn_common"],
                   "category": row["category"], "status": row["status"]}
            if row["bn_formal"]:
                rec["bn_formal"] = row["bn_formal"]
            if row["notes"]:
                rec["notes"] = row["notes"]
            out.write(json.dumps(rec, ensure_ascii=False) + "\n")
            n += 1
    return n


if __name__ == "__main__":
    args = [a for a in sys.argv[1:] if not a.startswith("--")]
    n = export(*args[:2], reviewed_only="--reviewed-only" in sys.argv)
    print(f"Wrote {n} terms")
