import os

os.environ.setdefault("DATABASE_URL", "sqlite:///./test_skinverse.db")

from fastapi.testclient import TestClient

from app.main import app


def test_profile_requires_explicit_consent():
    with TestClient(app) as client:
        response = client.post(
            "/api/v1/profiles",
            json={
                "consent_to_storage": False,
                "goal": "hydration",
                "skin_feel": "dry",
                "sensitivity": "sometimes",
                "routine": "basic",
            },
        )
    assert response.status_code == 422


def test_profile_create_and_delete():
    with TestClient(app) as client:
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
        payload = created.json()
        assert payload["profile_id"]
        assert payload["access_token"]

        denied = client.delete(
            f"/api/v1/profiles/{payload['profile_id']}",
            headers={"X-Profile-Token": "not-the-token"},
        )
        assert denied.status_code == 403

        deleted = client.delete(
            f"/api/v1/profiles/{payload['profile_id']}",
            headers={"X-Profile-Token": payload["access_token"]},
        )
        assert deleted.status_code == 200
        assert deleted.json()["deleted"] is True

        missing = client.delete(
            f"/api/v1/profiles/{payload['profile_id']}",
            headers={"X-Profile-Token": payload["access_token"]},
        )
        assert missing.status_code == 404


def test_profile_rejects_unexpected_personal_fields():
    with TestClient(app) as client:
        response = client.post(
            "/api/v1/profiles",
            json={
                "consent_to_storage": True,
                "name": "Must not be accepted",
                "goal": "hydration",
                "skin_feel": "dry",
                "sensitivity": "sometimes",
                "routine": "basic",
            },
        )
    assert response.status_code == 422
