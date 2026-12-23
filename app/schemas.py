
from datetime import datetime
from pydantic import BaseModel, ConfigDict


class TaskCreate(BaseModel):
    title: str
    description: str | None = None


class TaskUpdate(BaseModel):
    status: str


class TaskResponse(BaseModel):
    id: int
    title: str
    description: str | None
    status: str
    attempts: int
    last_error: str | None
    created_at: datetime

    model_config = ConfigDict(from_attributes=True)
