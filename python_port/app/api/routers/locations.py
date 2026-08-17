from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.ext.asyncio import AsyncSession
from app.db.session import get_db
from app.db import models
from pydantic import BaseModel
from sqlalchemy import select

router = APIRouter()

class LocationIn(BaseModel):
    name: str
    address: str | None = None

class LocationOut(BaseModel):
    id: int
    name: str
    address: str | None
    class Config:
        orm_mode = True

@router.get('/locations', response_model=list[LocationOut])
async def list_locations(db: AsyncSession = Depends(get_db)):
    q = await db.execute(select(models.Location))
    return q.scalars().all()

@router.post('/locations', response_model=LocationOut)
async def create_location(payload: LocationIn, db: AsyncSession = Depends(get_db)):
    l = models.Location(name=payload.name, address=payload.address)
    db.add(l)
    await db.commit()
    await db.refresh(l)
    return l
