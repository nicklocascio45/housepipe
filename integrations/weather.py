import json

import httpx
from pydantic import BaseModel

from cache import store
from config import settings


class Location(BaseModel):
    name: str


class Current(BaseModel):


class Forecast(BaseModel):


class Weather(BaseModel):



def fetch_weather():
    base_url = "http://api.weatherapi.com/v1"
    forecast_url = f"{base_url}/forecast.json"

    response = httpx.get(
        url=forecast_url,
        params={
            "key": settings.weather_api_key,
            "q": "Seattle",
            "days": 3,
            "aqi": "yes",
        }
    )

    with open("response.json", "w") as f:
        f.write(json.dumps(response.json()))


fetch_weather()
