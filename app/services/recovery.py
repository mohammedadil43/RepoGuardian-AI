
from app.core.database import SessionLocal
from app.models import Task


def recover_interrupted_tasks():
    db = SessionLocal()

    try:
        interrupted_tasks = (
            db.query(Task)
            .filter(Task.status == "running")
            .all()
        )

        recovered_count = len(interrupted_tasks)

        for task in interrupted_tasks:
            task.status = "pending"
            task.last_error = "Recovered after application restart"

        db.commit()

        print(
            f"Recovery complete: {recovered_count} task(s) recovered."
        )

        return recovered_count

    except Exception:
        db.rollback()
        raise

    finally:
        db.close()
