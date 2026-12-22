from app.catalog import CatalogueProduct, list_catalogue_products


def _product(**overrides):
    values = {
        "id": "demo-cleanser",
        "brand": "Example",
        "name": "Gentle Cleanser",
        "category": "cleanser",
        "markets": ["peru", "international"],
        "ingredients": ["glycerin", "water"],
        "ingredient_source_url": "https://example.com/ingredients",
        "product_source_url": "https://example.com/product",
        "verified_at": "2026-12-22",
        "verification_status": "verified",
        "verification_notes": "Test fixture only; not a real product listing.",
    }
    values.update(overrides)
    return CatalogueProduct(**values)


def test_catalogue_product_requires_provenance_and_verification_status():
    product = _product()
    assert str(product.ingredient_source_url) == "https://example.com/ingredients"
    assert product.verification_status == "verified"


def test_catalogue_filters_market_category_and_search(monkeypatch):
    import app.catalog as catalog

    verified = _product()
    pending = _product(
        id="pending-item",
        name="Pending Serum",
        category="serum",
        verification_status="pending_review",
    )
    monkeypatch.setattr(catalog, "PRODUCT_CATALOGUE", [verified, pending])

    assert [p.id for p in list_catalogue_products(market="peru")] == ["demo-cleanser"]
    assert [p.id for p in list_catalogue_products(category="cleanser")] == ["demo-cleanser"]
    assert [p.id for p in list_catalogue_products(query="glycerin")] == ["demo-cleanser"]
    assert list_catalogue_products(query="pending") == []


def test_seed_catalogue_contains_only_source_reviewed_records():
    import app.catalog as catalog

    assert len(catalog.PRODUCT_CATALOGUE) == 5
    assert all(p.verification_status == "verified" for p in catalog.PRODUCT_CATALOGUE)
    assert all(str(p.ingredient_source_url).startswith("https://") for p in catalog.PRODUCT_CATALOGUE)
    assert {market for p in catalog.PRODUCT_CATALOGUE for market in p.markets} == {
        "peru", "international"
    }


def test_catalogue_api_returns_verified_peru_and_international_products():
    from fastapi.testclient import TestClient
    from app.main import app

    with TestClient(app) as client:
        peru = client.get("/api/v1/catalogue?market=peru")
        international = client.get("/api/v1/catalogue?market=international")
    assert peru.status_code == 200
    assert international.status_code == 200
    assert len(peru.json()) == 4
    assert len(international.json()) == 1
    assert all("peru" in item["markets"] for item in peru.json())
    assert all("international" in item["markets"] for item in international.json())


def test_catalogue_api_validates_filters_and_pagination():
    from fastapi.testclient import TestClient
    from app.main import app

    with TestClient(app) as client:
        invalid_market = client.get("/api/v1/catalogue?market=moon")
        invalid_limit = client.get("/api/v1/catalogue?limit=500")
    assert invalid_market.status_code == 422
    assert invalid_limit.status_code == 422
