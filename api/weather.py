from fastapi import APIRouter

from cache import store
from integrations.weather import Weather

router = APIRouter()

@router.get("/weather")
def get_weather():
    data: Weather = store.get("weather")
    if data is None:
        return {"error": "No weather data available"}

    return data
