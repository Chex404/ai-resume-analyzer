from pathlib import Path

from fastapi.testclient import TestClient

from app.main import app

client = TestClient(app, raise_server_exceptions=False)
SAMPLE = Path(__file__).resolve().parents[1] / "backend" / "sample_resume.pdf"


def upload(content, content_type="application/pdf", **data):
    return client.post("/analyze/", files={"file": ("cv.pdf", content, content_type)}, data=data)


def test_analyze_sample_resume():
    response = upload(SAMPLE.read_bytes())
    assert response.status_code == 200
    body = response.json()
    assert body["name"] == "Jason Miller"
    assert body["email"] == "email@email.com"
    assert body["scores"]["keyword"]["domain"] == "logistics"
    assert body["jd_match"] is None


def test_analyze_with_job_description():
    body = upload(SAMPLE.read_bytes(), job_description="Supply chain and C++").json()
    assert body["scores"]["keyword"]["mode"] == "jd"
    assert body["jd_match"]["match_score"] == 50


def test_non_pdf_is_rejected():
    assert upload(b"hello", "text/plain").status_code == 415


def test_unreadable_pdf_gives_a_clear_error():
    assert upload(b"not really a pdf").status_code == 400
