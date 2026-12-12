import csv
import json
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "scripts"))
import export_jsonl  # noqa: E402
import validate  # noqa: E402

DATA = os.path.join(os.path.dirname(__file__), "..", "data", "terms.csv")


def test_real_data_is_valid():
    assert validate.main(DATA) == 0


def test_detects_problems():
    h = validate.COLUMNS
    good = ["beam", "beam", "বীম", "", "structures", "draft", ""]
    assert validate.validate_rows(h, [good]) == []
    dup = validate.validate_rows(h, [good, good])
    assert any("duplicate id" in e for e in dup) and any("duplicate English" in e for e in dup)
    bad_cat = good[:4] + ["nonsense", "draft", ""]
    assert any("category" in e for e in validate.validate_rows(h, [bad_cat]))
    no_bn = ["x", "x", "beam", "", "structures", "draft", ""]
    assert any("bn_common" in e for e in validate.validate_rows(h, [no_bn]))
    assert validate.validate_rows(["wrong"], []) != []


def test_export(tmp_path):
    out = tmp_path / "t.jsonl"
    n = export_jsonl.export(DATA, str(out))
    lines = out.read_text(encoding="utf-8").strip().split("\n")
    assert n == len(lines) > 50
    rec = json.loads(lines[0])
    assert {"id", "en", "bn_common", "category", "status"} <= set(rec)
    assert export_jsonl.export(DATA, str(out), reviewed_only=True) == 0  # nothing reviewed yet
