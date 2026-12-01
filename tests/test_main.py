from fastapi.testclient import TestClient

from app.main import app

client = TestClient(app)

def test_health():
    r = client.get("/health")
    assert r.status_code == 200
    assert r.json() == {"status":"ok"}

def test_summarize_reject_non_string_url():
    r = client.post("/summarize", json={"url":123})
    assert r.status_code == 422

def test_summarize_non_existent_url():
    r = client.post("/summarize", json={"url": "https://ndiawbibesiaaibd.com"})
    assert r.status_code == 400
    assert r.json() == {"detail":"An error occurred while requesting ndiawbibesiaaibd.com."}

def test_summarize_non_existent_url_path():
    r = client.post("/summarize", json={"url": "https://github.com/bngsbf"})
    assert r.status_code == 400
    assert r.json() == {"detail": "Provided URL gave an error 404"}
