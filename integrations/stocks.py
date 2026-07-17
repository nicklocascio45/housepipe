import httpx
from pydantic import BaseModel

from cache import store
from config import settings


class Stock(BaseModel):
    symbol: str
    open: float
    high: float
    low: float
    price: float
    volume: int
    latest_trading_day: str
    previous_close: float
    change: float
    change_percent: str


def fetch_stock():
    r = httpx.get(f"https://www.alphavantage.co/query?function=GLOBAL_QUOTE&symbol=IBM&apikey={settings.alpha_vantage_api_key}")
    data = r.json().get("Global Quote")

    if data is None:
        return

    final_data = {}
    for key, val in data.items():
        final_data[key.split(". ")[-1].replace(" ", "_")] = val

    stock = Stock.model_validate(final_data)

    store["stocks"] = stock
