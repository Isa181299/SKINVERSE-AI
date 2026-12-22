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


def test_catalogue_empty_until_real_products_are_verified():
    import app.catalog as catalog

    assert catalog.PRODUCT_CATALOGUE == []
    assert list_catalogue_products() == []


def test_catalogue_api_returns_empty_list_until_products_are_verified():
    from fastapi.testclient import TestClient
    from app.main import app

    with TestClient(app) as client:
        response = client.get("/api/v1/catalogue?market=peru")
    assert response.status_code == 200
    assert response.json() == []


def test_catalogue_api_validates_filters_and_pagination():
    from fastapi.testclient import TestClient
    from app.main import app

    with TestClient(app) as client:
        invalid_market = client.get("/api/v1/catalogue?market=moon")
        invalid_limit = client.get("/api/v1/catalogue?limit=500")
    assert invalid_market.status_code == 422
    assert invalid_limit.status_code == 422
