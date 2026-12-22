# Verified product catalogue — data contract

## Markets and scope
The catalogue supports both **Peru** and **international** availability. Categories cover
cleansers, moisturizers, sunscreen, serums, toners, exfoliants, masks, eye care, lip care,
body care, makeup, hair care and other cosmetic products.

## Publication rule
The API returns only records with `verification_status: verified`. Pending or rejected
records must never appear in public catalogue results or recommendation output.

Before publishing a product, a reviewer must verify:
- Brand and exact product name against the manufacturer or an authorized retailer.
- Full ingredient list against a current product label or manufacturer page.
- Directions and warnings against the product label.
- Market availability independently for Peru and/or international markets.
- Price and currency only when a dated, market-specific source is available.
- Product URL, ingredient source URL and availability source URL where applicable.

A brand's marketing claims are stored as claims, not treated as proven efficacy. Do not infer
ingredient safety, clinical efficacy, suitability for a medical condition, or regulatory
approval from marketing copy. Do not rank products based on undisclosed sponsorship.

## API
`GET /api/v1/catalogue` supports:
- `market=peru|international`
- `category=<supported category>`
- `q=<brand, product name or ingredient search>`
- `limit=1..100` and `offset>=0`

An empty response is expected until verified product records are added. Never seed this
catalogue with invented or placeholder commercial products.

## Review workflow
1. Add a candidate record with authoritative source URLs.
2. Verify each field and record the review date and reviewer notes.
3. Mark the record `verified` only after all mandatory checks pass.
4. Recheck availability and prices periodically; expire stale market-specific prices.
5. Keep a record's status at `pending_review` if any key field is uncertain.
