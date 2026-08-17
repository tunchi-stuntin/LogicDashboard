from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.ext.asyncio import AsyncSession
from app.db.session import get_db
from app.db import models
from pydantic import BaseModel
from sqlalchemy import select

router = APIRouter()

class FunctionIn(BaseModel):
    name: str
    description: str | None = None

class FunctionOut(BaseModel):
    id: int
    name: str
    description: str | None
    class Config:
        orm_mode = True

@router.get('/functions', response_model=list[FunctionOut])
async def list_functions(db: AsyncSession = Depends(get_db)):
    q = await db.execute(select(models.Function))
    return q.scalars().all()

@router.post('/functions', response_model=FunctionOut)
async def create_function(payload: FunctionIn, db: AsyncSession = Depends(get_db)):
    f = models.Function(name=payload.name, description=payload.description)
    db.add(f)
    await db.commit()
    await db.refresh(f)
    return f
