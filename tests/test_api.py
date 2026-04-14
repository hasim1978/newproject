from __future__ import annotations

from fastapi.testclient import TestClient

from main import app

client = TestClient(app)


def test_health_endpoint() -> None:
    response = client.get("/health")
    assert response.status_code == 200
    body = response.json()
    assert body["status"] == "ok"
    assert "timestamp" in body


def test_summarize_endpoint() -> None:
    payload = {
        "text": (
            "FastAPI is a modern web framework for building APIs with Python. "
            "It is known for speed and type hints."
        ),
        "max_length": 30,
        "prompt_variant": "v2",
    }
    response = client.post("/summarize", json=payload)
    assert response.status_code == 200
    body = response.json()
    assert body["prompt_variant"] == "v2"
    assert body["summary"]
    assert body["model"]


def test_sentiment_endpoint() -> None:
    payload = {
        "text": "I love the smooth onboarding and excellent support.",
        "prompt_variant": "v3",
    }
    response = client.post("/analyze-sentiment", json=payload)
    assert response.status_code == 200
    body = response.json()
    assert body["sentiment"] in {"positive", "negative", "neutral"}
    assert 0 <= body["confidence"] <= 1
    assert body["explanation"]
    assert body["prompt_variant"] == "v3"
    assert body["model"]
