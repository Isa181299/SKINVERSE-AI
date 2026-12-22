# SKINVERSE AI — AI safety, privacy and validation requirements

SKINVERSE AI is a skincare education and product-discovery prototype. It is not a medical device and must not diagnose, treat, prevent or monitor disease.

## Product language
- Say "visible cosmetic characteristics" or "skincare preferences", not "diagnosis".
- Do not label acne, rosacea, eczema, melanoma or other diseases from a photograph.
- Do not prescribe medicines or replace professional assessment.
- Explain uncertainty and avoid claims of clinical accuracy without valid evidence.

## Photo processing gate
Image analysis must remain disabled until all of the following are approved:
1. A narrowly defined, non-diagnostic intended use and documented risk assessment.
2. Separate, explicit and informed consent for capture and processing.
3. Clear disclosure of processor, processing location, purpose and retention.
4. Secure upload, encryption in transit and at rest, access controls and deletion.
5. A representative, lawfully obtained validation dataset.
6. Performance evaluation across skin tones, lighting, camera devices and relevant user groups.
7. Human review of user-facing claims and escalation language.
8. A documented incident response and model rollback plan.

Do not infer ethnicity, age, gender or other sensitive traits from images. Do not use user images for model training without separate explicit permission and a defined lawful basis.

## Data minimization
- Collect only data necessary for the feature being demonstrated.
- Treat skin photos and health-adjacent answers as sensitive personal information.
- The current profile API stores only selected skincare preference values after explicit consent; it does not send the user's name or accept photographs.
- Anonymous prototype records expire after 30 days and are automatically purged by a background cleanup task. A session-held deletion token also lets the user delete a profile immediately.
- The anonymous token flow remains available for visitors. The account prototype uses Argon2 password hashes and short-lived JWTs in HttpOnly cookies, with an origin allowlist for browser mutations. It is not yet production-ready: password reset, email verification, rate limiting, account export/deletion, formal deployment review and backup-retention controls remain pending.
- Avoid storing raw photos in the MVP. If later required, use private object storage, short retention, access logging and user-controlled deletion.
- Never commit API keys, passwords, tokens, production database URLs or personal data.
- Use synthetic/demo data in public presentations.

## Recommendation quality
- Begin with transparent, deterministic rules and a reviewed knowledge base.
- Keep evidence source, review date and rationale for every ingredient/product claim.
- Distinguish user preference matching from efficacy or medical suitability.
- Include patch-test and product-label guidance where appropriate; do not guarantee outcomes.
- Escalate persistent, painful, rapidly changing or concerning symptoms to a qualified professional.

## Release blockers
Do not enable public image analysis or health-related personalization while consent, security, dataset representativeness, validation, legal review or escalation design is incomplete.
