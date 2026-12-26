
from app import app

def test_homepage():
    tester = app.test_client()
    response = tester.get("/")
    assert response.status_code == 200

def test_health():
    tester = app.test_client()
    response = tester.get("/health")
    assert response.status_code == 200
    assert response.json["status"] == "healthy"
def test_api_status():
    tester = app.test_client()
    response = tester.get("/api/status")

    assert response.status_code == 200
    assert response.json["status"] == "healthy"
    assert response.json["application"] == "Cloud Operations Dashboard"