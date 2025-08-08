from fastapi import APIRouter, Depends, status, HTTPException
from typing import Annotated
from sqlalchemy.ext.asyncio import AsyncSession
from database import get_session
from services.todo_service import TodoService
from schemas.todo import TodoCreate, TodoUpdate, TodoRead
from datetime import datetime
from fastapi.security import HTTPBearer, HTTPAuthorizationCredentials
from security import decode_token

todo_router = APIRouter(prefix="/todos", tags=["todos"])

SessionDep = Annotated[AsyncSession, Depends(get_session)]
auth_scheme = HTTPBearer(auto_error=False)

def get_current_user_id(credentials: HTTPAuthorizationCredentials | None = Depends(auth_scheme)) -> int | None:
    if not credentials:
        return None
    try:
        data = decode_token(credentials.credentials)
        if data.get("type") != "access":
            return None
        return int(data.get("sub"))
    except Exception:
        return None

@todo_router.get("", response_model=dict)
async def list_todos(
    session: SessionDep,
    user_id: int | None = Depends(get_current_user_id),
    is_completed: bool | None = None,
    due_before: datetime | None = None,
    search: str | None = None,
    limit: int = 20,
    offset: int = 0,
):
    svc = TodoService(session)
    return await svc.list_todos(user_id, is_completed, due_before, search, limit, offset)

@todo_router.get("/{todo_id}", response_model=TodoRead)
async def get_todo(todo_id: int, session: SessionDep):
    svc = TodoService(session)
    return await svc.get_todo(todo_id)

@todo_router.post("", response_model=TodoRead, status_code=status.HTTP_201_CREATED)
async def create_todo(payload: TodoCreate, session: SessionDep, user_id: int | None = Depends(get_current_user_id)):
    svc = TodoService(session)
    return await svc.create_todo(payload, owner_id=user_id)

@todo_router.put("/{todo_id}", response_model=TodoRead)
async def update_todo(todo_id: int, payload: TodoUpdate, session: SessionDep):
    svc = TodoService(session)
    return await svc.update_todo(todo_id, payload)

@todo_router.delete("/{todo_id}", status_code=status.HTTP_204_NO_CONTENT)
async def delete_todo(todo_id: int, session: SessionDep):
    svc = TodoService(session)
    await svc.delete_todo(todo_id)
    return None
