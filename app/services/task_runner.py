
from sqlalchemy.orm import Session

from app.models import Task


def execute_task(task_id: int, db: Session):
    task = db.query(Task).filter(Task.id == task_id).first()

    if not task:
        return None

    if task.status != "pending":
        return task

    task.status = "running"
    task.attempts += 1
    db.commit()
    db.refresh(task)

    try:
        # Placeholder for future agent execution.
        # Tirion/Omega integration will be added here.
        task.status = "completed"
        task.last_error = None

    except Exception as exc:
        task.status = "failed"
        task.last_error = str(exc)

    db.commit()
    db.refresh(task)

    return task
