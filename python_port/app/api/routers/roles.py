from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.ext.asyncio import AsyncSession
from app.db.session import get_db
from app.db import models
from pydantic import BaseModel
from sqlalchemy import select

router = APIRouter()

class RoleIn(BaseModel):
    name: str
    description: str | None = None

class RoleOut(BaseModel):
    id: int
    name: str
    description: str | None
    class Config:
        orm_mode = True

@router.get('/roles', response_model=list[RoleOut])
async def list_roles(db: AsyncSession = Depends(get_db)):
    q = await db.execute(select(models.Role))
    return q.scalars().all()

@router.post('/roles', response_model=RoleOut)
async def create_role(payload: RoleIn, db: AsyncSession = Depends(get_db)):
    role = models.Role(name=payload.name, description=payload.description)
    db.add(role)
    await db.commit()
    await db.refresh(role)
    return role
