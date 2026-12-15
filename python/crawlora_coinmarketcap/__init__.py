"""Typed CoinMarketCap client for the Crawlora hosted API."""

from .platform import CoinMarketCapClient, AsyncCoinMarketCapClient
from .client import CrawloraClientError, CrawloraError, CrawloraNetworkError, CrawloraServerError
from .operations import OPERATION_COUNT, OPERATION_IDS, PLATFORM

Client = CoinMarketCapClient
AsyncClient = AsyncCoinMarketCapClient
__version__ = '0.1.0'
DISPLAY_NAME = 'CoinMarketCap'
PLATFORM = 'coinmarketcap'
CONTRACT_REVISION = 'sha256:039af7aa0927c2fa0d3fca6b8a8274508f5f0396220a379eb7c78ffb5f3e3f09'

__all__ = [
    "CoinMarketCapClient", "AsyncCoinMarketCapClient", "Client", "AsyncClient",
    "CrawloraError", "CrawloraClientError", "CrawloraServerError", "CrawloraNetworkError",
    "DISPLAY_NAME", "PLATFORM", "CONTRACT_REVISION", "OPERATION_COUNT", "OPERATION_IDS", "__version__",
]
