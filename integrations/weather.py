import httpx
from pydantic import BaseModel

from cache import store
from config import settings

class Condition(BaseModel):
    text: str
    icon: str


class Details(BaseModel):
    temp_f: float
    condition: Condition
    wind_mph: float
    cloud: int
    chance_of_rain: int
    chance_of_snow: int


class Day(BaseModel):
    maxtemp_f: float
    mintemp_f: float
    avgtemp_f: float
    daily_chance_of_rain: int
    daily_chance_of_snow: int
    condition: Condition
    uv: float


class Astro(BaseModel):
    sunrise: str
    sunset: str
    moon_phase: str


class Forecast(BaseModel):
    date: str
    day: Day
    astro: Astro
    hour: list[Details]


class Weather(BaseModel):
    city: str
    current: Details
    forecast: list[Forecast]


def fetch_weather():
    forecast_url = "http://api.weatherapi.com/v1/forecast.json"
    cities = [
        "Seattle",
        "Denver",
    ]

    weather_data = []
    for city in cities:
        response = httpx.get(
            url=forecast_url,
            params={
                "key": settings.weather_api_key,
                "q": city,
                "days": 3,
            }
        )
        response = response.json()
        current = response["current"]
        forecast_days = response["forecast"]["forecastday"]

        weather = Weather(
            city=city,
            current=Details(**current),
            forecast=[Forecast(**day) for day in forecast_days],
        )
        weather_data.append(weather)

    store["weather"] = weather_data
