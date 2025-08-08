from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select, delete, and_
from typing import Sequence
from datetime import datetime
from models.todo import Todo

class TodoRepository:
    def __init__(self, session: AsyncSession):
        self.session = session

    async def list_filtered(
        self,
        owner_id: int | None,
        is_completed: bool | None,
        due_before: datetime | None,
        search: str | None,
        limit: int,
        offset: int,
    ) -> tuple[list[Todo], int]:
        conds = []
        if owner_id is not None:
            conds.append(Todo.owner_id == owner_id)
        if is_completed is not None:
            conds.append(Todo.is_completed == is_completed)
        if due_before is not None:
            conds.append(Todo.due_date != None)  # noqa
            conds.append(Todo.due_date <= due_before)
        if search:
            like = f"%{search.strip()}%"
            conds.append(Todo.title.ilike(like))

        where = and_(*conds) if conds else None

        # total count
        total_stmt = select(Todo).where(where) if where is not None else select(Todo)
        total_res = await self.session.execute(total_stmt)
        total = len(total_res.scalars().all())

        # page
        stmt = (select(Todo).where(where) if where is not None else select(Todo)).order_by(Todo.id.desc()).limit(limit).offset(offset)
        res = await self.session.execute(stmt)
        return res.scalars().all(), total

    async def get_by_id(self, todo_id: int) -> Todo | None:
        res = await self.session.execute(select(Todo).where(Todo.id == todo_id))
        return res.scalars().first()

    async def create(self, data: dict) -> Todo:
        obj = Todo(**data)
        self.session.add(obj)
        await self.session.commit()
        await self.session.refresh(obj)
        return obj

    async def update(self, todo_id: int, data: dict) -> Todo | None:
        obj = await self.get_by_id(todo_id)
        if not obj:
            return None
        for k, v in data.items():
            setattr(obj, k, v)
        await self.session.commit()
        await self.session.refresh(obj)
        return obj

    async def delete(self, todo_id: int) -> bool:
        res = await self.session.execute(delete(Todo).where(Todo.id == todo_id))
        await self.session.commit()
        return res.rowcount > 0
