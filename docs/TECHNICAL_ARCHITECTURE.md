# Proposed technical architecture

**Status:** Initial proposal — not yet implemented.

## Design goals
Privacy-first, explainable, accessible, modular and safe-by-design. Begin with a questionnaire and reviewed knowledge base; add computer vision only if research demonstrates a clear benefit and the team can validate it responsibly.

## High-level flow
```text
User
  |
Accessible web/mobile interface
  |
Consent + data minimization
  |
User profile / skincare questionnaire
  |
Recommendation orchestration
  |-- Reviewed skincare knowledge base
  |-- Transparent rules and preference matching
  |-- Product catalogue metadata
  |
Explanation + routine + product information
  |
Safety checks and professional-care escalation
```

## Optional image-analysis module (later phase)
If approved after feasibility and risk review:
1. Obtain separate, explicit consent for image capture and processing.
2. Explain purpose, retention, processing location and deletion process.
3. Validate image quality and provide retake guidance without pressuring users.
4. Use a model only for narrowly defined, non-diagnostic visual descriptions.
5. Evaluate false positives, false negatives and performance across skin tones, lighting, devices and age groups.
6. Present uncertainty and limitations; never return a diagnosis.
7. Provide deletion controls and a retention policy.

## Candidate stack (to be decided)
- Front end: React / Next.js or another team-approved framework.
- Backend: Python FastAPI or Node.js.
- Data: PostgreSQL for minimal profile and product metadata.
- AI: start with deterministic, reviewed recommendation logic; evaluate ML only against a defined task and validated dataset.
- Deployment: select after security, cost and privacy review.

No framework or cloud provider is selected yet. Avoid uploading real face/skin images to third-party services until their data handling terms and the project's lawful basis are reviewed.

## Core data entities (conceptual)
- UserPreferences: user-selected goals, preferences and accessibility settings.
- RoutineStep: product category, usage guidance, source and caveats.
- Product: verified catalogue attributes and approved claims.
- EvidenceSource: source title, publisher, date, reviewed claim and reviewer.
- ConsentRecord: purpose, version, timestamp and revocation state.

Avoid storing identifiable images in the MVP. Never store passwords or API keys in source control.

## Safety and security checklist
- [ ] Threat model and data-flow map.
- [ ] Data minimization and retention schedule.
- [ ] Explicit consent and withdrawal flow.
- [ ] Encryption in transit and at rest.
- [ ] Role-based access and audit logging.
- [ ] Secret management via environment variables / secret manager.
- [ ] Dependency and vulnerability scanning.
- [ ] Bias and robustness evaluation before any image model release.
- [ ] Human review of health-related content.
- [ ] Clear non-diagnostic language and escalation guidance.

## Evaluation
Measure task success, recommendation comprehension, calibration/uncertainty, accessibility, fairness across test groups, privacy compliance and safety failures. Do not report accuracy claims until a valid, representative evaluation has been conducted.
