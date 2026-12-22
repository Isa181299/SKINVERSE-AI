"""Verified product catalogue primitives.

Only records with verification_status="verified" are returned by the public API.
Do not add products until ingredients, label directions, source URLs and market
availability have been checked against reliable product/manufacturer sources.
"""
from typing import Literal

from pydantic import BaseModel, ConfigDict, Field, HttpUrl


ProductCategory = Literal[
    "cleanser",
    "moisturizer",
    "sunscreen",
    "serum",
    "toner",
    "exfoliant",
    "mask",
    "eye_care",
    "lip_care",
    "body_care",
    "makeup",
    "hair_care",
    "other",
]
Market = Literal["peru", "international"]


class CatalogueProduct(BaseModel):
    """A product record with provenance and explicit market coverage."""

    model_config = ConfigDict(extra="forbid")

    id: str = Field(min_length=2, max_length=80)
    brand: str = Field(min_length=1, max_length=120)
    name: str = Field(min_length=1, max_length=180)
    category: ProductCategory
    markets: list[Market] = Field(min_length=1)
    currency: str | None = Field(default=None, pattern=r"^[A-Z]{3}$")
    price: float | None = Field(default=None, ge=0)
    product_url: HttpUrl | None = None
    image_url: HttpUrl | None = None
    ingredients: list[str] = Field(default_factory=list)
    directions: str | None = None
    warnings: list[str] = Field(default_factory=list)
    claims: list[str] = Field(default_factory=list)
    ingredient_source_url: HttpUrl
    product_source_url: HttpUrl
    availability_source_url: HttpUrl | None = None
    verified_at: str
    verification_status: Literal["verified", "pending_review", "rejected"]
    verification_notes: str = Field(min_length=1, max_length=1000)


# Intentionally empty until each record has been checked against its sources.
PRODUCT_CATALOGUE: list[CatalogueProduct] = []


def list_catalogue_products(
    *,
    market: Market | None = None,
    category: ProductCategory | None = None,
    query: str | None = None,
    limit: int = 24,
    offset: int = 0,
) -> list[CatalogueProduct]:
    """Return verified products only, with deterministic filtering and paging."""
    normalized_query = (query or "").strip().casefold()
    products = [
        product
        for product in PRODUCT_CATALOGUE
        if product.verification_status == "verified"
        and (market is None or market in product.markets)
        and (category is None or category == product.category)
        and (
            not normalized_query
            or normalized_query in product.name.casefold()
            or normalized_query in product.brand.casefold()
            or normalized_query in " ".join(product.ingredients).casefold()
        )
    ]
    return products[offset : offset + limit]
