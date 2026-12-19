import pytest

from app import create_app


@pytest.fixture()
def client(monkeypatch):
    for k in ("WATSONX_APIKEY", "WATSONX_URL", "WATSONX_PROJECT_ID"):
        monkeypatch.delenv(k, raising=False)
    return create_app().test_client()


def test_health(client):
    assert client.get("/api/health").get_json()["status"] == "ok"


def test_index_served(client):
    assert b"JanSahayak" in client.get("/").data


@pytest.mark.parametrize("lang", ["en", "hi", "te"])
def test_meta_in_each_language(client, lang):
    data = client.get(f"/api/meta?lang={lang}").get_json()
    assert data["lang"] == lang and len(data["fields"]) == 13


def test_unknown_language_falls_back_to_english(client):
    assert client.get("/api/meta?lang=xx").get_json()["lang"] == "en"


def test_check_endpoint(client):
    r = client.post("/api/check", json={"lang": "hi", "profile": {"occupation": "street_vendor"}})
    data = r.get_json()
    assert any(s["id"] == "pm_svanidhi" for s in data["eligible"])


def test_check_with_bad_body(client):
    assert client.post("/api/check", data="not json").status_code == 200


def test_explain_uses_template_without_watsonx(client):
    r = client.post("/api/explain", json={"scheme_id": "pm_svanidhi", "lang": "en",
                                          "profile": {"occupation": "street_vendor"}})
    data = r.get_json()
    assert data["source"] == "template" and "PM SVANidhi" in data["text"]


def test_explain_unknown_scheme(client):
    assert client.post("/api/explain", json={"scheme_id": "nope"}).status_code == 404
