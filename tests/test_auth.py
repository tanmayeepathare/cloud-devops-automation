
from app import app


def test_upload_without_api_key(monkeypatch):
    monkeypatch.setenv("API_KEY", "test-secret-key")

    client = app.test_client()
    response = client.post("/api/upload-log")

    assert response.status_code == 401


def test_upload_with_invalid_api_key(monkeypatch):
    monkeypatch.setenv("API_KEY", "test-secret-key")

    client = app.test_client()
    response = client.post(
        "/api/upload-log",
        headers={"X-API-Key": "wrong-key"}
    )

    assert response.status_code == 401


def test_upload_with_valid_api_key(monkeypatch):
    monkeypatch.setenv("API_KEY", "test-secret-key")

    monkeypatch.setattr(
        "app.upload_file",
        lambda filename, s3_key: True
    )

    client = app.test_client()
    response = client.post(
        "/api/upload-log",
        headers={"X-API-Key": "test-secret-key"}
    )

    assert response.status_code == 200
