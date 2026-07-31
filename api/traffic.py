from fastapi import APIRouter

from cache import store
from integrations.traffic import Traffic

router = APIRouter()

@router.get("/traffic")
def get_traffic():
    data: Traffic = store.get("traffic")
    if data is None:
        return {"error": "No traffic data available"}

    return data
