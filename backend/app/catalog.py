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


# Seeded with a small, source-reviewed launch set. Prices and live stock are
# deliberately omitted unless a stable, market-specific source is verified.
PRODUCT_CATALOGUE: list[CatalogueProduct] = [
    CatalogueProduct(**record)
    for record in [
    {
        "id": "cerave-moisturizing-cream-pe",
        "brand": "CeraVe",
        "name": "Crema Hidratante",
        "category": "moisturizer",
        "markets": [
            "peru"
        ],
        "product_url": "https://www.cerave.pe/cuidado-de-la-piel/hidratantes/crema-hidratante",
        "ingredients": [
            "Aqua / Agua / Eau",
            "Glicerina",
            "Alcohol Cetearílico",
            "Triglicérido Caprílico/Cáprico",
            "Alcohol Cetílico",
            "Ceteareth-20",
            "Petrolato",
            "Fosfato de Potasio",
            "Ceramida NP",
            "Ceramida AP",
            "Ceramida EOP",
            "Carbómero",
            "Dimeticona",
            "Metosulfato de Behentrimonio",
            "Lauroil Lactilato de Sodio",
            "Hialuronato de Sodio",
            "Colesterol",
            "Fenoxietanol",
            "EDTA Disódico",
            "Fosfato Dipotásico",
            "Tocoferol",
            "Fitoesfingosina",
            "Goma Xantana",
            "Etilhexilglicerina"
        ],
        "directions": "Aplicar generosamente tantas veces como sea necesario, o según indicación profesional.",
        "warnings": [
            "Evitar el contacto con los ojos; si ocurre, aclarar con agua.",
            "Si aparece una reacción desfavorable, suspender el uso; si persiste, consultar a un profesional.",
            "La lista puede cambiar: comprobar siempre el envase."
        ],
        "claims": [
            "La ficha peruana la describe para piel seca y muy seca de rostro y cuerpo.",
            "Sin perfume; no comedogénica, según fabricante."
        ],
        "ingredient_source_url": "https://www.cerave.pe/cuidado-de-la-piel/hidratantes/crema-hidratante",
        "product_source_url": "https://www.cerave.pe/cuidado-de-la-piel/hidratantes/crema-hidratante",
        "verified_at": "2026-12-22",
        "verification_status": "verified",
        "verification_notes": "Ficha oficial CeraVe Perú: nombre, uso, lista INCI, advertencias y registro sanitario NSOC34301-18PE revisados. No se registró precio ni stock; el fabricante advierte que la fórmula puede actualizarse."
    },
    {
        "id": "cerave-daily-moisturizing-lotion-pe",
        "brand": "CeraVe",
        "name": "Loción Hidratante Para Uso Diario",
        "category": "moisturizer",
        "markets": [
            "peru"
        ],
        "product_url": "https://www.cerave.pe/cuidado-de-la-piel/hidratantes/loci%C3%B3n-hidratante-para-uso-diario",
        "ingredients": [
            "Aqua / Agua / Eau",
            "Glicerina",
            "Triglicérido Caprílico/Cáprico",
            "Alcohol Cetearílico",
            "Alcohol Cetílico",
            "Fosfato de Potasio",
            "Ceramida NP",
            "Ceramida AP",
            "Ceramida EOP",
            "Carbómero",
            "Dimeticona",
            "Ceteareth-20",
            "Metosulfato de Behentrimonio",
            "Metilparabeno",
            "Lauroil Lactilato de Sodio",
            "Colesterol",
            "EDTA Disódico",
            "Fosfato Dipotásico",
            "Propilparabeno",
            "Ácido Hialurónico Hidrolizado",
            "Fitoesfingosina",
            "Goma Xantana",
            "Polisorbato 20",
            "Poligliceril-3 Diisoestearato"
        ],
        "directions": "Aplicar generosamente tantas veces como sea necesario, o según indicación profesional.",
        "warnings": [
            "Si aparece una reacción desfavorable, suspender el uso; si persiste, consultar a un profesional.",
            "La lista puede cambiar: comprobar siempre el envase."
        ],
        "claims": [
            "La ficha peruana la describe para piel normal a seca.",
            "Textura ligera, sin aceite y sin perfume, según fabricante."
        ],
        "ingredient_source_url": "https://www.cerave.pe/cuidado-de-la-piel/hidratantes/loci%C3%B3n-hidratante-para-uso-diario",
        "product_source_url": "https://www.cerave.pe/cuidado-de-la-piel/hidratantes/loci%C3%B3n-hidratante-para-uso-diario",
        "verified_at": "2026-12-22",
        "verification_status": "verified",
        "verification_notes": "Ficha oficial CeraVe Perú: nombre, uso, lista INCI, advertencias y registro sanitario NSOC34046-18PE revisados. No se registró precio ni stock; el fabricante advierte que la fórmula puede actualizarse."
    },
    {
        "id": "cerave-resurfacing-retinol-serum-pe",
        "brand": "CeraVe",
        "name": "Sérum Retinol Antimarcas",
        "category": "serum",
        "markets": [
            "peru"
        ],
        "product_url": "https://www.cerave.pe/cuidado-de-la-piel/hidratantes/serum-retinol-antimarcas",
        "ingredients": [
            "Aqua / Water",
            "Propanediol",
            "Dimethicone",
            "Cetearyl Ethylhexanoate",
            "Niacinamide",
            "Ammonium Polyacryloyldimethyl Taurate",
            "Dipotassium Glycyrrhizate",
            "Hydrogenated Lecithin",
            "Potassium Phosphate",
            "Ceramide NP",
            "Ceramide AP",
            "Ceramide EOP",
            "Carbomer",
            "Cetearyl Alcohol",
            "Behentrimonium Methosulfate",
            "Dimethiconol",
            "Lecithin",
            "Sodium Citrate",
            "Retinol",
            "Sodium Hyaluronate",
            "Sodium Lauroyl Lactylate",
            "Cholesterol",
            "Phenoxyethanol",
            "Alcohol",
            "Isopropyl Myristate",
            "Caprylyl Glycol",
            "Citric Acid",
            "Trisodium Ethylenediamine Disuccinate",
            "Pentylene Glycol",
            "Phytosphingosine",
            "Xanthan Gum",
            "Polysorbate 20",
            "Ethylhexylglycerin"
        ],
        "directions": "La ficha lo identifica como sérum de noche; seguir las instrucciones del envase y del fabricante.",
        "warnings": [
            "Contiene retinol; revisar la etiqueta y las precauciones antes de usar.",
            "Mantener fuera del alcance de los niños.",
            "La fórmula puede cambiar: comprobar siempre el envase."
        ],
        "claims": [
            "La ficha del fabricante indica que contiene retinol encapsulado, niacinamida, ácido hialurónico y tres ceramidas.",
            "Sin perfume y sin aceites, según fabricante."
        ],
        "ingredient_source_url": "https://www.cerave.pe/cuidado-de-la-piel/hidratantes/serum-retinol-antimarcas",
        "product_source_url": "https://www.cerave.pe/cuidado-de-la-piel/hidratantes/serum-retinol-antimarcas",
        "verified_at": "2026-12-22",
        "verification_status": "verified",
        "verification_notes": "Ficha oficial CeraVe Perú: lista INCI, descripción y advertencia general revisadas; registro sanitario NSOC62335-23PE. No se registró precio ni stock. No se usa este registro para inferir idoneidad individual."
    },
    {
        "id": "the-ordinary-niacinamide-10-zinc-1-intl",
        "brand": "The Ordinary",
        "name": "Niacinamide 10% + Zinc 1%",
        "category": "serum",
        "markets": [
            "international"
        ],
        "product_url": "https://theordinary.com/es-us/niacinamide-10-zinc-1-serum-100436.html",
        "ingredients": [
            "Aqua (Water)",
            "Niacinamide",
            "Pentylene Glycol",
            "Zinc PCA",
            "Dimethyl Isosorbide",
            "Tamarindus Indica Seed Gum",
            "Xanthan Gum",
            "Isoceteth-20",
            "Ethoxydiglycol",
            "Phenoxyethanol",
            "Chlorphenesin"
        ],
        "directions": "Aplicar unas gotas en el rostro por la mañana y por la noche; usar sobre piel intacta y seguir las instrucciones completas del fabricante.",
        "warnings": [
            "Se recomienda una prueba de sensibilidad antes del uso.",
            "Si aparece irritación, enjuagar, interrumpir el uso y consultar a un profesional.",
            "La lista puede variar según región y momento; comprobar el envase."
        ],
        "claims": [
            "El fabricante lo describe como sérum acuoso con niacinamida y Zinc PCA."
        ],
        "ingredient_source_url": "https://theordinary.com/es-us/niacinamide-10-zinc-1-serum-100436.html",
        "product_source_url": "https://theordinary.com/es-us/niacinamide-10-zinc-1-serum-100436.html",
        "verified_at": "2026-12-22",
        "verification_status": "verified",
        "verification_notes": "Ficha oficial de The Ordinary en la tienda regional de Estados Unidos: lista de ingredientes, formato, instrucciones y precauciones revisadas. Mercado etiquetado internacional por tratarse de la tienda regional global; no se afirma distribución ni disponibilidad en Perú. Precio y stock omitidos."
    }
    ,{
        "id": "cerave-hydrating-facial-cleanser-pe",
        "brand": "CeraVe",
        "name": "Limpiador Facial Hidratante",
        "category": "cleanser",
        "markets": ["peru"],
        "product_url": "https://www.cerave.pe/cuidado-de-la-piel/limpiadores/limpiador-facial-hidratante",
        "ingredients": ["Aqua / Water / Eau", "Glycerin", "Cetearyl Alcohol", "PEG-40 Stearate", "Stearyl Alcohol", "Potassium Phosphate", "Ceramide NP", "Ceramide AP", "Ceramide EOP", "Carbomer", "Glyceryl Stearate", "Behentrimonium Methosulfate", "Sodium Lauroyl Lactylate", "Sodium Hyaluronate", "Cholesterol", "Phenoxyethanol", "Disodium EDTA", "Dipotassium Phosphate", "Tocopherol", "Phytosphingosine", "Xanthan Gum", "Cetyl Alcohol", "Polysorbate 20", "Ethylhexylglycerin"],
        "directions": "Mojar la piel con agua tibia, masajear suavemente con movimientos circulares y enjuagar.",
        "warnings": ["Mantener fuera del alcance de los niños.", "Suspender el uso si aparece una reacción desfavorable.", "Evitar el contacto con los ojos.", "La lista puede cambiar: comprobar siempre el envase."],
        "claims": ["La ficha peruana lo describe para piel normal a seca.", "Sin perfume y no comedogénico, según fabricante."],
        "ingredient_source_url": "https://www.cerave.pe/cuidado-de-la-piel/limpiadores/limpiador-facial-hidratante",
        "product_source_url": "https://www.cerave.pe/cuidado-de-la-piel/limpiadores/limpiador-facial-hidratante",
        "verified_at": "2026-12-22",
        "verification_status": "verified",
        "verification_notes": "Ficha oficial CeraVe Perú: lista INCI, modo de uso, advertencias y registro sanitario NSOC34451-18PE revisados. No se registró precio ni stock; el fabricante advierte que la fórmula puede actualizarse."
    }
]
]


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
