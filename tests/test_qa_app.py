"""Tests for the Groq Question and Answer System."""

from __future__ import annotations

from unittest.mock import MagicMock, patch

from fastapi.testclient import TestClient

from app import app
from qa_service import ask_groq


def test_health_endpoint() -> None:
    client = TestClient(app)
    res = client.get("/api/health")
    assert res.status_code == 200
    body = res.json()
    assert body["status"] == "ok"
    assert "llama-3.3-70b-versatile" in body["models"]


def test_ask_groq_mocked_success() -> None:
    fake_resp = MagicMock()
    fake_resp.status_code = 200
    fake_resp.json.return_value = {
        "choices": [{"message": {"content": "BFS explores level by level."}}],
        "usage": {"total_tokens": 42},
    }
    with patch("qa_service.requests.post", return_value=fake_resp):
        result = ask_groq("What is BFS?", api_key="test_key")

    assert result["answer"] == "BFS explores level by level."
    assert result["total_tokens"] == 42


def test_api_ask_rejects_blank_question() -> None:
    client = TestClient(app)
    res = client.post("/api/ask", json={"question": "   "})
    assert res.status_code == 400
