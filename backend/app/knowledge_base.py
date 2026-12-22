"""Reviewed, non-brand-specific skincare education references.

This registry is educational, not a clinical decision system. Sources are reviewed
as of 2026-12-22; each criterion records its scope and limitations.
"""

REVIEWED_AT = "2026-12-22"

KNOWLEDGE_BASE = {
    "cleanse": {
        "criterion_id": "cleanse.gentle",
        "category": "cleansing",
        "condition": "all",
        "guidance": {
            "en": "Look for a gentle, non-abrasive rinse-off cleanser with clear directions. Avoid scrubbing.",
            "es": "Busca un limpiador suave, no abrasivo y de enjuague, con instrucciones claras. Evita frotar la piel.",
        },
        "sources": [
            {
                "name": "American Academy of Dermatology — Face washing 101",
                "url": "https://www.aad.org/public/everyday-care/skin-care-basics/care/face-washing-101",
            }
        ],
        "limitations": "Does not identify a cleanser brand or treat a skin condition.",
    },
    "moisturizer_dry": {
        "criterion_id": "moisturizer.texture.dry",
        "category": "moisturizing",
        "condition": "user-reported dry skin or hydration goal",
        "guidance": {
            "en": "Consider a cream or ointment texture if comfortable; richer textures may help with dry-feeling skin. Check directions and warnings.",
            "es": "Considera una textura en crema o ungüento si te resulta cómoda; las texturas más ricas pueden ayudar cuando sientes sequedad. Revisa instrucciones y advertencias.",
        },
        "sources": [
            {
                "name": "American Academy of Dermatology — How to pick the right moisturizer for your skin",
                "url": "https://www.aad.org/public/everyday-care/skin-care-basics/dry/pick-moisturizer",
            }
        ],
        "limitations": "Based only on a self-reported feeling or goal; it does not assess skin or prescribe ingredients.",
    },
    "moisturizer_oily": {
        "criterion_id": "moisturizer.texture.oily",
        "category": "moisturizing",
        "condition": "user-reported oily skin",
        "guidance": {
            "en": "Consider a lightweight gel or lotion texture if you prefer it. Choose for comfort, not claims about changing oil production.",
            "es": "Considera una textura ligera, como gel o loción, si es tu preferencia. Elige por comodidad, no por promesas sobre la producción de grasa.",
        },
        "sources": [
            {
                "name": "American Academy of Dermatology — How to pick the right moisturizer for your skin",
                "url": "https://www.aad.org/public/everyday-care/skin-care-basics/dry/pick-moisturizer",
            }
        ],
        "limitations": "Texture preference is individual; oily skin does not establish a diagnosis or determine a required formula.",
    },
    "moisturizer_basic": {
        "criterion_id": "moisturizer.basic",
        "category": "moisturizing",
        "condition": "no specific texture preference supplied",
        "guidance": {
            "en": "Look for a basic moisturizer with clear directions and a texture you are comfortable using consistently.",
            "es": "Busca una hidratante básica, con instrucciones claras y una textura que te resulte cómoda para usarla con constancia.",
        },
        "sources": [
            {
                "name": "American Academy of Dermatology — Skin care on a budget",
                "url": "https://www.aad.org/public/everyday-care/skin-care-basics/care/skin-care-budget",
            }
        ],
        "limitations": "No specific product, ingredient, or performance claim is endorsed.",
    },
    "sun": {
        "criterion_id": "sun.protection.label",
        "category": "sun protection",
        "condition": "daytime routine",
        "guidance": {
            "en": "Look for broad-spectrum protection, SPF 30 or higher, and water resistance. Follow the label for application and reapplication.",
            "es": "Busca protección de amplio espectro, SPF 30 o superior y resistencia al agua. Sigue las indicaciones del envase para aplicar y reaplicar.",
        },
        "sources": [
            {
                "name": "American Academy of Dermatology — How to select a sunscreen",
                "url": "https://www.aad.org/public/everyday-care/sun-protection/shade-clothing-sunscreen/how-to-select-sunscreen",
            },
            {
                "name": "American Academy of Dermatology — How to apply sunscreen",
                "url": "https://www.aad.org/public/everyday-care/sun-protection/shade-clothing-sunscreen/how-to-apply-sunscreen",
            },
        ],
        "limitations": "General label-selection education; it does not assess individual medical risks or replace product directions.",
    },
    "consistency": {
        "criterion_id": "routine.keep_simple",
        "category": "routine",
        "condition": "appearance-related goal",
        "guidance": {
            "en": "Prioritize basic product categories and clear instructions. Do not add exfoliating or treatment products based on this prototype.",
            "es": "Prioriza categorías cosméticas básicas e instrucciones claras. Este prototipo no recomienda exfoliantes ni productos de tratamiento.",
        },
        "sources": [
            {
                "name": "American Academy of Dermatology — Skin care on a budget",
                "url": "https://www.aad.org/public/everyday-care/skin-care-basics/care/skin-care-budget",
            }
        ],
        "limitations": "Does not recommend treatments for texture, tone, acne, or other conditions.",
    },
    "labels": {
        "criterion_id": "labels.read_claims",
        "category": "label literacy",
        "condition": "user wants to learn about ingredients",
        "guidance": {
            "en": "Compare the stated purpose, directions, warnings, and full ingredient list. Marketing claims alone do not prove results.",
            "es": "Compara la finalidad, las instrucciones, las advertencias y la lista completa de ingredientes. Las afirmaciones publicitarias por sí solas no prueban resultados.",
        },
        "sources": [
            {
                "name": "American Academy of Dermatology — Skin care on a budget",
                "url": "https://www.aad.org/public/everyday-care/skin-care-basics/care/skin-care-budget",
            }
        ],
        "limitations": "The prototype does not interpret ingredient safety, regulatory status, or clinical efficacy.",
    },
    "gradual": {
        "criterion_id": "routine.introduce_gradually",
        "category": "routine",
        "condition": "simple routine preference or no established routine",
        "guidance": {
            "en": "Start with the basic categories you need and introduce one new product at a time, following its label.",
            "es": "Empieza con las categorías básicas que necesites e incorpora un producto nuevo a la vez, siguiendo su etiqueta.",
        },
        "sources": [
            {
                "name": "American Academy of Dermatology — Skin care on a budget",
                "url": "https://www.aad.org/public/everyday-care/skin-care-basics/care/skin-care-budget",
            },
            {
                "name": "American Academy of Dermatology — How to test skin care products",
                "url": "https://www.aad.org/public/everyday-care/skin-care-secrets/prevent-skin-problems/test-skin-care-products",
            },
        ],
        "limitations": "A gradual approach does not guarantee that a product will be tolerated.",
    },
    "sensitivity": {
        "criterion_id": "sensitivity.cautious_selection",
        "category": "sensitivity",
        "condition": "user-reported occasional or frequent sensitivity",
        "guidance": {
            "en": "Review the full ingredient list and warnings. A sensitive-skin label does not guarantee that irritation will not occur; stop use if a reaction develops.",
            "es": "Revisa la lista completa de ingredientes y las advertencias. La etiqueta para piel sensible no garantiza que no ocurra irritación; suspende el uso si aparece una reacción.",
        },
        "sources": [
            {
                "name": "American Academy of Dermatology — How to test skin care products",
                "url": "https://www.aad.org/public/everyday-care/skin-care-secrets/prevent-skin-problems/test-skin-care-products",
            },
            {
                "name": "American Academy of Dermatology — How do I know if I'm using the right sunscreen?",
                "url": "https://www.aad.org/public/everyday-care/sun-protection/shade-clothing-sunscreen/choosing-right-sunscreen",
            },
        ],
        "limitations": "Self-reported sensitivity is not a diagnosis or allergy assessment; persistent or severe reactions need professional assessment.",
    },
}


