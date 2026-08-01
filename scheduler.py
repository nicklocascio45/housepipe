from integrations.recipe import fetch_recipe
from integrations.traffic import fetch_traffic
from integrations.weather import fetch_weather
from integrations.news import fetch_news

from apscheduler.schedulers.background import BackgroundScheduler

scheduler = BackgroundScheduler()

scheduler.add_job(fetch_recipe, id="initial_fetch_recipe")
scheduler.add_job(fetch_recipe, "interval", minutes=60, id="fetch_recipe")

scheduler.add_job(fetch_traffic, id="initial_fetch_traffic")
scheduler.add_job(fetch_traffic, "interval", minutes=60, id="fetch_traffic")

scheduler.add_job(fetch_weather, id="initial_fetch_weather")
scheduler.add_job(fetch_weather, "interval", minutes=60, id="fetch_weather")

scheduler.add_job(fetch_news, id="initial_fetch_news")
scheduler.add_job(fetch_news, "interval", minutes=1440, id="fetch_news")
