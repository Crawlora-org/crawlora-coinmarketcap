"""Platform-specific convenience clients."""
from __future__ import annotations
from typing import Any
from .client import CrawloraClient
from .async_client import AsyncCrawloraClient

class CoinMarketCapClient(CrawloraClient):
    """Synchronous CoinMarketCap API client."""
    def __init__(self, *args: Any, **kwargs: Any) -> None:
        kwargs.setdefault('user_agent', 'crawlora-coinmarketcap-python/0.1.0')
        super().__init__(*args, **kwargs)

    def altcoin_season(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('coinmarketcap-altcoin-season', params, response_type=response_type, timeout=timeout, headers=headers)

    def altcoin_season_history(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('coinmarketcap-altcoin-season-history', params, response_type=response_type, timeout=timeout, headers=headers)

    def categories(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('coinmarketcap-categories', params, response_type=response_type, timeout=timeout, headers=headers)

    def category(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('coinmarketcap-category', params, response_type=response_type, timeout=timeout, headers=headers)

    def info(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('coinmarketcap-info', params, response_type=response_type, timeout=timeout, headers=headers)

    def listings(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('coinmarketcap-listings', params, response_type=response_type, timeout=timeout, headers=headers)

    def map(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('coinmarketcap-map', params, response_type=response_type, timeout=timeout, headers=headers)

    def quotes(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('coinmarketcap-quotes', params, response_type=response_type, timeout=timeout, headers=headers)

    def exchange_map(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('coinmarketcap-exchange-map', params, response_type=response_type, timeout=timeout, headers=headers)

    def fear_greed(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('coinmarketcap-fear-greed', params, response_type=response_type, timeout=timeout, headers=headers)

    def fear_greed_history(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('coinmarketcap-fear-greed-history', params, response_type=response_type, timeout=timeout, headers=headers)

    def global_metrics(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('coinmarketcap-global-metrics', params, response_type=response_type, timeout=timeout, headers=headers)

    def cmc100(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('coinmarketcap-cmc100', params, response_type=response_type, timeout=timeout, headers=headers)

    def cmc100_history(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('coinmarketcap-cmc100-history', params, response_type=response_type, timeout=timeout, headers=headers)

    def cmc20(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('coinmarketcap-cmc20', params, response_type=response_type, timeout=timeout, headers=headers)

    def cmc20_history(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('coinmarketcap-cmc20-history', params, response_type=response_type, timeout=timeout, headers=headers)

    def simple_price(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('coinmarketcap-simple-price', params, response_type=response_type, timeout=timeout, headers=headers)

    def price_conversion(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('coinmarketcap-price-conversion', params, response_type=response_type, timeout=timeout, headers=headers)

class AsyncCoinMarketCapClient(AsyncCrawloraClient):
    """Asynchronous CoinMarketCap API client."""
    def __init__(self, *args: Any, **kwargs: Any) -> None:
        kwargs.setdefault('user_agent', 'crawlora-coinmarketcap-python/0.1.0')
        super().__init__(*args, **kwargs)

    async def altcoin_season(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('coinmarketcap-altcoin-season', params, response_type=response_type, timeout=timeout, headers=headers)

    async def altcoin_season_history(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('coinmarketcap-altcoin-season-history', params, response_type=response_type, timeout=timeout, headers=headers)

    async def categories(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('coinmarketcap-categories', params, response_type=response_type, timeout=timeout, headers=headers)

    async def category(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('coinmarketcap-category', params, response_type=response_type, timeout=timeout, headers=headers)

    async def info(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('coinmarketcap-info', params, response_type=response_type, timeout=timeout, headers=headers)

    async def listings(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('coinmarketcap-listings', params, response_type=response_type, timeout=timeout, headers=headers)

    async def map(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('coinmarketcap-map', params, response_type=response_type, timeout=timeout, headers=headers)

    async def quotes(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('coinmarketcap-quotes', params, response_type=response_type, timeout=timeout, headers=headers)

    async def exchange_map(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('coinmarketcap-exchange-map', params, response_type=response_type, timeout=timeout, headers=headers)

    async def fear_greed(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('coinmarketcap-fear-greed', params, response_type=response_type, timeout=timeout, headers=headers)

    async def fear_greed_history(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('coinmarketcap-fear-greed-history', params, response_type=response_type, timeout=timeout, headers=headers)

    async def global_metrics(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('coinmarketcap-global-metrics', params, response_type=response_type, timeout=timeout, headers=headers)

    async def cmc100(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('coinmarketcap-cmc100', params, response_type=response_type, timeout=timeout, headers=headers)

    async def cmc100_history(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('coinmarketcap-cmc100-history', params, response_type=response_type, timeout=timeout, headers=headers)

    async def cmc20(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('coinmarketcap-cmc20', params, response_type=response_type, timeout=timeout, headers=headers)

    async def cmc20_history(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('coinmarketcap-cmc20-history', params, response_type=response_type, timeout=timeout, headers=headers)

    async def simple_price(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('coinmarketcap-simple-price', params, response_type=response_type, timeout=timeout, headers=headers)

    async def price_conversion(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('coinmarketcap-price-conversion', params, response_type=response_type, timeout=timeout, headers=headers)
