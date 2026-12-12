"""Validate data/terms.csv. Exit code 1 if any problem is found.

Usage: python scripts/validate.py [path/to/terms.csv]
"""
import csv
import re
import sys

COLUMNS = ["id", "en", "bn_common", "bn_formal", "category", "status", "notes"]
CATEGORIES = {"materials", "structures", "mechanics", "geotechnical", "water",
              "transportation", "surveying", "construction", "environmental"}
STATUSES = {"draft", "reviewed"}
BANGLA = re.compile(r"[ঀ-৿]")
LATIN = re.compile(r"[A-Za-z]")
ID_RE = re.compile(r"^[a-z0-9]+(-[a-z0-9]+)*$")


def validate_rows(header, rows):
    errors = []
    if header != COLUMNS:
        return [f"Header must be exactly: {','.join(COLUMNS)}"]
    ids, ens = set(), set()
    for n, r in enumerate(rows, start=2):
        if len(r) != len(COLUMNS):
            errors.append(f"line {n}: expected {len(COLUMNS)} columns, got {len(r)}")
            continue
        d = dict(zip(COLUMNS, r))
        if not ID_RE.match(d["id"]):
            errors.append(f"line {n}: id {d['id']!r} must be lowercase-with-hyphens")
        if d["id"] in ids:
            errors.append(f"line {n}: duplicate id {d['id']!r}")
        ids.add(d["id"])
        key = d["en"].strip().lower()
        if not key:
            errors.append(f"line {n}: 'en' is empty")
        elif key in ens:
            errors.append(f"line {n}: duplicate English term {d['en']!r}")
        ens.add(key)
        if not BANGLA.search(d["bn_common"]):
            errors.append(f"line {n}: bn_common must contain Bangla script ({d['en']!r})")
        if LATIN.search(d["bn_common"]):
            errors.append(f"line {n}: bn_common should be written fully in Bangla script ({d['bn_common']!r})")
        if d["bn_formal"] and not BANGLA.search(d["bn_formal"]):
            errors.append(f"line {n}: bn_formal must be Bangla script or empty")
        if d["category"] not in CATEGORIES:
            errors.append(f"line {n}: category {d['category']!r} not in {sorted(CATEGORIES)}")
        if d["status"] not in STATUSES:
            errors.append(f"line {n}: status {d['status']!r} not in {sorted(STATUSES)}")
    return errors


def main(path="data/terms.csv"):
    with open(path, newline="", encoding="utf-8") as fh:
        rows = list(csv.reader(fh))
    errors = validate_rows(rows[0], rows[1:]) if rows else ["File is empty"]
    for e in errors:
        print("ERROR:", e)
    print(f"{len(rows) - 1} terms checked, {len(errors)} problem(s).")
    return 1 if errors else 0


if __name__ == "__main__":
    sys.exit(main(*sys.argv[1:2]))
