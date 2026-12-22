# SKINVERSE AI — Backend

FastAPI service for the application.

## Local setup
```bash
python -m venv .venv
# Windows PowerShell
.venv\\Scripts\\Activate.ps1
# macOS/Linux
source .venv/bin/activate
pip install -r requirements.txt
uvicorn app.main:app --reload
```

- Health: http://localhost:8000/health
- OpenAPI docs: http://localhost:8000/docs

Current endpoints are health and service metadata only. Authentication, database models and AI features are not implemented yet.
