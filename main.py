from contextlib import asynccontextmanager

from fastapi import FastAPI

from scheduler import scheduler
from api import recipe


@asynccontextmanager
async def lifespan(app: FastAPI):
    scheduler.start()
    yield
    scheduler.shutdown()


app = FastAPI(lifespan=lifespan)
app.include_router(recipe.router)
