from fastapi import HTTPException, status
from sqlalchemy.ext.asyncio import AsyncSession
from repositories.todo_repository import TodoRepository
from schemas.todo import TodoCreate, TodoUpdate, TodoRead
from datetime import datetime

class TodoService:
    def __init__(self, session: AsyncSession):
        self.repo = TodoRepository(session)

    async def list_todos(
        self,
        owner_id: int | None,
        is_completed: bool | None,
        due_before: datetime | None,
        search: str | None,
        limit: int,
        offset: int,
    ) -> dict:
        items, total = await self.repo.list_filtered(owner_id, is_completed, due_before, search, limit, offset)
        return {
            "total": total,
            "limit": limit,
            "offset": offset,
            "items": [TodoRead.model_validate(x) for x in items],
        }

    async def get_todo(self, todo_id: int) -> TodoRead:
        obj = await self.repo.get_by_id(todo_id)
        if not obj:
            raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Todo not found")
        return TodoRead.model_validate(obj)

    async def create_todo(self, payload: TodoCreate, owner_id: int | None) -> TodoRead:
        data = payload.model_dump()
        data["owner_id"] = owner_id
        obj = await self.repo.create(data)
        return TodoRead.model_validate(obj)

    async def update_todo(self, todo_id: int, payload: TodoUpdate) -> TodoRead:
        data = payload.model_dump(exclude_unset=True)
        obj = await self.repo.update(todo_id, data)
        if not obj:
            raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Todo not found")
        return TodoRead.model_validate(obj)

    async def delete_todo(self, todo_id: int) -> None:
        ok = await self.repo.delete(todo_id)
        if not ok:
            raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Todo not found")
