from fastapi.testclient import TestClient
from app.main import app

client = TestClient(app)

def test_read_jobs():
    response = client.get("/api/v1/jobs/")
    assert response.status_code == 200
    assert isinstance(response.json(), list)

def test_create_job():
    job_data = {
        "title": "Software Engineer",
        "company": "Tech Company",
        "location": "Remote",
        "description": "Develop and maintain software applications.",
        "skills": ["Python", "FastAPI", "PostgreSQL"]
    }
    response = client.post("/api/v1/jobs/", json=job_data)
    assert response.status_code == 201
    assert response.json()["title"] == job_data["title"]

def test_read_job():
    response = client.get("/api/v1/jobs/1")
    assert response.status_code == 200
    assert "title" in response.json()

def test_update_job():
    job_data = {
        "title": "Senior Software Engineer",
        "company": "Tech Company",
        "location": "Remote",
        "description": "Lead software development projects.",
        "skills": ["Python", "FastAPI", "PostgreSQL", "Leadership"]
    }
    response = client.put("/api/v1/jobs/1", json=job_data)
    assert response.status_code == 200
    assert response.json()["title"] == job_data["title"]

def test_delete_job():
    response = client.delete("/api/v1/jobs/1")
    assert response.status_code == 204
    response = client.get("/api/v1/jobs/1")
    assert response.status_code == 404