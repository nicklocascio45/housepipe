import json

import httpx

from cache import store
from config import settings

"""
arts
automobiles
books/review
business
fashion
food
health
home
insider
magazine
movies
nyregion
obituaries
opinion
politics
realestate
science
sports
sundayreview
technology
theater
t-magazine
travel
upshot
us
world
"""


def fetch_news():
    section = "technology"
    base_url = "https://api.nytimes.com/svc/topstories/v2"
    story_url = f"{base_url}/{section}.json"
 
    response = httpx.get(
        url=story_url,
        params={
            "api-key": settings.nytimes_api_key,
        }
    )

    with open("response.json", "w") as f:
        f.write(json.dumps(response.json()))


fetch_news()
