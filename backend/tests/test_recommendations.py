from fastapi.testclient import TestClient

from app.main import app
from app.recommendations import build_recommendations


def test_recommendations_include_core_routine_and_safety_boundary():
    result = build_recommendations({
        "locale": "en",
        "goal": "hydration",
        "skin_feel": "dry",
        "sensitivity": "sometimes",
        "routine": "none",
    })
    steps = {item["step"] for item in result["recommendations"]}
    assert {"cleanse", "moisturize", "sun_protection", "sensitivity"} <= steps
    assert "not a diagnosis" in result["safety_note"].lower()


def test_recommendations_support_spanish():
    result = build_recommendations({
        "locale": "es",
        "goal": "simple",
        "skin_feel": "combination",
        "sensitivity": "rarely",
        "routine": "none",
    })
    assert result["title"] == "Tu punto de partida para una rutina"
    assert "diagnóstico" in result["safety_note"].lower()


def test_recommendation_api_rejects_unknown_profile_values():
    with TestClient(app) as client:
        response = client.post("/api/v1/recommendations", json={
            "locale": "es",
            "goal": "diagnose_acne",
            "skin_feel": "dry",
            "sensitivity": "rarely",
            "routine": "basic",
        })
    assert response.status_code == 422


def test_recommendation_api_returns_non_diagnostic_guidance():
    with TestClient(app) as client:
        response = client.post("/api/v1/recommendations", json={
            "locale": "es",
            "goal": "simple",
            "skin_feel": "combination",
            "sensitivity": "rarely",
            "routine": "none",
        })
    assert response.status_code == 200
    body = response.json()
    assert body["title"]
    assert body["recommendations"]
    assert "no es un diagnóstico" in body["safety_note"].lower()


def test_selection_criteria_are_explainable_and_localized():
    dry = build_recommendations({
        "locale": "en", "goal": "hydration", "skin_feel": "dry",
        "sensitivity": "rarely", "routine": "basic",
    })
    oily = build_recommendations({
        "locale": "en", "goal": "simple", "skin_feel": "oily",
        "sensitivity": "rarely", "routine": "basic",
    })
    spanish = build_recommendations({
        "locale": "es", "goal": "hydration", "skin_feel": "dry",
        "sensitivity": "sometimes", "routine": "basic",
    })

    dry_moisturizer = next(item for item in dry["recommendations"] if item["step"] == "moisturize")
    oily_moisturizer = next(item for item in oily["recommendations"] if item["step"] == "moisturize")
    spanish_moisturizer = next(item for item in spanish["recommendations"] if item["step"] == "moisturize")

    assert "richer" in dry_moisturizer["selection_criteria"].lower()
    assert "lightweight" in oily_moisturizer["selection_criteria"].lower()
    assert "textura" in spanish_moisturizer["selection_criteria"].lower()
    english_sunscreen = next(item for item in dry["recommendations"] if item["step"] == "sun_protection")
    spanish_sunscreen = next(item for item in spanish["recommendations"] if item["step"] == "sun_protection")
    assert "water resistance" in english_sunscreen["selection_criteria"].lower()
    assert "resistencia al agua" in spanish_sunscreen["selection_criteria"].lower()
    assert all(item["selection_criteria"] for item in dry["recommendations"])


def test_recommendation_api_exposes_selection_criteria():
    with TestClient(app) as client:
        response = client.post("/api/v1/recommendations", json={
            "locale": "es", "goal": "simple", "skin_feel": "oily",
            "sensitivity": "rarely", "routine": "none",
        })
    assert response.status_code == 200
    items = response.json()["recommendations"]
    assert all(item["selection_criteria"] for item in items)
    assert all(item["selection_sources"] for item in items)
    assert all(item["selection_limitations"] for item in items)
    assert all(
        source["reviewed_at"] == "2026-12-22"
        for item in items for source in item["selection_sources"]
    )


def test_recommendations_include_traceable_knowledge_sources():
    result = build_recommendations({
        "locale": "en", "goal": "simple", "skin_feel": "unsure",
        "sensitivity": "unsure", "routine": "none",
    })
    for item in result["recommendations"]:
        assert item["criterion_id"]
        assert item["selection_sources"]
        assert item["knowledge_reviewed_at"] == "2026-12-22"
        assert item["selection_limitations"]
        assert all(source["name"] and source["url"].startswith("https://")
                   for source in item["selection_sources"])


def test_sunscreen_criterion_covers_all_three_label_features_in_both_locales():
    for locale, expected in [
        ("en", ("broad-spectrum", "spf 30", "water resistance")),
        ("es", ("amplio espectro", "spf 30", "resistencia al agua")),
    ]:
        result = build_recommendations({
            "locale": locale, "goal": "simple", "skin_feel": "unsure",
            "sensitivity": "unsure", "routine": "none",
        })
        sunscreen = next(
            item for item in result["recommendations"]
            if item["step"] == "sun_protection"
        )
        guidance = sunscreen["selection_criteria"].lower()
        assert all(term in guidance for term in expected)
        assert len(sunscreen["selection_sources"]) >= 2


def test_sensitive_skin_guidance_is_cautious_and_non_diagnostic():
    result = build_recommendations({
        "locale": "es", "goal": "simple", "skin_feel": "unsure",
        "sensitivity": "often", "routine": "none",
    })
    sensitive = next(
        item for item in result["recommendations"] if item["step"] == "sensitivity"
    )
    assert "no garantiza" in sensitive["selection_criteria"].lower()
    assert "no es una evaluación" in sensitive["selection_limitations"].lower() or (
        "diagnóstico" in sensitive["selection_limitations"].lower()
    )


def test_unsure_skin_feel_uses_neutral_moisturizer_criterion():
    result = build_recommendations({
        "locale": "en", "goal": "hydration", "skin_feel": "unsure",
        "sensitivity": "unsure", "routine": "basic",
    })
    moisturizer = next(
        item for item in result["recommendations"] if item["step"] == "moisturize"
    )
    assert moisturizer["criterion_id"] == "moisturizer.basic"
    assert "texture you are comfortable" in moisturizer["selection_criteria"]


def test_hydration_goal_does_not_override_reported_oily_skin():
    result = build_recommendations({
        "locale": "en", "goal": "hydration", "skin_feel": "oily",
        "sensitivity": "unsure", "routine": "basic",
    })
    moisturizer = next(
        item for item in result["recommendations"] if item["step"] == "moisturize"
    )
    assert moisturizer["criterion_id"] == "moisturizer.texture.oily"
    assert "lightweight" in moisturizer["selection_criteria"].lower()
