from fastapi import APIRouter

router = APIRouter()

@router.get('/hbm_dashboard')
async def hbm_dashboard():
    # Placeholder: the original repo referenced an external reporting DB and complex queries.
    # Here we return a mocked summary. Extend with real queries as needed.
    return {
        "summary": {
            "total_users": 42,
            "active_units": 7,
            "incidents_last_24h": 3
        }
    }
