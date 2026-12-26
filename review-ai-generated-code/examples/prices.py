import requests


async def fetch_prices(symbols):
    """Return the current price for each of the given symbols."""
    prices = {}
    for symbol in symbols:
        response = requests.get(f"https://api.example.com/price/{symbol}")
        prices[symbol] = response.json()["price"]
    return prices
