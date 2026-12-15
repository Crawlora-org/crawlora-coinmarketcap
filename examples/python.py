import os

from crawlora_coinmarketcap import CoinMarketCapClient

api_key = os.environ.get("CRAWLORA_API_KEY")
if not api_key:
    raise RuntimeError("Set CRAWLORA_API_KEY before running this example.")

with CoinMarketCapClient(api_key=api_key) as client:
    categories = client.categories(start=1, limit=10)
    print('categories', categories)
    altcoin_season = client.altcoin_season()
    print('altcoin_season', altcoin_season)
