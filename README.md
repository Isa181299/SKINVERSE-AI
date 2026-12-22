# SKINVERSE AI

**Full-stack skincare application with an integrated AI-assisted experience.**

SKINVERSE AI is an application prototype focused on accessible skincare education, personalized routine planning and dermocosmetic product discovery. Its AI capabilities will be developed behind clear safety, privacy and validation boundaries.

> This application is not a medical device and does not diagnose skin conditions or replace a dermatologist.

## Application architecture

- `frontend/` — Next.js + TypeScript web application.
- `backend/` — Python + FastAPI service.
- `database/` — PostgreSQL via Docker Compose.
- `docs/` — application and technical documentation.

## Planned product modules

1. Account registration and authentication (prototype implemented; security review pending).
2. User profile and skincare preferences.
3. Skincare questionnaire and routine builder.
4. AI-assisted skin information module (only after validation and consent).
5. Dermocosmetic product catalogue and recommendations.
6. Routine calendar, progress and reminders.
7. Privacy, consent and account settings.
8. Responsive, accessible and multilingual interface.

## Development status

**Phase 3 — explainable recommendations in progress.** The bilingual Next.js app includes registration, sign-in and a consent-gated skincare profile. FastAPI uses Argon2 password hashes, short-lived JWTs in HttpOnly cookies, account-linked profiles and a deterministic recommendation endpoint. After saving a profile, the interface can display a Spanish or English routine outline with reasons and safety guidance. Anonymous profile creation remains available with explicit consent and a 30-day expiry. A verified product catalogue, evidence review, production security controls and image analysis remain pending.

See the [implementation roadmap](docs/IMPLEMENTATION_ROADMAP.md) and [AI safety and validation requirements](docs/AI_SAFETY_AND_VALIDATION.md) for planned milestones and release gates.

## Run locally

### Requirements
- Node.js 20+
- Python 3.11+
- Docker Desktop / Docker Engine

### Database
```bash
docker compose up -d db
```

### Backend
```bash
cd backend
python -m venv .venv
# Windows PowerShell: .venv\\Scripts\\Activate.ps1
# macOS/Linux: source .venv/bin/activate
pip install -r requirements.txt
alembic upgrade head
uvicorn app.main:app --reload
```

API health check: http://localhost:8000/health  
API documentation: http://localhost:8000/docs  
Routine recommendations: `POST /api/v1/recommendations` with `locale`, `goal`, `skin_feel`, `sensitivity` and `routine` values from the profile questionnaire.

Backend tests (from `backend/`):
```bash
pip install -r requirements-dev.txt
pytest -q
```

### Frontend
```bash
cd frontend
npm install
npm run dev
```

Web app: http://localhost:3000

## Environment variables
Copy the repository-root `.env.example` to `.env` before starting Docker or the backend. Set a unique `JWT_SECRET_KEY` (at least 32 random bytes) and a strong database password for any shared environment. In production set `APP_ENV=production` and `COOKIE_SECURE=true`. Never commit real secrets, API keys, passwords or personal skin images.

The backend reads `DATABASE_URL`, `JWT_SECRET_KEY`, `COOKIE_SECURE`, `APP_ENV` and `CORS_ORIGINS`; the frontend reads `NEXT_PUBLIC_API_URL`. Authentication uses an HttpOnly cookie with a 30-minute session. The profile API requires explicit storage consent, does not accept a name or photographs, and returns a one-time deletion token for anonymous profiles. Authenticated profiles are linked to the account.

## Safety and privacy principles
- No diagnosis, disease classification or treatment prescription.
- Explicit consent before any future image processing.
- Minimize personal data and define retention/deletion controls.
- Evaluate model limitations and performance across skin tones and real-world conditions before enabling image features.
- Explain uncertainty and recommend professional assessment for concerning or persistent symptoms.
