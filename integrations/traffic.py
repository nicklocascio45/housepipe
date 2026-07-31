from datetime import datetime

import httpx
from pydantic import BaseModel, computed_field

from cache import store
from config import settings

class Location(BaseModel):
    name: str
    lat: float
    lng: float 


class Route(BaseModel):
    origin: Location
    dest: Location


class Traffic(BaseModel):
    origin: str
    dest: str
    travelTimeInSeconds: int
    trafficDelayInSeconds: int
    departureTime: datetime
    arrivalTime: datetime

    @computed_field
    @property
    def travel_mins(self) -> int:
        return round(self.travelTimeInSeconds / 60)

    @computed_field
    @property
    def traffic_mins(self) -> int:
        return round(self.trafficDelayInSeconds / 60)


def init_routes() -> list[Route]:
    home = Location(
        name="Home",
        lat=47.62417,
        lng=-122.33016,
    )
    raging = Location(
        name="Raging",
        lat=47.50944,
        lng=-121.84392,
    )
    tiger = Location(
        name="Tiger",
        lat=47.46798,
        lng=-121.93654,
    )
    return [
        Route(origin=home, dest=raging),
        Route(origin=home, dest=tiger),
    ]


def fetch_traffic():
    base_url = "https://api.tomtom.com/routing/1"
    routes = init_routes()

    route_traffic = []
    for route in routes:
        coord_str = f"{route.origin.lat},{route.origin.lng}:{route.dest.lat},{route.dest.lng}"
        route_url = f"{base_url}/calculateRoute/{coord_str}/json"

        response = httpx.get(
            url=route_url,
            params={
                "instructionsType": "text",
                "routeType": "fastest",
                "traffic": True,
                "avoid": "tollRoads",
                "travelMode": "car",
                "key": settings.tomtom_api_key,
            }
        )
        traffic_info = response.json()["routes"][0]["summary"]
        traffic = Traffic(
            origin=route.origin.name,
            dest=route.dest.name,
            **traffic_info
        )
        route_traffic.append(traffic)        

    store["traffic"] = route_traffic
