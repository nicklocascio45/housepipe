import json

import httpx

from cache import store
from config import settings


HOME_LAT=47.62417
HOME_LNG=-122.33016
RAGING_LAT=47.50944
RAGING_LNG=-121.84392


def fetch_traffic():
    base_url = "https://api.tomtom.com/routing/1"
    route_url = f"{base_url}/calculateRoute/{HOME_LAT},{HOME_LNG}:{RAGING_LAT},{RAGING_LNG}/json"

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

    with open("response.json", "w") as f:
        f.write(json.dumps(response.json()))


fetch_traffic()
