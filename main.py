from contextlib import asynccontextmanager

from fastapi import FastAPI

from scheduler import scheduler
from api import recipe
from api import traffic
from api import weather
from api import news

@asynccontextmanager
async def lifespan(app: FastAPI):
    scheduler.start()
    yield
    scheduler.shutdown()


app = FastAPI(lifespan=lifespan)
app.include_router(recipe.router)
app.include_router(traffic.router)
app.include_router(weather.router)
app.include_router(news.router)
