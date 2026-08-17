from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.ext.asyncio import AsyncSession
from app.db.session import get_db
from app.db import models
from app.utils import security
from pydantic import BaseModel
from datetime import timedelta
from sqlalchemy import select

router = APIRouter()

class Token(BaseModel):
    access_token: str
    token_type: str = "bearer"

class UserCreate(BaseModel):
    username: str
    email: str
    password: str

class UserOut(BaseModel):
    id: int
    username: str
    email: str
    is_active: bool

    class Config:
        orm_mode = True

@router.post('/auth/register', response_model=UserOut)
async def register(payload: UserCreate, db: AsyncSession = Depends(get_db)):
    q = await db.execute(select(models.AppUser).filter((models.AppUser.username == payload.username) | (models.AppUser.email == payload.email)))
    existing = q.scalars().first()
    if existing:
        raise HTTPException(status_code=400, detail="User with that username or email already exists")
    user = models.AppUser(username=payload.username, email=payload.email, hashed_password=security.get_password_hash(payload.password))
    db.add(user)
    await db.commit()
    await db.refresh(user)
    return user

@router.post('/auth/token', response_model=Token)
async def login_for_access_token(form_data: UserCreate, db: AsyncSession = Depends(get_db)):
    # For simplicity, we accept username/email + password in the same model
    q = await db.execute(select(models.AppUser).filter((models.AppUser.username == form_data.username) | (models.AppUser.email == form_data.username)))
    user = q.scalars().first()
    if not user or not security.verify_password(form_data.password, user.hashed_password):
        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail="Incorrect credentials")
    access_token = security.create_access_token({"sub": str(user.id)})
    return {"access_token": access_token}
