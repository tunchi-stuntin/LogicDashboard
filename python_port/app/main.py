from fastapi import FastAPI
from app.config import settings
from app.db.session import engine, Base
from app.api.routers import auth, users, roles, functions, units, locations, hbm_dashboard

app = FastAPI(title='LogicDashboard (Python Port)')

# include routers
app.include_router(auth.router, prefix='/api')
app.include_router(users.router, prefix='/api')
app.include_router(roles.router, prefix='/api')
app.include_router(functions.router, prefix='/api')
app.include_router(units.router, prefix='/api')
app.include_router(locations.router, prefix='/api')
app.include_router(hbm_dashboard.router, prefix='/api')


@app.on_event('startup')
async def startup():
    # Create tables (development convenience). For production use Alembic migrations.
    async with engine.begin() as conn:
        await conn.run_sync(Base.metadata.create_all)


@app.get('/health')
async def health():
    return {"status": "ok"}
