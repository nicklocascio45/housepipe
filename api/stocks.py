from fastapi import APIRouter

from cache import store

router = APIRouter()

@router.get("/stocks")
def get_stocks():
    data = store.get("stocks")
    if data is None:
        return {"error": "no data available"}
    
    return data
