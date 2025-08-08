from pydantic import BaseModel, Field, ConfigDict
from datetime import datetime

class TodoBase(BaseModel):
    title: str = Field(min_length=1, max_length=255)
    description: str | None = Field(default=None, max_length=2000)
    is_completed: bool = False
    due_date: datetime | None = None

class TodoCreate(TodoBase):
    pass

class TodoUpdate(BaseModel):
    title: str | None = Field(default=None, min_length=1, max_length=255)
    description: str | None = Field(default=None, max_length=2000)
    is_completed: bool | None = None
    due_date: datetime | None = None

class TodoRead(TodoBase):
    id: int
    created_at: datetime
    model_config = ConfigDict(from_attributes=True)
