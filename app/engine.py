"""Rule-based eligibility engine.

Every scheme in data/schemes.json lists `rules`. A rule is either
  {"field": "age", "op": "gte", "value": 60}
or an OR-group {"any": [rule, rule, ...]}.

For each rule the engine returns PASS, FAIL or UNKNOWN (when the person
skipped that question). A scheme is:
  - not_eligible if any rule FAILS
  - maybe        if nothing fails but something is UNKNOWN
  - eligible     if every rule passes
"""
from __future__ import annotations

import json
import math
from functools import lru_cache
from pathlib import Path

from . import i18n

DATA_FILE = Path(__file__).parent / "data" / "schemes.json"
PASS, FAIL, UNKNOWN = "pass", "fail", "unknown"

FIELD_SPECS = {
    "age": {"type": "number"},
    "gender": {"type": "choice", "options": ["male", "female", "other"]},
    "annual_income": {"type": "number"},
    "occupation": {
        "type": "choice",
        "options": ["farmer", "student", "self_employed", "salaried",
                    "unemployed", "street_vendor", "homemaker", "other"],
    },
    "category": {"type": "choice", "options": ["general", "obc", "sc", "st"]},
    "area": {"type": "choice", "options": ["rural", "urban"]},
    "is_bpl": {"type": "bool"},
    "owns_pucca_house": {"type": "bool"},
    "has_bank_account": {"type": "bool"},
    "is_income_tax_payer": {"type": "bool"},
    "has_lpg": {"type": "bool"},
    "is_pregnant": {"type": "bool"},
    "has_girl_child_under_10": {"type": "bool"},
}

_TRUE = {"true", "yes", "y", "1"}
_FALSE = {"false", "no", "n", "0"}


@lru_cache(maxsize=1)
def load_schemes():
    return json.loads(DATA_FILE.read_text(encoding="utf-8"))


def get_scheme(scheme_id):
    return next((s for s in load_schemes() if s["id"] == scheme_id), None)


def _clean_value(value, spec):
    if value is None or (isinstance(value, str) and not value.strip()):
        return None
    kind = spec["type"]
    if kind == "number":
        if isinstance(value, bool):
            return None
        try:
            num = float(value)
        except (TypeError, ValueError):
            return None
        if math.isnan(num) or math.isinf(num) or num < 0:
            return None
        return int(num) if num.is_integer() else num
    if kind == "choice":
        s = str(value).strip().lower()
        return s if s in spec["options"] else None
    if kind == "bool":
        if isinstance(value, bool):
            return value
        s = str(value).strip().lower()
        if s in _TRUE:
            return True
        if s in _FALSE:
            return False
        return None
    return None


def clean_profile(raw):
    """Validate user input. Anything blank/invalid becomes None (= unknown)."""
    raw = raw if isinstance(raw, dict) else {}
    return {k: _clean_value(raw.get(k), spec) for k, spec in FIELD_SPECS.items()}


def _check(rule, profile):
    if "any" in rule:
        results = [_check(r, profile) for r in rule["any"]]
        if PASS in results:
            return PASS
        if all(r == FAIL for r in results):
            return FAIL
        return UNKNOWN
    value = profile.get(rule["field"])
    if value is None:
        return UNKNOWN
    op, target = rule["op"], rule["value"]
    if op == "eq":
        ok = value == target
    elif op == "ne":
        ok = value != target
    elif op == "gte":
        ok = value >= target
    elif op == "lte":
        ok = value <= target
    elif op == "in":
        ok = value in target
    else:
        raise ValueError(f"Unknown operator: {op}")
    return PASS if ok else FAIL


def evaluate_scheme(scheme, profile):
    unmet, missing, passed = [], [], 0
    for rule in scheme["rules"]:
        status = _check(rule, profile)
        if status == PASS:
            passed += 1
        elif status == FAIL:
            unmet.append(rule)
        else:
            missing.append(rule)
    if unmet:
        overall = "not_eligible"
    elif missing:
        overall = "maybe"
    else:
        overall = "eligible"
    return {"status": overall, "unmet": unmet, "missing": missing,
            "passed": passed, "total": len(scheme["rules"])}


def _localize(scheme, ev, lang):
    return {
        "id": scheme["id"],
        "name": scheme["name"][lang],
        "summary": scheme["summary"][lang],
        "benefit": scheme["benefit"][lang],
        "documents": [i18n.doc_label(d, lang) for d in scheme["documents"]],
        "apply_url": scheme["apply_url"],
        "status": ev["status"],
        "unmet": [i18n.describe_rule(r, lang) for r in ev["unmet"]],
        "missing": [i18n.describe_rule(r, lang) for r in ev["missing"]],
    }


def check_eligibility(raw_profile, lang="en"):
    lang = i18n.normalize_lang(lang)
    profile = clean_profile(raw_profile)
    buckets = {"eligible": [], "maybe": [], "not_eligible": []}
    for scheme in load_schemes():
        ev = evaluate_scheme(scheme, profile)
        buckets[ev["status"]].append(_localize(scheme, ev, lang))
    buckets["maybe"].sort(key=lambda s: len(s["missing"]))
    return {
        "profile": profile,
        **buckets,
        "counts": {k: len(v) for k, v in buckets.items()},
    }
