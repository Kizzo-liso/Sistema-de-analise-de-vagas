from fastapi.testclient import TestClient
from backend.app.main import app

client = TestClient(app)

def test_job_posting():
    response = client.post("/api/v1/jobs/", json={
        "title": "Software Engineer",
        "description": "Develop and maintain software applications.",
        "company": "Tech Company",
        "location": "Remote",
        "salary": "100000"
    })
    assert response.status_code == 201
    assert response.json()["title"] == "Software Engineer"

def test_get_jobs():
    response = client.get("/api/v1/jobs/")
    assert response.status_code == 200
    assert isinstance(response.json(), list)

def test_get_job_by_id():
    response = client.get("/api/v1/jobs/1")
    assert response.status_code == 200
    assert "title" in response.json()

def test_update_job():
    response = client.put("/api/v1/jobs/1", json={
        "title": "Senior Software Engineer",
        "description": "Lead software development projects.",
        "company": "Tech Company",
        "location": "Remote",
        "salary": "120000"
    })
    assert response.status_code == 200
    assert response.json()["title"] == "Senior Software Engineer"

def test_delete_job():
    response = client.delete("/api/v1/jobs/1")
    assert response.status_code == 204
    response = client.get("/api/v1/jobs/1")
    assert response.status_code == 404