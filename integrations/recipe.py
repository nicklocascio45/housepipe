import httpx
from pydantic import BaseModel

from cache import store
from config import settings


class Ingredient(BaseModel):
    id: int
    name: str
    category: str
    quantity: float
    unit: str
    optional: bool


class Recipe(BaseModel):
    name: str
    difficulty: str
    cuisine: str
    prep_time: int
    cook_time: int
    ingredients: list[Ingredient]


def fetch_recipe():
    base_url = "https://recipeapi.io/api/v1"
    recipe_url = f"{base_url}/recipes/random"
 
    response = httpx.get(
        url=recipe_url,
        params={
            "meal_type": "main",
            "dietary_tags": "dairy_free",
        },
        headers={
            "Authorization": f"Bearer {settings.recipe_api_key}"
        }
    )
    recipe_info = response.json()["data"]
    recipe = Recipe(**recipe_info)

    store["recipe"] = recipe
