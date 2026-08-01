import httpx
from pydantic import BaseModel

from cache import store
from config import settings

class Story(BaseModel):
    title: str
    abstract: str
    url: str


class News(BaseModel):
    stories: dict[str, list[Story]]


def fetch_news():
    base_url = "https://api.nytimes.com/svc/topstories/v2"
    sections = [
        "technology",
        "politics",
        "travel",
    ]

    news = {}
    for section in sections:
        response = httpx.get(
            url=f"{base_url}/{section}.json",
            params={
                "api-key": settings.nytimes_api_key,
            }
        )
        response = response.json()
        results = response["results"]

        news[section] = []
        for res in results[:5]:
            news[section].append(Story(**res))

    store["news"] = news
