from fastapi import APIRouter

from cache import store
from integrations.news import News

router = APIRouter()

@router.get("/news")
def get_news():
    data: News = store.get("news")
    if data is None:
        return {"error": "No news available"}

    return data
