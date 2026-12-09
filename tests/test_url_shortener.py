
import pytest
from fastapi.testclient import TestClient

from generated.url_shortener.app.main import app, urls, analytics

client = TestClient(app)


@pytest.fixture(autouse=True)
def reset_data():
    urls.clear()
    analytics.clear()
    yield
    urls.clear()
    analytics.clear()


def test_health_api():
    response = client.get("/health")
    assert response.status_code == 200
    assert response.json()["status"] == "healthy"


def test_create_url():
    response = client.post(
        "/api/v1/urls",
        json={"original_url": "https://example.com"}
    )

    assert response.status_code == 200
    assert response.json()["status"] == "created"
    assert "short_code" in response.json()


def test_url_redirect():
    response = client.post(
        "/api/v1/urls",
        json={"original_url": "https://example.com"}
    )

    code = response.json()["short_code"]

    redirect_response = client.get(
        f"/{code}",
        follow_redirects=False
    )

    assert redirect_response.status_code == 302
    assert redirect_response.headers["location"] == "https://example.com/"


def test_analytics():
    response = client.post(
        "/api/v1/urls",
        json={"original_url": "https://example.com"}
    )

    code = response.json()["short_code"]

    client.get(f"/{code}", follow_redirects=False)

    analytics_response = client.get(
        f"/api/v1/urls/{code}/analytics"
    )

    assert analytics_response.status_code == 200
    assert analytics_response.json()["total_clicks"] == 1


def test_unknown_short_code():
    response = client.get("/unknown123")

    assert response.status_code == 404


def test_invalid_expiration():
    response = client.post(
        "/api/v1/urls",
        json={
            "original_url": "https://example.com",
            "expiration_days": 0
        }
    )

    assert response.status_code == 400
