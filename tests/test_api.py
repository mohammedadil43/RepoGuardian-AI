
from fastapi.testclient import TestClient
from app.main import app

client = TestClient(app)


def test_health():
    response = client.get("/health")
    assert response.status_code == 200
    assert response.json()["status"] == "healthy"


def test_create_and_retrieve_task():
    payload = {
        "title": "Automated test task",
        "description": "Verify task persistence"
    }

    created = client.post("/tasks/", json=payload)

    assert created.status_code == 200
    task = created.json()
    assert task["title"] == payload["title"]
    assert task["status"] == "pending"

    task_id = task["id"]

    retrieved = client.get(f"/tasks/{task_id}")
    assert retrieved.status_code == 200
    assert retrieved.json()["id"] == task_id


def test_update_task_status():
    created = client.post(
        "/tasks/",
        json={"title": "Status test"}
    )
    task_id = created.json()["id"]

    updated = client.patch(
        f"/tasks/{task_id}",
        json={"status": "completed"}
    )

    assert updated.status_code == 200
    assert updated.json()["status"] == "completed"
