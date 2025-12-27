from fastapi.testclient import TestClient
from app.main import app

client = TestClient(app)


def test_streaming_multiple_chunks():
    response = client.post(
        "/chat/stream",
        json={"session_id": "test", "message": "Hello"},
    )

    chunks = list(response.iter_text())
    assert len(chunks) > 1
