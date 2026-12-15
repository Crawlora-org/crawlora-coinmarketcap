# crawlora-coinmarketcap — CoinMarketCap API client for Python

Python client for Crawlora's hosted CoinMarketCap API. It exposes 18 API endpoints covering cryptocurrency listings and quotes, asset categories, global metrics, and market indices. Requests go to [Crawlora](https://crawlora.net/?utm_source=pypi&utm_medium=referral&utm_campaign=platform-clients&utm_content=coinmarketcap-python-homepage); the package does not run a browser or scrape
CoinMarketCap locally. A Crawlora account and `CRAWLORA_API_KEY` are required,
and API use is billed under your Crawlora account. Crawlora is independent from and not endorsed by
CoinMarketCap or its owners.

[Try in Playground](https://crawlora.net/playground?utm_source=pypi&utm_medium=referral&utm_campaign=platform-clients&utm_content=coinmarketcap-python-playground) · [Sign up](https://crawlora.net/signup?utm_source=pypi&utm_medium=referral&utm_campaign=platform-clients&utm_content=coinmarketcap-python-signup) · [Get an API key](https://crawlora.net/app/api-keys?utm_source=pypi&utm_medium=referral&utm_campaign=platform-clients&utm_content=coinmarketcap-python-api-keys) · [Pricing](https://crawlora.net/pricing?utm_source=pypi&utm_medium=referral&utm_campaign=platform-clients&utm_content=coinmarketcap-python-pricing)

## Install

```sh
python -m pip install crawlora-coinmarketcap
```

## Get an API key

Create an account at [crawlora.net](https://crawlora.net/signup?utm_source=pypi&utm_medium=referral&utm_campaign=platform-clients&utm_content=coinmarketcap-python-signup), then open the [Crawlora console](https://crawlora.net/app?utm_source=pypi&utm_medium=referral&utm_campaign=platform-clients&utm_content=coinmarketcap-python-console) for API-key setup. Set your key in the shell before running the client:

```sh
export CRAWLORA_API_KEY="your-crawlora-api-key"
```

## Use

Save this example as `example.py`, then run `python example.py` after installing the package and setting your API key.

```python
import os

from crawlora_coinmarketcap import CoinMarketCapClient

api_key = os.environ.get("CRAWLORA_API_KEY")
if not api_key:
    raise RuntimeError("Set CRAWLORA_API_KEY before running this example.")

with CoinMarketCapClient(api_key=api_key) as client:
    result_1 = client.categories(start=1, limit=10)
    print(result_1)
    result_2 = client.altcoin_season()
    print(result_2)
```

The package also exports `Client` as an alias for `CoinMarketCapClient`. Operation
methods are available directly in snake_case and through the `coinmarketcap`
group. The async package client is `AsyncCoinMarketCapClient`; see the [online
endpoint and parameter reference](https://github.com/Crawlora-org/crawlora-coinmarketcap/blob/main/docs/usage.md) and [runnable example](https://github.com/Crawlora-org/crawlora-coinmarketcap/blob/main/examples/python.py).

### Async usage

The package also exports `AsyncClient` for asynchronous requests:

```python
import asyncio
import os

from crawlora_coinmarketcap import AsyncClient

async def main():
    api_key = os.environ.get("CRAWLORA_API_KEY")
    if not api_key:
        raise RuntimeError("Set CRAWLORA_API_KEY before running this example.")
    async with AsyncClient(api_key=api_key) as client:
        result_1 = await client.categories(start=1, limit=10)
        print(result_1)

asyncio.run(main())
```

See the [runnable example](https://github.com/Crawlora-org/crawlora-coinmarketcap/blob/main/examples/python.py) for a complete usage example.

## Supported CoinMarketCap API endpoints

This package exposes every route below through direct snake_case methods and the `coinmarketcap` group. See the [endpoint and parameter reference](https://github.com/Crawlora-org/crawlora-coinmarketcap/blob/main/docs/usage.md) for complete input details.

| Method | Endpoint | API operation | Description |
| --- | --- | --- | --- |
| `GET` | `/coinmarketcap/altcoin-season` | `coinmarketcap-altcoin-season` | Get the CMC Altcoin Season index |
| `GET` | `/coinmarketcap/altcoin-season/history` | `coinmarketcap-altcoin-season-history` | Get CMC Altcoin Season history |
| `GET` | `/coinmarketcap/cryptocurrency/categories` | `coinmarketcap-categories` | List CoinMarketCap categories |
| `GET` | `/coinmarketcap/cryptocurrency/category` | `coinmarketcap-category` | Get one CoinMarketCap category |
| `GET` | `/coinmarketcap/cryptocurrency/info` | `coinmarketcap-info` | Get CoinMarketCap cryptocurrency metadata |
| `GET` | `/coinmarketcap/cryptocurrency/listings` | `coinmarketcap-listings` | List CoinMarketCap cryptocurrencies |
| `GET` | `/coinmarketcap/cryptocurrency/map` | `coinmarketcap-map` | Get the CoinMarketCap cryptocurrency id map |
| `GET` | `/coinmarketcap/cryptocurrency/quotes` | `coinmarketcap-quotes` | Get CoinMarketCap latest quotes |
| `GET` | `/coinmarketcap/exchange/map` | `coinmarketcap-exchange-map` | Get the CoinMarketCap exchange id map |
| `GET` | `/coinmarketcap/fear-and-greed` | `coinmarketcap-fear-greed` | Get the CMC Fear and Greed index |
| `GET` | `/coinmarketcap/fear-and-greed/history` | `coinmarketcap-fear-greed-history` | Get CMC Fear and Greed history |
| `GET` | `/coinmarketcap/global-metrics` | `coinmarketcap-global-metrics` | Get CoinMarketCap global market metrics |
| `GET` | `/coinmarketcap/index/cmc100` | `coinmarketcap-cmc100` | Get the latest CMC 100 index |
| `GET` | `/coinmarketcap/index/cmc100/history` | `coinmarketcap-cmc100-history` | Get CMC 100 index history |
| `GET` | `/coinmarketcap/index/cmc20` | `coinmarketcap-cmc20` | Get the latest CMC 20 index |
| `GET` | `/coinmarketcap/index/cmc20/history` | `coinmarketcap-cmc20-history` | Get CMC 20 index history |
| `GET` | `/coinmarketcap/simple/price` | `coinmarketcap-simple-price` | Get CoinMarketCap simple prices |
| `GET` | `/coinmarketcap/tools/price-conversion` | `coinmarketcap-price-conversion` | Convert an amount with CoinMarketCap prices |

## Configuration

Pass your key through `api_key` or read `CRAWLORA_API_KEY` from the environment.
Keep credentials out of source control and logs. Requests go to Crawlora's
hosted API.
