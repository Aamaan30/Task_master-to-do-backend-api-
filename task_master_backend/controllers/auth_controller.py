from fastapi import APIRouter, Depends, status, Header, HTTPException
from typing import Annotated
from sqlalchemy.ext.asyncio import AsyncSession
from database import get_session
from schemas.user import UserCreate, UserRead, TokenPair, TokenRefreshRequest
from services.user_service import UserService
from security import decode_token, create_access_token

auth_router = APIRouter(prefix="/auth", tags=["auth"])

SessionDep = Annotated[AsyncSession, Depends(get_session)]

@auth_router.post("/register", response_model=UserRead, status_code=status.HTTP_201_CREATED)
async def register(payload: UserCreate, session: SessionDep):
    svc = UserService(session)
    return await svc.register(payload)

@auth_router.post("/login", response_model=TokenPair)
async def login(payload: UserCreate, session: SessionDep):
    # Reuse UserCreate shape for email+password
    svc = UserService(session)
    return await svc.login(payload.email, payload.password)

@auth_router.post("/refresh", response_model=TokenPair)
async def refresh(payload: TokenRefreshRequest):
    try:
        decoded = decode_token(payload.refresh_token)
        if decoded.get("type") != "refresh":
            raise ValueError("Wrong token type")
        user_id = decoded.get("sub")
        new_access = create_access_token(user_id)
        # Optional: rotate refresh token for better security (return a new one)
        from security import create_refresh_token
        new_refresh = create_refresh_token(user_id)
        return TokenPair(access_token=new_access, refresh_token=new_refresh)
    except Exception:
        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail="Invalid refresh token")
