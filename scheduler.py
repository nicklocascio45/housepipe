from integrations.recipe import fetch_recipe
from integrations.traffic import fetch_traffic

from apscheduler.schedulers.background import BackgroundScheduler

scheduler = BackgroundScheduler()

scheduler.add_job(fetch_recipe, id="initial_fetch_recipe")
scheduler.add_job(fetch_recipe, "interval", minutes=60, id="fetch_recipe")

scheduler.add_job(fetch_traffic, id="initial_fetch_traffic")
scheduler.add_job(fetch_traffic, "interval", minutes=60, id="fetch_traffic")
