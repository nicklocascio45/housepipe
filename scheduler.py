from integrations.stocks import fetch_stock

from apscheduler.schedulers.background import BackgroundScheduler

scheduler = BackgroundScheduler()

scheduler.add_job(fetch_stock, id="initial_fetch_stock")
scheduler.add_job(fetch_stock, "interval", minutes=10, id="fetch_stock")
