from fastapi.testclient import TestClient

from app.main import APP_VERSION, app

client = TestClient(app)


def test_welcome():
    response = client.get("/")

    assert response.status_code == 200
    assert response.json() == {"message": "Welcome!"}


def test_health():
    response = client.get("/health")

    assert response.status_code == 200
    assert response.json() == {"status": "ok"}


def test_version():
    response = client.get("/version")

    assert response.status_code == 200
    assert response.json() == {"version": APP_VERSION}


def test_unknown_path_returns_404():
    response = client.get("/does-not-exist")

    assert response.status_code == 404
