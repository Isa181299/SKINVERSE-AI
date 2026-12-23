# SKINVERSE AI — Brandstorm 2027 implementation roadmap

**Product goal:** Build a polished, bilingual (Spanish/English), responsive prototype that demonstrates a responsible personalized skincare journey. This roadmap is an internal product plan, not a statement of official Brandstorm rules or judging criteria.

## Product experience

1. Discover SKINVERSE and understand its non-diagnostic scope.
2. Create a profile through a guided questionnaire.
3. Optionally provide a skin photo after explicit, separate consent.
4. Receive explainable, preference-aware skincare education and routine suggestions.
5. Explore a curated dermocosmetic catalogue with transparent product attributes.
6. Track routines and revisit saved recommendations.

## Delivery phases

### Phase 1 — Foundation and demo shell
- Preserve the existing Next.js + TypeScript frontend, FastAPI backend and PostgreSQL direction.
- Establish Spanish and English interface copy and a language selector.
- Build a responsive onboarding/profile flow.
- Document product boundaries, architecture, setup and environment configuration.
- Keep the main branch stable; deliver changes through feature branches and pull requests.

### Phase 2 — User accounts and data
- Extend the SQLAlchemy data model and add Alembic migrations for schema changes.
- Implement secure registration, login, logout and authorization. Prototype registration/login now use Argon2 password hashes, short-lived JWTs in HttpOnly cookies and browser-origin validation; password reset, email verification and rate limiting remain pending.
- Store only the minimum profile and preference data needed; authenticated profiles are linked to the account.
- Add account export/deletion and durable consent records; these are still pending.
- Add automated tests for registration, login/logout, cookie sessions, origin validation and account-linked profiles.

### Phase 3 — Explainable recommendation engine
- Start with a reviewed, curated knowledge base and deterministic rules. The first evidence-linked registry now records criterion IDs, categories, conditions, bilingual guidance, source URLs, review dates and limitations.
- Match user-stated goals and preferences to routine steps and product attributes. The API now returns the matching evidence references and limitations with each criterion; the profile experience displays those references. Matching to verified named products and a curated evidence-linked catalogue remains pending.
- Explain why each suggestion appears, its limitations and when to stop or seek professional advice. References currently rely on educational guidance from the American Academy of Dermatology and are not Peruvian regulatory determinations or individualized medical advice.
- Do not generate medical diagnoses, prescriptions or unsupported efficacy claims.

### Phase 4 — Optional image-assisted experience
- Keep image analysis disabled until the team has a lawful basis, explicit informed consent, secure processing, a representative validation dataset and documented risk review.
- Define a narrow non-diagnostic task (descriptions of visible cosmetic characteristics only).
- Evaluate image quality, uncertainty, false results and performance across skin tones, lighting and devices.
- Provide deletion controls and clear retention information.
- Never infer sensitive attributes or train on user images without separate explicit permission.

### Phase 5 — Catalogue and routine journey
- Build a curated product catalogue with verified ingredients, usage instructions, source references and caveats. A first five-product source-reviewed seed and read-only catalogue API are now implemented on the feature branch; price and stock are omitted until independently verified.
- Add filters, product details, routine builder (AM/PM), calendar and progress tracking.
- Keep product recommendations transparent and avoid undisclosed paid ranking.

### Phase 6 — Brandstorm demo readiness
- Complete Spanish/English copy review and mobile/tablet/desktop QA.
- Test accessibility, privacy, security, API contracts and core user journeys.
- Prepare seeded demo data that contains no real personal or skin images.
- Deploy frontend, API and database with managed secrets, HTTPS, backups and monitoring.
- Prepare a short demo script showing the problem, user journey, responsible AI boundaries and differentiation hypotheses.

## Initial acceptance criteria
- A visitor can switch language without losing the current page.
- Primary navigation and onboarding work on mobile and desktop.
- The profile flow validates required inputs, requires explicit storage consent, and sends only the selected preference values to the API.
- Anonymous prototype profiles are stored in PostgreSQL for up to 30 days, automatically purged after expiry, and can be deleted using a session-held token.
- No image is uploaded or processed in the current foundation milestone.
- No diagnosis or treatment recommendation is presented.
- Local setup instructions are reproducible and no real credentials are committed.

## Proposed success measures
- Onboarding completion and task success.
- Time to understand the recommendation rationale.
- User comprehension of the non-diagnostic boundary.
- Accessibility and usability across devices.
- Recommendation traceability to reviewed evidence.
- Zero unresolved critical privacy or safety issues before public testing.

## Current milestone
**Milestone 3 in progress:** bilingual responsive onboarding, account sessions and profile storage, plus an initial deterministic recommendation endpoint for non-diagnostic routine education. A first five-product catalogue seed and read-only catalogue API are implemented on the feature branch; broader category and market coverage, product-to-recommendation matching, password reset, email verification, rate limiting, deployment and image-assisted features remain future work.
