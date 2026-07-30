from integrations.recipe import fetch_recipe

from apscheduler.schedulers.background import BackgroundScheduler

scheduler = BackgroundScheduler()

scheduler.add_job(fetch_recipe, id="initial_fetch_recipe")
scheduler.add_job(fetch_recipe, "interval", minutes=60, id="fetch_recipe")
