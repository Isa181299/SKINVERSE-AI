import os
from uuid import uuid4

os.environ.setdefault("DATABASE_URL", "sqlite:///./test_skinverse.db")

from fastapi.testclient import TestClient

from app.main import app


def test_registration_login_session_and_logout():
    email = f"{uuid4().hex}@example.com"
    with TestClient(app) as client:
        registered = client.post(
            "/api/v1/auth/register",
            json={"email": email, "password": "a-long-demo-password"},
        )
        assert registered.status_code == 201
        assert registered.json()["email"] == email
        assert "skinverse_access_token" in registered.cookies

        current = client.get("/api/v1/auth/me")
        assert current.status_code == 200
        assert current.json()["id"] == registered.json()["id"]

        duplicate = client.post(
            "/api/v1/auth/register",
            json={"email": email.upper(), "password": "another-long-password"},
        )
        assert duplicate.status_code == 409

        signed_out = client.post("/api/v1/auth/logout")
        assert signed_out.status_code == 200
        assert client.get("/api/v1/auth/me").status_code == 401

        logged_in = client.post(
            "/api/v1/auth/login",
            json={"email": email, "password": "a-long-demo-password"},
        )
        assert logged_in.status_code == 200
        assert client.get("/api/v1/auth/me").status_code == 200


def test_registration_rejects_short_password_and_invalid_email():
    with TestClient(app) as client:
        short_password = client.post(
            "/api/v1/auth/register",
            json={"email": "second@example.com", "password": "short"},
        )
        assert short_password.status_code == 422

        invalid_email = client.post(
            "/api/v1/auth/register",
            json={"email": "not-an-email", "password": "a-long-demo-password"},
        )
        assert invalid_email.status_code == 422


def test_browser_mutations_reject_untrusted_origins():
    with TestClient(app) as client:
        response = client.post(
            "/api/v1/auth/register",
            headers={"Origin": "https://unexpected.example"},
            json={"email": "blocked@example.com", "password": "a-long-demo-password"},
        )
    assert response.status_code == 403


def test_authenticated_profile_is_linked_to_account():
    email = f"{uuid4().hex}@example.com"
    with TestClient(app) as client:
        registered = client.post(
            "/api/v1/auth/register",
            json={"email": email, "password": "a-long-demo-password"},
        )
        assert registered.status_code == 201
        created = client.post(
            "/api/v1/profiles",
            json={
                "consent_to_storage": True,
                "goal": "hydration",
                "skin_feel": "dry",
                "sensitivity": "sometimes",
                "routine": "basic",
            },
        )
        assert created.status_code == 201
        saved = client.get("/api/v1/profiles/me")
        assert saved.status_code == 200
        assert saved.json()["profile_id"] == created.json()["profile_id"]


def test_account_export_and_delete_requires_password():
    email = f"{uuid4().hex}@example.com"
    with TestClient(app) as client:
        created = client.post(
            "/api/v1/auth/register",
            json={"email": email, "password": "a-long-demo-password"},
        )
        assert created.status_code == 201

        exported = client.get("/api/v1/auth/export")
        assert exported.status_code == 200
        assert exported.json()["account"]["email"] == email

        denied = client.request(
            "DELETE", "/api/v1/auth/me",
            json={"password": "incorrect-password"},
        )
        assert denied.status_code == 403

        deleted = client.request(
            "DELETE", "/api/v1/auth/me",
            json={"password": "a-long-demo-password"},
        )
        assert deleted.status_code == 200
        assert client.get("/api/v1/auth/me").status_code == 401
