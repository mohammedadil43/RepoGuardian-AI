
from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from app.integrations.sonarqube import SonarQubeClient
from app.core.database import get_db
from app.models import Task
from app.schemas import TaskCreate, TaskUpdate, TaskResponse
from app.services.task_runner import execute_task

router = APIRouter(prefix="/tasks", tags=["Tasks"])


@router.post("/", response_model=TaskResponse)
def create_task(data: TaskCreate, db: Session = Depends(get_db)):
    task = Task(
        title=data.title,
        description=data.description,
        status="pending"
    )

    db.add(task)
    db.commit()
    db.refresh(task)

    return task


@router.get("/", response_model=list[TaskResponse])
def list_tasks(db: Session = Depends(get_db)):
    return db.query(Task).order_by(Task.id.desc()).all()


@router.get("/{task_id}", response_model=TaskResponse)
def get_task(task_id: int, db: Session = Depends(get_db)):
    task = db.query(Task).filter(Task.id == task_id).first()

    if not task:
        raise HTTPException(status_code=404, detail="Task not found")

    return task


@router.patch("/{task_id}", response_model=TaskResponse)
def update_task(
    task_id: int,
    data: TaskUpdate,
    db: Session = Depends(get_db)
):
    allowed_statuses = {"pending", "running", "completed", "failed"}

    if data.status not in allowed_statuses:
        raise HTTPException(status_code=400, detail="Invalid task status")

    task = db.query(Task).filter(Task.id == task_id).first()

    if not task:
        raise HTTPException(status_code=404, detail="Task not found")

    task.status = data.status
    db.commit()
    db.refresh(task)

    return task


@router.post("/{task_id}/execute", response_model=TaskResponse)
def run_task(task_id: int, db: Session = Depends(get_db)):
    task = execute_task(task_id, db)

    if not task:
        raise HTTPException(
            status_code=404,
            detail="Task not found"
        )

    return task



@router.get("/sonar/quality-gate", tags=["SonarQube"])
def sonar_quality_gate():
    try:
        client = SonarQubeClient()
        return client.get_quality_gate()
    except Exception as exc:
        raise HTTPException(
            status_code=502,
            detail=f"SonarQube request failed: {str(exc)}"
        )


@router.get("/sonar/issues", tags=["SonarQube"])
def sonar_issues():
    try:
        client = SonarQubeClient()
        return client.get_issues()
    except Exception as exc:
        raise HTTPException(
            status_code=502,
            detail=f"SonarQube request failed: {str(exc)}"
        )
