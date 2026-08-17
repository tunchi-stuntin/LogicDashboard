from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.ext.asyncio import AsyncSession
from app.db.session import get_db
from app.db import models
from pydantic import BaseModel
from sqlalchemy import select

router = APIRouter()

class CreateUser(BaseModel):
    username: str
    email: str

class UserOut(BaseModel):
    id: int
    username: str
    email: str
    is_active: bool

    class Config:
        orm_mode = True

@router.get('/users', response_model=list[UserOut])
async def list_users(db: AsyncSession = Depends(get_db)):
    q = await db.execute(select(models.AppUser))
    users = q.scalars().all()
    return users

@router.get('/users/{user_id}', response_model=UserOut)
async def get_user(user_id: int, db: AsyncSession = Depends(get_db)):
    q = await db.execute(select(models.AppUser).filter(models.AppUser.id == user_id))
    user = q.scalars().first()
    if not user:
        raise HTTPException(status_code=404, detail='User not found')
    return user
