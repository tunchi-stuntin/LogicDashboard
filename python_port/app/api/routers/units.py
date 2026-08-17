from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.ext.asyncio import AsyncSession
from app.db.session import get_db
from app.db import models
from pydantic import BaseModel
from sqlalchemy import select

router = APIRouter()

class UnitIn(BaseModel):
    name: str
    description: str | None = None

class UnitOut(BaseModel):
    id: int
    name: str
    description: str | None
    class Config:
        orm_mode = True

@router.get('/units', response_model=list[UnitOut])
async def list_units(db: AsyncSession = Depends(get_db)):
    q = await db.execute(select(models.Unit))
    return q.scalars().all()

@router.post('/units', response_model=UnitOut)
async def create_unit(payload: UnitIn, db: AsyncSession = Depends(get_db)):
    u = models.Unit(name=payload.name, description=payload.description)
    db.add(u)
    await db.commit()
    await db.refresh(u)
    return u
