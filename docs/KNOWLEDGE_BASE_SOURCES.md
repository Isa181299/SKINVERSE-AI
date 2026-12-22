# SKINVERSE AI — Knowledge base source register

**Scope:** educational skincare guidance and future cosmetic-product catalogue validation.
**Review date:** 2026-12-22
**Status:** initial source register; not a clinical protocol or legal opinion.

## 1. General skincare education

| Topic | Source | Supported use in SKINVERSE AI | Limits |
|---|---|---|---|
| Gentle cleansing | AAD, [Face washing 101](https://www.aad.org/public/everyday-care/skin-care-basics/care/face-washing-101) | Support gentle, non-abrasive cleansing and avoiding scrubbing. | General education only; does not select a brand or treat a condition. |
| Moisturizer texture | AAD, [How to pick the right moisturizer for your skin](https://www.aad.org/public/everyday-care/skin-care-basics/dry/pick-moisturizer) | Explain that richer cream/ointment textures may suit dry-feeling skin and lighter gel textures may be preferred for oily-feeling skin. | Texture is an individual preference; do not infer diagnosis or prescribe a formula. |
| Sunscreen selection | American Academy of Dermatology (AAD), [How do I know if I'm using the right sunscreen?](https://www.aad.org/public/everyday-care/sun-protection/shade-clothing-sunscreen/choosing-right-sunscreen) | General label-reading guidance: broad-spectrum protection, SPF 30 or higher, and water resistance. | Do not rank brands or guarantee an individual's protection. Always show the product label directions. |
| Sunscreen application | AAD, [How to apply sunscreen](https://www.aad.org/public/everyday-care/sun-protection/shade-clothing-sunscreen/how-to-apply-sunscreen) | Educational information on application and reapplication. | Product instructions and local public-health advice take precedence. |
| Product tolerance testing | AAD, [How to test skin care products](https://www.aad.org/public/everyday-care/skin-care-secrets/prevent-skin-problems/test-skin-care-products) | Explain that a new product can cause irritation and that testing a small area before regular use may help identify a reaction. | A home test does not rule out allergy or guarantee safety. Severe or persistent reactions require professional advice. |
| Basic routine | AAD, [Skin care on a budget](https://www.aad.org/public/everyday-care/skin-care-basics/care/skin-care-budget) | Support a simple routine built around cleansing, moisturizing and sun protection. | Educational baseline only; not individualized medical care. |

## 2. Peru and Andean cosmetic regulatory references

| Source | Relevance to catalogue ingestion | Guardrail |
|---|---|---|
| DIGEMID, [Ficha informativa: Uso seguro de los cosméticos (Aug 2025)](https://bvcenadim.digemid.minsa.gob.pe/files/Ficha_cosmetic_08_2025F.pdf) | Consumer-facing reference for cosmetic labels, including NSO, holder, batch, country of origin, ingredient list and directions. | Verify the current rule and actual package/official record before publishing a product. |
| DIGEMID / MINSA, [Reglamento Técnico Andino de etiquetado — Resolution 2540, effective 17 Dec 2025](https://www.gob.pe/institucion/minsa/noticias/1409055-digemid-fortalece-la-cooperacion-tecnica-con-bolivia-para-uniformizar-criterios-sobre-el-etiquetado-de-productos-cosmeticos) | Current regional labeling framework: generic denomination, directions, warnings, traceability and ingredient declaration. | Regulatory reference, not proof of a product's efficacy or suitability for an individual. |
| DIGEMID, [Comunicado 039-2025](https://www.digemid.minsa.gob.pe/Archivos/Comunicados/2025/COM_039-2025.pdf) | Example of ingredient-specific regulatory alerts and restrictions in the Andean region. | Maintain a dated, versioned restriction list; do not assume a historical ingredient status is current. |
| European Commission, [CosIng](https://ec.europa.eu/growth/tools-databases/cosing/) | Supplemental ingredient nomenclature and reference lookup. | CosIng is informational and non-legally binding; listing is not authorization or a safety assessment. |

## 3. Required provenance for future product records

Before a named product can be recommended or displayed as verified, its record should include:

- Brand, product name, product category, market/country and source URL.
- Exact package or official ingredient declaration (INCI), with capture date.
- NSO identifier and verification source when applicable in Peru.
- Directions, warnings, claims and label version/date.
- Source-backed attributes used for matching, each with its own source and review date.
- Regulatory screening status, reviewer, date checked and any applicable restriction.
- Clear distinction between manufacturer claims, regulatory facts and independent educational guidance.

Do not infer ingredient concentrations from ingredient order. Do not infer that an ingredient is safe, effective, non-comedogenic, hypoallergenic or suitable for a user merely because it appears on a label or in an ingredient database.

## 4. Recommendation policy

1. Keep recommendations deterministic and explainable.
2. Link each rule to one or more reviewed sources and a review date.
3. Separate cosmetic preferences (texture, format, routine simplicity) from health or treatment claims.
4. Do not diagnose, prescribe, claim treatment efficacy or imply that a cosmetic product treats disease.
5. If a source is outdated, conflicting or not applicable to Peru, flag the record for human review rather than silently applying it.
6. Do not publish named-product matching until the catalogue and regulatory checks are populated and reviewed.

## 5. Maintenance

Review source links and regulatory restrictions before each catalogue release and at least quarterly. Record changes rather than overwriting historical review metadata.