LIMITATIONS_ES = {
    "cleanse": "No identifica una marca de limpiador ni trata una afección de la piel.",
    "moisturizer_dry": "Se basa solo en una sensación u objetivo indicado por la persona; no evalúa la piel ni prescribe ingredientes.",
    "moisturizer_oily": "La preferencia de textura es individual; la piel grasa no establece un diagnóstico ni determina una fórmula obligatoria.",
    "moisturizer_basic": "No respalda ninguna marca, ingrediente ni afirmación de rendimiento específica.",
    "sun": "Orientación general para leer etiquetas; no evalúa riesgos médicos individuales ni sustituye las indicaciones del producto.",
    "consistency": "No recomienda tratamientos para textura, tono, acné u otras afecciones.",
    "labels": "El prototipo no interpreta la seguridad de ingredientes, su situación regulatoria ni su eficacia clínica.",
    "gradual": "Un enfoque gradual no garantiza que la piel tolere un producto.",
    "sensitivity": "La sensibilidad indicada por la persona no es un diagnóstico ni una evaluación de alergias; las reacciones persistentes o graves requieren evaluación profesional.",
}


def get_knowledge_entry(key: str, locale: str) -> dict:
    """Return a defensive, API-ready copy of a reviewed criterion."""
    entry = KNOWLEDGE_BASE[key]
    return {
        "criterion_id": entry["criterion_id"],
        "category": entry["category"],
        "condition": entry["condition"],
        "guidance": entry["guidance"][locale],
        "sources": [
            {**source, "reviewed_at": REVIEWED_AT}
            for source in entry["sources"]
        ],
        "reviewed_at": REVIEWED_AT,
        "limitations": (
            LIMITATIONS_ES[key] if locale == "es" else entry["limitations"]
        ),
    }
