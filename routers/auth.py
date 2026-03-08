from fastapi import APIRouter, Depends, HTTPException

from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy.future import select

from database import get_db
from models import User

from schemas.auth import SignupRequest, LoginRequest

from services.security import (
    hash_password,
    verify_password,
    create_token,
    get_current_user
)

router = APIRouter(prefix="/api/auth", tags=["auth"])


@router.post("/signup")
async def signup(data: SignupRequest, db: AsyncSession = Depends(get_db)):

    result = await db.execute(
        select(User).where(User.email == data.email)
    )

    existing = result.scalar_one_or_none()

    if existing:
        raise HTTPException(400, "Email already exists")

    user = User(
        name=data.name,
        email=data.email,
        password_hash=hash_password(data.password)
    )

    db.add(user)
    await db.commit()
    await db.refresh(user)

    token = create_token(user)

    return {"access_token": token}


@router.post("/login")
async def login(data: LoginRequest, db: AsyncSession = Depends(get_db)):

    result = await db.execute(
        select(User).where(User.email == data.email)
    )

    user = result.scalar_one_or_none()

    if not user:
        raise HTTPException(401, "Invalid credentials")

    if not verify_password(data.password, user.password_hash):
        raise HTTPException(401, "Invalid credentials")

    token = create_token(user)

    return {"access_token": token}


@router.get("/me")
async def me(user: User = Depends(get_current_user)):

    return {
        "user": {
            "sub": str(user.id),
            "email": user.email,
            "name": user.name
        }
    }