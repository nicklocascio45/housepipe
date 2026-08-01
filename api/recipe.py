from fastapi import APIRouter

from cache import store
from integrations.recipe import Recipe

router = APIRouter()

@router.get("/recipe")
def get_recipe():
    data: Recipe = store.get("recipe")
    if data is None:
        return {"error": "No recipe available"}

    return data
