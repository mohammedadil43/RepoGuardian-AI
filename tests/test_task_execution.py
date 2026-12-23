import pytest
from fastapi.testclient import TestClient
from app.main import app
from app.models import Task
from app.core.database import SessionLocal
from app.services.recovery import recover_interrupted_tasks

client = TestClient(app)


def create_task_helper(title="Exec test", description=None):
    payload = {"title": title, "description": description}
    response = client.post("/tasks/", json=payload)
    assert response.status_code == 200
    return response.json()

def set_task_status(task_id, status):
    response = client.patch(f"/tasks/{task_id}", json={"status": status})
    assert response.status_code == 200


def test_execute_task_endpoint():
    task = create_task_helper()
    task_id = task["id"]
    exec_resp = client.post(f"/tasks/{task_id}/execute")
    assert exec_resp.status_code == 200
    assert exec_resp.json()["status"] in ("completed", "failed")

def test_recover_interrupted_tasks():
    # Simulate a running task in DB
    db = SessionLocal()
    task = Task(title="Recovery test", status="running")
    db.add(task)
    db.commit()
    db.refresh(task)

    count = recover_interrupted_tasks()
    db.refresh(task)
    assert count >= 1
    assert task.status == "pending"
    assert "Recovered after application restart" in (task.last_error or "")
    db.delete(task)
    db.commit()
    db.close()
