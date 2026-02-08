from fastapi.testclient import TestClient

from app.main import app


client = TestClient(app)


def test_chat_non_stream():
    resp = client.post("/api/chat", json={"message": "hello"})
    assert resp.status_code == 200
    payload = resp.json()
    assert payload["success"] is True
    assert "data" in payload


def test_chat_stream():
    resp = client.post("/api/chat/stream", json={"message": "hello"})
    assert resp.status_code == 200
    assert resp.headers["content-type"].startswith("text/event-stream")
    body = resp.text
    assert "data:" in body
