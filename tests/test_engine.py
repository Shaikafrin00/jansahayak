from app import engine


def ids(result, bucket):
    return {s["id"] for s in result[bucket]}


def test_farmer_is_eligible_for_pm_kisan():
    r = engine.check_eligibility({"occupation": "farmer", "is_income_tax_payer": False})
    assert "pm_kisan" in ids(r, "eligible")


def test_income_tax_payer_farmer_is_not_eligible():
    r = engine.check_eligibility({"occupation": "farmer", "is_income_tax_payer": True})
    assert "pm_kisan" in ids(r, "not_eligible")


def test_skipped_answer_becomes_maybe():
    r = engine.check_eligibility({"occupation": "farmer"})
    assert "pm_kisan" in ids(r, "maybe")
    kisan = next(s for s in r["maybe"] if s["id"] == "pm_kisan")
    assert len(kisan["missing"]) == 1


def test_or_group_age_70_qualifies_for_ayushman():
    r = engine.check_eligibility({"age": 72, "is_bpl": False})
    assert "ayushman_bharat" in ids(r, "eligible")


def test_or_group_fails_when_all_branches_fail():
    r = engine.check_eligibility({"age": 40, "is_bpl": False})
    assert "ayushman_bharat" in ids(r, "not_eligible")


def test_stand_up_india_for_woman_entrepreneur():
    r = engine.check_eligibility({"age": 30, "gender": "female", "category": "general",
                                  "occupation": "self_employed"})
    assert "stand_up_india" in ids(r, "eligible")


def test_urban_income_limit():
    base = {"area": "urban", "owns_pucca_house": False}
    assert "pmay_urban" in ids(engine.check_eligibility({**base, "annual_income": 400000}), "eligible")
    assert "pmay_urban" in ids(engine.check_eligibility({**base, "annual_income": 2000000}), "not_eligible")


def test_clean_profile_handles_garbage():
    p = engine.clean_profile({"age": "abc", "gender": "ROBOT", "is_bpl": "yes",
                              "annual_income": -5, "occupation": " Farmer "})
    assert p["age"] is None and p["gender"] is None and p["annual_income"] is None
    assert p["is_bpl"] is True and p["occupation"] == "farmer"


def test_empty_profile_never_crashes_and_nothing_fails():
    r = engine.check_eligibility(None)
    assert r["counts"]["not_eligible"] == 0
    assert sum(r["counts"].values()) == len(engine.load_schemes())


def test_all_schemes_are_fully_translated_and_valid():
    for s in engine.load_schemes():
        for key in ("name", "summary", "benefit"):
            assert set(s[key]) == {"en", "hi", "te"} and all(s[key].values()), (s["id"], key)
        for rule in s["rules"]:
            for leaf in rule.get("any", [rule]):
                assert leaf["field"] in engine.FIELD_SPECS
                assert leaf["op"] in {"eq", "ne", "gte", "lte", "in"}


def test_localised_reasons_in_telugu():
    r = engine.check_eligibility({"occupation": "farmer", "is_income_tax_payer": True}, lang="te")
    kisan = next(s for s in r["not_eligible"] if s["id"] == "pm_kisan")
    assert "ఆదాయపు పన్ను" in kisan["unmet"][0]
