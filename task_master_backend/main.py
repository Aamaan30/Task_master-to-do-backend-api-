from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from settings import settings
from database import engine, Base
from controllers.todo_controller import todo_router
from controllers.auth_controller import auth_router

tags_metadata = [
    {"name": "auth", "description": "User registration, login, and token refresh."},
    {"name": "todos", "description": "CRUD for tasks with filtering and pagination."},
]

app = FastAPI(
    title=settings.app_name,
    version="1.0.0",
    description="Task Master API with JWT auth, refresh tokens, pagination/filters, and Alembic migrations.",
    openapi_tags=tags_metadata,
    contact={"name": "Task Master Team", "email": "support@example.com"},
    license_info={"name": "MIT"},
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=settings.cors_origins,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(auth_router)
app.include_router(todo_router)

@app.on_event("startup")
async def on_startup():
    # Dev convenience: auto-create if not using Alembic yet.
    async with engine.begin() as conn:
        await conn.run_sync(Base.metadata.create_all)
