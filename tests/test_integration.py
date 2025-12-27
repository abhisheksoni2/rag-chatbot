from fastapi.testclient import TestClient
from app.main import app
from pathlib import Path

client = TestClient(app)


def test_upload_and_query_flow():
    pdf = Path("tests/data/sample.pdf")

    with pdf.open("rb") as f:
        upload = client.post(
            "/upload/pdf",
            files={"file": ("sample.pdf", f, "application/pdf")},
        )

    assert upload.status_code == 200

    chat = client.post(
        "/chat/stream",
        json={
            "session_id": "integration",
            "message": "What is this document about?",
        },
    )

    chunks = list(chat.iter_text())
    assert any(chunk.strip() for chunk in chunks)
