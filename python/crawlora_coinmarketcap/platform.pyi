from __future__ import annotations

import sys
from typing import Any, Callable, Iterable, Iterator, Literal, Mapping, overload

if sys.version_info >= (3, 11):
    from typing import NotRequired, Required, TypedDict, Unpack
else:
    from typing_extensions import NotRequired, Required, TypedDict, Unpack

ResponseType = Literal["auto", "json", "text", "stream"]

class CrawloraError(Exception):
    status: int
    code: int | None
    body: Any
    raw_body: str
    headers: Mapping[str, str]
    request_id: str | None
    def __init__(self, message: str, *, status: int = ..., code: int | None = ..., body: Any = ..., raw_body: str = ..., headers: Mapping[str, str] | None = ..., request_id: str | None = ..., cause: BaseException | None = ...) -> None: ...

class CrawloraClientError(CrawloraError): ...
class CrawloraServerError(CrawloraError): ...
class CrawloraNetworkError(CrawloraError): ...

class _RequestOptions(TypedDict, total=False):
    _response_type: ResponseType
    _timeout: float
    _headers: Mapping[str, str]

ModelAppResponse = TypedDict('ModelAppResponse', {
    'code': NotRequired[int],
    'data': NotRequired[Any],
    'msg': NotRequired[Any],
}, total=False)

ModelCoinmarketcapCoinMarketCapResponseDoc = TypedDict('ModelCoinmarketcapCoinMarketCapResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[dict[str, Any]],
    'msg': NotRequired[str],
}, total=False)

CoinmarketcapAltcoinSeasonResponse = ModelCoinmarketcapCoinMarketCapResponseDoc
CoinmarketcapAltcoinSeasonParams = TypedDict('CoinmarketcapAltcoinSeasonParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
}, total=False)

CoinmarketcapAltcoinSeasonHistoryResponse = ModelCoinmarketcapCoinMarketCapResponseDoc
CoinmarketcapAltcoinSeasonHistoryParams = TypedDict('CoinmarketcapAltcoinSeasonHistoryParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'timeframe': NotRequired[Literal['7d', '30d', '90d']],
}, total=False)

CoinmarketcapCategoriesResponse = ModelCoinmarketcapCoinMarketCapResponseDoc
CoinmarketcapCategoriesParams = TypedDict('CoinmarketcapCategoriesParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'start': NotRequired[int],
    'limit': NotRequired[int],
    'id': NotRequired[str],
    'slug': NotRequired[str],
    'symbol': NotRequired[str],
}, total=False)

CoinmarketcapCategoryResponse = ModelCoinmarketcapCoinMarketCapResponseDoc
CoinmarketcapCategoryParams = TypedDict('CoinmarketcapCategoryParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'id': Required[str],
    'start': NotRequired[int],
    'limit': NotRequired[int],
    'convert': NotRequired[str],
    'convert_id': NotRequired[str],
}, total=False)

CoinmarketcapInfoResponse = ModelCoinmarketcapCoinMarketCapResponseDoc
CoinmarketcapInfoParams = TypedDict('CoinmarketcapInfoParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'id': NotRequired[str],
    'slug': NotRequired[str],
    'symbol': NotRequired[str],
    'address': NotRequired[str],
    'skip_invalid': NotRequired[bool],
    'aux': NotRequired[str],
}, total=False)

CoinmarketcapListingsResponse = ModelCoinmarketcapCoinMarketCapResponseDoc
CoinmarketcapListingsParams = TypedDict('CoinmarketcapListingsParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'start': NotRequired[int],
    'limit': NotRequired[int],
    'price_min': NotRequired[float],
    'price_max': NotRequired[float],
    'market_cap_min': NotRequired[float],
    'market_cap_max': NotRequired[float],
    'volume_24h_min': NotRequired[float],
    'volume_24h_max': NotRequired[float],
    'circulating_supply_min': NotRequired[float],
    'circulating_supply_max': NotRequired[float],
    'percent_change_24h_min': NotRequired[float],
    'percent_change_24h_max': NotRequired[float],
    'convert': NotRequired[str],
    'convert_id': NotRequired[str],
    'sort': NotRequired[Literal['name', 'symbol', 'date_added', 'market_cap', 'market_cap_strict', 'price', 'circulating_supply', 'total_supply', 'max_supply', 'num_market_pairs', 'volume_24h', 'percent_change_1h', 'percent_change_24h', 'percent_change_7d', 'market_cap_by_total_supply_strict', 'volume_7d', 'volume_30d']],
    'sort_dir': NotRequired[Literal['asc', 'desc']],
    'cryptocurrency_type': NotRequired[Literal['all', 'coins', 'tokens']],
    'tag': NotRequired[str],
    'aux': NotRequired[str],
}, total=False)

CoinmarketcapMapResponse = ModelCoinmarketcapCoinMarketCapResponseDoc
CoinmarketcapMapParams = TypedDict('CoinmarketcapMapParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'listing_status': NotRequired[str],
    'start': NotRequired[int],
    'limit': NotRequired[int],
    'sort': NotRequired[Literal['cmc_rank', 'id']],
    'symbol': NotRequired[str],
    'aux': NotRequired[str],
}, total=False)

CoinmarketcapQuotesResponse = ModelCoinmarketcapCoinMarketCapResponseDoc
CoinmarketcapQuotesParams = TypedDict('CoinmarketcapQuotesParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'id': NotRequired[str],
    'slug': NotRequired[str],
    'symbol': NotRequired[str],
    'convert': NotRequired[str],
    'convert_id': NotRequired[str],
    'aux': NotRequired[str],
    'skip_invalid': NotRequired[bool],
}, total=False)

CoinmarketcapExchangeMapResponse = ModelCoinmarketcapCoinMarketCapResponseDoc
CoinmarketcapExchangeMapParams = TypedDict('CoinmarketcapExchangeMapParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'listing_status': NotRequired[str],
    'slug': NotRequired[str],
    'start': NotRequired[int],
    'limit': NotRequired[int],
    'sort': NotRequired[Literal['volume_24h', 'id']],
    'aux': NotRequired[str],
    'crypto_id': NotRequired[str],
}, total=False)

CoinmarketcapFearGreedResponse = ModelCoinmarketcapCoinMarketCapResponseDoc
CoinmarketcapFearGreedParams = TypedDict('CoinmarketcapFearGreedParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
}, total=False)

CoinmarketcapFearGreedHistoryResponse = ModelCoinmarketcapCoinMarketCapResponseDoc
CoinmarketcapFearGreedHistoryParams = TypedDict('CoinmarketcapFearGreedHistoryParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'start': NotRequired[int],
    'limit': NotRequired[int],
}, total=False)

CoinmarketcapGlobalMetricsResponse = ModelCoinmarketcapCoinMarketCapResponseDoc
CoinmarketcapGlobalMetricsParams = TypedDict('CoinmarketcapGlobalMetricsParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'convert': NotRequired[str],
    'convert_id': NotRequired[str],
}, total=False)

CoinmarketcapCmc100Response = ModelCoinmarketcapCoinMarketCapResponseDoc
CoinmarketcapCmc100Params = TypedDict('CoinmarketcapCmc100Params', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
}, total=False)

CoinmarketcapCmc100HistoryResponse = ModelCoinmarketcapCoinMarketCapResponseDoc
CoinmarketcapCmc100HistoryParams = TypedDict('CoinmarketcapCmc100HistoryParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'time_start': NotRequired[str],
    'time_end': NotRequired[str],
    'count': NotRequired[int],
    'interval': NotRequired[Literal['5m', '15m', 'daily']],
}, total=False)

CoinmarketcapCmc20Response = ModelCoinmarketcapCoinMarketCapResponseDoc
CoinmarketcapCmc20Params = TypedDict('CoinmarketcapCmc20Params', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
}, total=False)

CoinmarketcapCmc20HistoryResponse = ModelCoinmarketcapCoinMarketCapResponseDoc
CoinmarketcapCmc20HistoryParams = TypedDict('CoinmarketcapCmc20HistoryParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'time_start': NotRequired[str],
    'time_end': NotRequired[str],
    'count': NotRequired[int],
    'interval': NotRequired[Literal['5m', '15m', 'daily']],
}, total=False)

CoinmarketcapSimplePriceResponse = ModelCoinmarketcapCoinMarketCapResponseDoc
CoinmarketcapSimplePriceParams = TypedDict('CoinmarketcapSimplePriceParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'id': NotRequired[str],
    'slug': NotRequired[str],
    'symbol': NotRequired[str],
    'convert': NotRequired[str],
    'convert_id': NotRequired[str],
    'include_market_cap': NotRequired[bool],
    'include_24h_volume': NotRequired[bool],
    'include_24h_change': NotRequired[bool],
    'include_last_updated': NotRequired[bool],
    'include_all': NotRequired[bool],
    'precision': NotRequired[int],
    'skip_invalid': NotRequired[bool],
}, total=False)

CoinmarketcapPriceConversionResponse = ModelCoinmarketcapCoinMarketCapResponseDoc
CoinmarketcapPriceConversionParams = TypedDict('CoinmarketcapPriceConversionParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'amount': Required[float],
    'id': NotRequired[str],
    'symbol': NotRequired[str],
    'time': NotRequired[str],
    'convert': NotRequired[str],
    'convert_id': NotRequired[str],
}, total=False)

class CoinmarketcapGroup:
    @overload
    def altcoin_season(self, **params: Unpack[CoinmarketcapAltcoinSeasonStreamParams]) -> BinaryIO: ...
    @overload
    def altcoin_season(self, **params: Unpack[CoinmarketcapAltcoinSeasonTextResponseParams]) -> str: ...
    @overload
    def altcoin_season(self, **params: Unpack[CoinmarketcapAltcoinSeasonDefaultParams]) -> CoinmarketcapAltcoinSeasonResponse: ...
    @overload
    def altcoin_season_history(self, **params: Unpack[CoinmarketcapAltcoinSeasonHistoryStreamParams]) -> BinaryIO: ...
    @overload
    def altcoin_season_history(self, **params: Unpack[CoinmarketcapAltcoinSeasonHistoryTextResponseParams]) -> str: ...
    @overload
    def altcoin_season_history(self, **params: Unpack[CoinmarketcapAltcoinSeasonHistoryDefaultParams]) -> CoinmarketcapAltcoinSeasonHistoryResponse: ...
    @overload
    def categories(self, **params: Unpack[CoinmarketcapCategoriesStreamParams]) -> BinaryIO: ...
    @overload
    def categories(self, **params: Unpack[CoinmarketcapCategoriesTextResponseParams]) -> str: ...
    @overload
    def categories(self, **params: Unpack[CoinmarketcapCategoriesDefaultParams]) -> CoinmarketcapCategoriesResponse: ...
    @overload
    def category(self, **params: Unpack[CoinmarketcapCategoryStreamParams]) -> BinaryIO: ...
    @overload
    def category(self, **params: Unpack[CoinmarketcapCategoryTextResponseParams]) -> str: ...
    @overload
    def category(self, **params: Unpack[CoinmarketcapCategoryDefaultParams]) -> CoinmarketcapCategoryResponse: ...
    @overload
    def info(self, **params: Unpack[CoinmarketcapInfoStreamParams]) -> BinaryIO: ...
    @overload
    def info(self, **params: Unpack[CoinmarketcapInfoTextResponseParams]) -> str: ...
    @overload
    def info(self, **params: Unpack[CoinmarketcapInfoDefaultParams]) -> CoinmarketcapInfoResponse: ...
    @overload
    def listings(self, **params: Unpack[CoinmarketcapListingsStreamParams]) -> BinaryIO: ...
    @overload
    def listings(self, **params: Unpack[CoinmarketcapListingsTextResponseParams]) -> str: ...
    @overload
    def listings(self, **params: Unpack[CoinmarketcapListingsDefaultParams]) -> CoinmarketcapListingsResponse: ...
    @overload
    def map(self, **params: Unpack[CoinmarketcapMapStreamParams]) -> BinaryIO: ...
    @overload
    def map(self, **params: Unpack[CoinmarketcapMapTextResponseParams]) -> str: ...
    @overload
    def map(self, **params: Unpack[CoinmarketcapMapDefaultParams]) -> CoinmarketcapMapResponse: ...
    @overload
    def quotes(self, **params: Unpack[CoinmarketcapQuotesStreamParams]) -> BinaryIO: ...
    @overload
    def quotes(self, **params: Unpack[CoinmarketcapQuotesTextResponseParams]) -> str: ...
    @overload
    def quotes(self, **params: Unpack[CoinmarketcapQuotesDefaultParams]) -> CoinmarketcapQuotesResponse: ...
    @overload
    def exchange_map(self, **params: Unpack[CoinmarketcapExchangeMapStreamParams]) -> BinaryIO: ...
    @overload
    def exchange_map(self, **params: Unpack[CoinmarketcapExchangeMapTextResponseParams]) -> str: ...
    @overload
    def exchange_map(self, **params: Unpack[CoinmarketcapExchangeMapDefaultParams]) -> CoinmarketcapExchangeMapResponse: ...
    @overload
    def fear_greed(self, **params: Unpack[CoinmarketcapFearGreedStreamParams]) -> BinaryIO: ...
    @overload
    def fear_greed(self, **params: Unpack[CoinmarketcapFearGreedTextResponseParams]) -> str: ...
    @overload
    def fear_greed(self, **params: Unpack[CoinmarketcapFearGreedDefaultParams]) -> CoinmarketcapFearGreedResponse: ...
    @overload
    def fear_greed_history(self, **params: Unpack[CoinmarketcapFearGreedHistoryStreamParams]) -> BinaryIO: ...
    @overload
    def fear_greed_history(self, **params: Unpack[CoinmarketcapFearGreedHistoryTextResponseParams]) -> str: ...
    @overload
    def fear_greed_history(self, **params: Unpack[CoinmarketcapFearGreedHistoryDefaultParams]) -> CoinmarketcapFearGreedHistoryResponse: ...
    @overload
    def global_metrics(self, **params: Unpack[CoinmarketcapGlobalMetricsStreamParams]) -> BinaryIO: ...
    @overload
    def global_metrics(self, **params: Unpack[CoinmarketcapGlobalMetricsTextResponseParams]) -> str: ...
    @overload
    def global_metrics(self, **params: Unpack[CoinmarketcapGlobalMetricsDefaultParams]) -> CoinmarketcapGlobalMetricsResponse: ...
    @overload
    def cmc100(self, **params: Unpack[CoinmarketcapCmc100StreamParams]) -> BinaryIO: ...
    @overload
    def cmc100(self, **params: Unpack[CoinmarketcapCmc100TextResponseParams]) -> str: ...
    @overload
    def cmc100(self, **params: Unpack[CoinmarketcapCmc100DefaultParams]) -> CoinmarketcapCmc100Response: ...
    @overload
    def cmc100_history(self, **params: Unpack[CoinmarketcapCmc100HistoryStreamParams]) -> BinaryIO: ...
    @overload
    def cmc100_history(self, **params: Unpack[CoinmarketcapCmc100HistoryTextResponseParams]) -> str: ...
    @overload
    def cmc100_history(self, **params: Unpack[CoinmarketcapCmc100HistoryDefaultParams]) -> CoinmarketcapCmc100HistoryResponse: ...
    @overload
    def cmc20(self, **params: Unpack[CoinmarketcapCmc20StreamParams]) -> BinaryIO: ...
    @overload
    def cmc20(self, **params: Unpack[CoinmarketcapCmc20TextResponseParams]) -> str: ...
    @overload
    def cmc20(self, **params: Unpack[CoinmarketcapCmc20DefaultParams]) -> CoinmarketcapCmc20Response: ...
    @overload
    def cmc20_history(self, **params: Unpack[CoinmarketcapCmc20HistoryStreamParams]) -> BinaryIO: ...
    @overload
    def cmc20_history(self, **params: Unpack[CoinmarketcapCmc20HistoryTextResponseParams]) -> str: ...
    @overload
    def cmc20_history(self, **params: Unpack[CoinmarketcapCmc20HistoryDefaultParams]) -> CoinmarketcapCmc20HistoryResponse: ...
    @overload
    def simple_price(self, **params: Unpack[CoinmarketcapSimplePriceStreamParams]) -> BinaryIO: ...
    @overload
    def simple_price(self, **params: Unpack[CoinmarketcapSimplePriceTextResponseParams]) -> str: ...
    @overload
    def simple_price(self, **params: Unpack[CoinmarketcapSimplePriceDefaultParams]) -> CoinmarketcapSimplePriceResponse: ...
    @overload
    def price_conversion(self, **params: Unpack[CoinmarketcapPriceConversionStreamParams]) -> BinaryIO: ...
    @overload
    def price_conversion(self, **params: Unpack[CoinmarketcapPriceConversionTextResponseParams]) -> str: ...
    @overload
    def price_conversion(self, **params: Unpack[CoinmarketcapPriceConversionDefaultParams]) -> CoinmarketcapPriceConversionResponse: ...

OperationId = Literal[
    'coinmarketcap-altcoin-season',
    'coinmarketcap-altcoin-season-history',
    'coinmarketcap-categories',
    'coinmarketcap-category',
    'coinmarketcap-info',
    'coinmarketcap-listings',
    'coinmarketcap-map',
    'coinmarketcap-quotes',
    'coinmarketcap-exchange-map',
    'coinmarketcap-fear-greed',
    'coinmarketcap-fear-greed-history',
    'coinmarketcap-global-metrics',
    'coinmarketcap-cmc100',
    'coinmarketcap-cmc100-history',
    'coinmarketcap-cmc20',
    'coinmarketcap-cmc20-history',
    'coinmarketcap-simple-price',
    'coinmarketcap-price-conversion',
]

class CrawloraClient:
    coinmarketcap: CoinmarketcapGroup
    api_key: str
    jwt_token: str
    base_url: str
    timeout: float
    retries: int
    retry_delay: float
    max_retry_delay: float
    retry_statuses: frozenset[int] | None
    retry_predicate: Callable[[int, BaseException | None], bool] | None
    on_retry: Callable[[int, BaseException, float], None] | None
    request_id: bool
    idempotency_keys: bool
    rate_limit: float | None
    max_concurrency: int | None
    logger: Callable[[Mapping[str, Any]], None] | None
    before_request: list[Callable[[dict[str, Any]], None]]
    after_response: list[Callable[[str, int, Mapping[str, str], Any], Any]]
    headers: dict[str, str]
    user_agent: str
    def _is_retryable(self, status: int, exc: BaseException | None) -> bool: ...
    def _compute_retry_delay(self, attempt: int, headers: Mapping[str, str]) -> float: ...
    def _log(self, event: Mapping[str, Any]) -> None: ...
    def __init__(
        self,
        *,
        api_key: str | None = ...,
        jwt_token: str | None = ...,
        base_url: str | None = ...,
        timeout: float = ...,
        retries: int = ...,
        retry_delay: float = ...,
        max_retry_delay: float = ...,
        retry_statuses: Iterable[int] | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
        on_retry: Callable[[int, BaseException, float], None] | None = ...,
        request_id: bool = ...,
        idempotency_keys: bool = ...,
        rate_limit: float | None = ...,
        max_concurrency: int | None = ...,
        logger: Callable[[Mapping[str, Any]], None] | None = ...,
        before_request: Callable[[dict[str, Any]], None] | Iterable[Callable[[dict[str, Any]], None]] | None = ...,
        after_response: Callable[[str, int, Mapping[str, str], Any], Any] | Iterable[Callable[[str, int, Mapping[str, str], Any], Any]] | None = ...,
        headers: Mapping[str, str] | None = ...,
        user_agent: str | None = ...,
        transport: Callable[..., Any] | None = ...,
    ) -> None: ...
    def close(self) -> None: ...
    def __enter__(self) -> CrawloraClient: ...
    def __exit__(self, *exc: Any) -> None: ...
    def paginate(
        self,
        operation_id: str,
        params: Mapping[str, Any] | None = ...,
        *,
        page_param: str | None = ...,
        cursor_param: str | None = ...,
        next_cursor: Callable[[Any], Any] | None = ...,
        start: Any = ...,
        step: int = ...,
        max_pages: int | None = ...,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
    ) -> Iterator[Any]: ...
    def paginate_items(
        self,
        operation_id: str,
        params: Mapping[str, Any] | None = ...,
        *,
        items: Callable[[Any], Any] | None = ...,
        page_param: str | None = ...,
        cursor_param: str | None = ...,
        next_cursor: Callable[[Any], Any] | None = ...,
        start: Any = ...,
        step: int = ...,
        max_pages: int | None = ...,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
    ) -> Iterator[Any]: ...
    @overload
    def operation(
        self,
        operation_id: Literal['coinmarketcap-altcoin-season'],
        params: CoinmarketcapAltcoinSeasonParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> CoinmarketcapAltcoinSeasonResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['coinmarketcap-altcoin-season-history'],
        params: CoinmarketcapAltcoinSeasonHistoryParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> CoinmarketcapAltcoinSeasonHistoryResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['coinmarketcap-categories'],
        params: CoinmarketcapCategoriesParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> CoinmarketcapCategoriesResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['coinmarketcap-category'],
        params: CoinmarketcapCategoryParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> CoinmarketcapCategoryResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['coinmarketcap-info'],
        params: CoinmarketcapInfoParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> CoinmarketcapInfoResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['coinmarketcap-listings'],
        params: CoinmarketcapListingsParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> CoinmarketcapListingsResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['coinmarketcap-map'],
        params: CoinmarketcapMapParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> CoinmarketcapMapResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['coinmarketcap-quotes'],
        params: CoinmarketcapQuotesParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> CoinmarketcapQuotesResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['coinmarketcap-exchange-map'],
        params: CoinmarketcapExchangeMapParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> CoinmarketcapExchangeMapResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['coinmarketcap-fear-greed'],
        params: CoinmarketcapFearGreedParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> CoinmarketcapFearGreedResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['coinmarketcap-fear-greed-history'],
        params: CoinmarketcapFearGreedHistoryParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> CoinmarketcapFearGreedHistoryResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['coinmarketcap-global-metrics'],
        params: CoinmarketcapGlobalMetricsParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> CoinmarketcapGlobalMetricsResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['coinmarketcap-cmc100'],
        params: CoinmarketcapCmc100Params = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> CoinmarketcapCmc100Response: ...
    @overload
    def operation(
        self,
        operation_id: Literal['coinmarketcap-cmc100-history'],
        params: CoinmarketcapCmc100HistoryParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> CoinmarketcapCmc100HistoryResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['coinmarketcap-cmc20'],
        params: CoinmarketcapCmc20Params = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> CoinmarketcapCmc20Response: ...
    @overload
    def operation(
        self,
        operation_id: Literal['coinmarketcap-cmc20-history'],
        params: CoinmarketcapCmc20HistoryParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> CoinmarketcapCmc20HistoryResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['coinmarketcap-simple-price'],
        params: CoinmarketcapSimplePriceParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> CoinmarketcapSimplePriceResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['coinmarketcap-price-conversion'],
        params: CoinmarketcapPriceConversionParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> CoinmarketcapPriceConversionResponse: ...
    @overload
    def operation(
        self,
        operation_id: str,
        params: Mapping[str, Any] | None = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> Any: ...
    @overload
    def request(
        self,
        operation_id: Literal['coinmarketcap-altcoin-season'],
        params: CoinmarketcapAltcoinSeasonParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> CoinmarketcapAltcoinSeasonResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['coinmarketcap-altcoin-season-history'],
        params: CoinmarketcapAltcoinSeasonHistoryParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> CoinmarketcapAltcoinSeasonHistoryResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['coinmarketcap-categories'],
        params: CoinmarketcapCategoriesParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> CoinmarketcapCategoriesResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['coinmarketcap-category'],
        params: CoinmarketcapCategoryParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> CoinmarketcapCategoryResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['coinmarketcap-info'],
        params: CoinmarketcapInfoParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> CoinmarketcapInfoResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['coinmarketcap-listings'],
        params: CoinmarketcapListingsParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> CoinmarketcapListingsResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['coinmarketcap-map'],
        params: CoinmarketcapMapParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> CoinmarketcapMapResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['coinmarketcap-quotes'],
        params: CoinmarketcapQuotesParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> CoinmarketcapQuotesResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['coinmarketcap-exchange-map'],
        params: CoinmarketcapExchangeMapParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> CoinmarketcapExchangeMapResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['coinmarketcap-fear-greed'],
        params: CoinmarketcapFearGreedParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> CoinmarketcapFearGreedResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['coinmarketcap-fear-greed-history'],
        params: CoinmarketcapFearGreedHistoryParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> CoinmarketcapFearGreedHistoryResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['coinmarketcap-global-metrics'],
        params: CoinmarketcapGlobalMetricsParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> CoinmarketcapGlobalMetricsResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['coinmarketcap-cmc100'],
        params: CoinmarketcapCmc100Params = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> CoinmarketcapCmc100Response: ...
    @overload
    def request(
        self,
        operation_id: Literal['coinmarketcap-cmc100-history'],
        params: CoinmarketcapCmc100HistoryParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> CoinmarketcapCmc100HistoryResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['coinmarketcap-cmc20'],
        params: CoinmarketcapCmc20Params = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> CoinmarketcapCmc20Response: ...
    @overload
    def request(
        self,
        operation_id: Literal['coinmarketcap-cmc20-history'],
        params: CoinmarketcapCmc20HistoryParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> CoinmarketcapCmc20HistoryResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['coinmarketcap-simple-price'],
        params: CoinmarketcapSimplePriceParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> CoinmarketcapSimplePriceResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['coinmarketcap-price-conversion'],
        params: CoinmarketcapPriceConversionParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> CoinmarketcapPriceConversionResponse: ...
    @overload
    def request(
        self,
        operation_id: str,
        params: Mapping[str, Any] | None = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> Any: ...

VERSION: str

# Internal helpers reused by the async client; not part of the public API.
def _build_request(base_url: str, operation: Mapping[str, Any], params: dict[str, Any]) -> tuple[Any, Any, dict[str, str]]: ...
def _merge_headers(*sources: Mapping[str, str]) -> dict[str, str]: ...
def _auth_headers(security: list[str], api_key: str, jwt_token: str) -> dict[str, str]: ...
def _ensure_request_id(headers: dict[str, str]) -> str: ...
def _header_value(headers: Mapping[str, str], name: str) -> str: ...
def _parse_response(body: bytes, content_type: str, response_type: str) -> Any: ...
def _validate_response_type(response_type: str) -> ResponseType: ...
def _api_error_class(status: int) -> type[CrawloraError]: ...
def _run_before_request(hooks: list[Any], ctx: dict[str, Any]) -> None: ...
def _run_after_response(hooks: list[Any], operation_id: Any, status: int, headers: Mapping[str, str], body: Any) -> Any: ...
def _allowed_params(operation_id: str) -> set[str]: ...

from typing import BinaryIO

class AsyncCrawloraClient:
    def __init__(self, **kwargs: Any) -> None: ...
    async def aclose(self) -> None: ...
    async def __aenter__(self) -> AsyncCrawloraClient: ...
    async def __aexit__(self, *exc: Any) -> None: ...
    async def request(self, operation_id: str, params: Mapping[str, Any] | None = ..., *, response_type: ResponseType = ..., timeout: float | None = ..., headers: Mapping[str, str] | None = ..., retries: int | None = ..., retry_predicate: Callable[[int, BaseException | None], bool] | None = ...) -> Any: ...

class CoinMarketCapClient(CrawloraClient):
    def __enter__(self) -> CoinMarketCapClient: ...
    @overload
    def altcoin_season(self, **params: Unpack[CoinmarketcapAltcoinSeasonStreamParams]) -> BinaryIO: ...
    @overload
    def altcoin_season(self, **params: Unpack[CoinmarketcapAltcoinSeasonTextResponseParams]) -> str: ...
    @overload
    def altcoin_season(self, **params: Unpack[CoinmarketcapAltcoinSeasonDefaultParams]) -> CoinmarketcapAltcoinSeasonResponse: ...
    @overload
    def altcoin_season_history(self, **params: Unpack[CoinmarketcapAltcoinSeasonHistoryStreamParams]) -> BinaryIO: ...
    @overload
    def altcoin_season_history(self, **params: Unpack[CoinmarketcapAltcoinSeasonHistoryTextResponseParams]) -> str: ...
    @overload
    def altcoin_season_history(self, **params: Unpack[CoinmarketcapAltcoinSeasonHistoryDefaultParams]) -> CoinmarketcapAltcoinSeasonHistoryResponse: ...
    @overload
    def categories(self, **params: Unpack[CoinmarketcapCategoriesStreamParams]) -> BinaryIO: ...
    @overload
    def categories(self, **params: Unpack[CoinmarketcapCategoriesTextResponseParams]) -> str: ...
    @overload
    def categories(self, **params: Unpack[CoinmarketcapCategoriesDefaultParams]) -> CoinmarketcapCategoriesResponse: ...
    @overload
    def category(self, **params: Unpack[CoinmarketcapCategoryStreamParams]) -> BinaryIO: ...
    @overload
    def category(self, **params: Unpack[CoinmarketcapCategoryTextResponseParams]) -> str: ...
    @overload
    def category(self, **params: Unpack[CoinmarketcapCategoryDefaultParams]) -> CoinmarketcapCategoryResponse: ...
    @overload
    def info(self, **params: Unpack[CoinmarketcapInfoStreamParams]) -> BinaryIO: ...
    @overload
    def info(self, **params: Unpack[CoinmarketcapInfoTextResponseParams]) -> str: ...
    @overload
    def info(self, **params: Unpack[CoinmarketcapInfoDefaultParams]) -> CoinmarketcapInfoResponse: ...
    @overload
    def listings(self, **params: Unpack[CoinmarketcapListingsStreamParams]) -> BinaryIO: ...
    @overload
    def listings(self, **params: Unpack[CoinmarketcapListingsTextResponseParams]) -> str: ...
    @overload
    def listings(self, **params: Unpack[CoinmarketcapListingsDefaultParams]) -> CoinmarketcapListingsResponse: ...
    @overload
    def map(self, **params: Unpack[CoinmarketcapMapStreamParams]) -> BinaryIO: ...
    @overload
    def map(self, **params: Unpack[CoinmarketcapMapTextResponseParams]) -> str: ...
    @overload
    def map(self, **params: Unpack[CoinmarketcapMapDefaultParams]) -> CoinmarketcapMapResponse: ...
    @overload
    def quotes(self, **params: Unpack[CoinmarketcapQuotesStreamParams]) -> BinaryIO: ...
    @overload
    def quotes(self, **params: Unpack[CoinmarketcapQuotesTextResponseParams]) -> str: ...
    @overload
    def quotes(self, **params: Unpack[CoinmarketcapQuotesDefaultParams]) -> CoinmarketcapQuotesResponse: ...
    @overload
    def exchange_map(self, **params: Unpack[CoinmarketcapExchangeMapStreamParams]) -> BinaryIO: ...
    @overload
    def exchange_map(self, **params: Unpack[CoinmarketcapExchangeMapTextResponseParams]) -> str: ...
    @overload
    def exchange_map(self, **params: Unpack[CoinmarketcapExchangeMapDefaultParams]) -> CoinmarketcapExchangeMapResponse: ...
    @overload
    def fear_greed(self, **params: Unpack[CoinmarketcapFearGreedStreamParams]) -> BinaryIO: ...
    @overload
    def fear_greed(self, **params: Unpack[CoinmarketcapFearGreedTextResponseParams]) -> str: ...
    @overload
    def fear_greed(self, **params: Unpack[CoinmarketcapFearGreedDefaultParams]) -> CoinmarketcapFearGreedResponse: ...
    @overload
    def fear_greed_history(self, **params: Unpack[CoinmarketcapFearGreedHistoryStreamParams]) -> BinaryIO: ...
    @overload
    def fear_greed_history(self, **params: Unpack[CoinmarketcapFearGreedHistoryTextResponseParams]) -> str: ...
    @overload
    def fear_greed_history(self, **params: Unpack[CoinmarketcapFearGreedHistoryDefaultParams]) -> CoinmarketcapFearGreedHistoryResponse: ...
    @overload
    def global_metrics(self, **params: Unpack[CoinmarketcapGlobalMetricsStreamParams]) -> BinaryIO: ...
    @overload
    def global_metrics(self, **params: Unpack[CoinmarketcapGlobalMetricsTextResponseParams]) -> str: ...
    @overload
    def global_metrics(self, **params: Unpack[CoinmarketcapGlobalMetricsDefaultParams]) -> CoinmarketcapGlobalMetricsResponse: ...
    @overload
    def cmc100(self, **params: Unpack[CoinmarketcapCmc100StreamParams]) -> BinaryIO: ...
    @overload
    def cmc100(self, **params: Unpack[CoinmarketcapCmc100TextResponseParams]) -> str: ...
    @overload
    def cmc100(self, **params: Unpack[CoinmarketcapCmc100DefaultParams]) -> CoinmarketcapCmc100Response: ...
    @overload
    def cmc100_history(self, **params: Unpack[CoinmarketcapCmc100HistoryStreamParams]) -> BinaryIO: ...
    @overload
    def cmc100_history(self, **params: Unpack[CoinmarketcapCmc100HistoryTextResponseParams]) -> str: ...
    @overload
    def cmc100_history(self, **params: Unpack[CoinmarketcapCmc100HistoryDefaultParams]) -> CoinmarketcapCmc100HistoryResponse: ...
    @overload
    def cmc20(self, **params: Unpack[CoinmarketcapCmc20StreamParams]) -> BinaryIO: ...
    @overload
    def cmc20(self, **params: Unpack[CoinmarketcapCmc20TextResponseParams]) -> str: ...
    @overload
    def cmc20(self, **params: Unpack[CoinmarketcapCmc20DefaultParams]) -> CoinmarketcapCmc20Response: ...
    @overload
    def cmc20_history(self, **params: Unpack[CoinmarketcapCmc20HistoryStreamParams]) -> BinaryIO: ...
    @overload
    def cmc20_history(self, **params: Unpack[CoinmarketcapCmc20HistoryTextResponseParams]) -> str: ...
    @overload
    def cmc20_history(self, **params: Unpack[CoinmarketcapCmc20HistoryDefaultParams]) -> CoinmarketcapCmc20HistoryResponse: ...
    @overload
    def simple_price(self, **params: Unpack[CoinmarketcapSimplePriceStreamParams]) -> BinaryIO: ...
    @overload
    def simple_price(self, **params: Unpack[CoinmarketcapSimplePriceTextResponseParams]) -> str: ...
    @overload
    def simple_price(self, **params: Unpack[CoinmarketcapSimplePriceDefaultParams]) -> CoinmarketcapSimplePriceResponse: ...
    @overload
    def price_conversion(self, **params: Unpack[CoinmarketcapPriceConversionStreamParams]) -> BinaryIO: ...
    @overload
    def price_conversion(self, **params: Unpack[CoinmarketcapPriceConversionTextResponseParams]) -> str: ...
    @overload
    def price_conversion(self, **params: Unpack[CoinmarketcapPriceConversionDefaultParams]) -> CoinmarketcapPriceConversionResponse: ...

class AsyncCoinMarketCapClient(AsyncCrawloraClient):
    async def __aenter__(self) -> AsyncCoinMarketCapClient: ...
    coinmarketcap: _AsyncCoinmarketcapGroup
    @overload
    async def altcoin_season(self, **params: Unpack[CoinmarketcapAltcoinSeasonStreamParams]) -> BinaryIO: ...
    @overload
    async def altcoin_season(self, **params: Unpack[CoinmarketcapAltcoinSeasonTextResponseParams]) -> str: ...
    @overload
    async def altcoin_season(self, **params: Unpack[CoinmarketcapAltcoinSeasonDefaultParams]) -> CoinmarketcapAltcoinSeasonResponse: ...
    @overload
    async def altcoin_season_history(self, **params: Unpack[CoinmarketcapAltcoinSeasonHistoryStreamParams]) -> BinaryIO: ...
    @overload
    async def altcoin_season_history(self, **params: Unpack[CoinmarketcapAltcoinSeasonHistoryTextResponseParams]) -> str: ...
    @overload
    async def altcoin_season_history(self, **params: Unpack[CoinmarketcapAltcoinSeasonHistoryDefaultParams]) -> CoinmarketcapAltcoinSeasonHistoryResponse: ...
    @overload
    async def categories(self, **params: Unpack[CoinmarketcapCategoriesStreamParams]) -> BinaryIO: ...
    @overload
    async def categories(self, **params: Unpack[CoinmarketcapCategoriesTextResponseParams]) -> str: ...
    @overload
    async def categories(self, **params: Unpack[CoinmarketcapCategoriesDefaultParams]) -> CoinmarketcapCategoriesResponse: ...
    @overload
    async def category(self, **params: Unpack[CoinmarketcapCategoryStreamParams]) -> BinaryIO: ...
    @overload
    async def category(self, **params: Unpack[CoinmarketcapCategoryTextResponseParams]) -> str: ...
    @overload
    async def category(self, **params: Unpack[CoinmarketcapCategoryDefaultParams]) -> CoinmarketcapCategoryResponse: ...
    @overload
    async def info(self, **params: Unpack[CoinmarketcapInfoStreamParams]) -> BinaryIO: ...
    @overload
    async def info(self, **params: Unpack[CoinmarketcapInfoTextResponseParams]) -> str: ...
    @overload
    async def info(self, **params: Unpack[CoinmarketcapInfoDefaultParams]) -> CoinmarketcapInfoResponse: ...
    @overload
    async def listings(self, **params: Unpack[CoinmarketcapListingsStreamParams]) -> BinaryIO: ...
    @overload
    async def listings(self, **params: Unpack[CoinmarketcapListingsTextResponseParams]) -> str: ...
    @overload
    async def listings(self, **params: Unpack[CoinmarketcapListingsDefaultParams]) -> CoinmarketcapListingsResponse: ...
    @overload
    async def map(self, **params: Unpack[CoinmarketcapMapStreamParams]) -> BinaryIO: ...
    @overload
    async def map(self, **params: Unpack[CoinmarketcapMapTextResponseParams]) -> str: ...
    @overload
    async def map(self, **params: Unpack[CoinmarketcapMapDefaultParams]) -> CoinmarketcapMapResponse: ...
    @overload
    async def quotes(self, **params: Unpack[CoinmarketcapQuotesStreamParams]) -> BinaryIO: ...
    @overload
    async def quotes(self, **params: Unpack[CoinmarketcapQuotesTextResponseParams]) -> str: ...
    @overload
    async def quotes(self, **params: Unpack[CoinmarketcapQuotesDefaultParams]) -> CoinmarketcapQuotesResponse: ...
    @overload
    async def exchange_map(self, **params: Unpack[CoinmarketcapExchangeMapStreamParams]) -> BinaryIO: ...
    @overload
    async def exchange_map(self, **params: Unpack[CoinmarketcapExchangeMapTextResponseParams]) -> str: ...
    @overload
    async def exchange_map(self, **params: Unpack[CoinmarketcapExchangeMapDefaultParams]) -> CoinmarketcapExchangeMapResponse: ...
    @overload
    async def fear_greed(self, **params: Unpack[CoinmarketcapFearGreedStreamParams]) -> BinaryIO: ...
    @overload
    async def fear_greed(self, **params: Unpack[CoinmarketcapFearGreedTextResponseParams]) -> str: ...
    @overload
    async def fear_greed(self, **params: Unpack[CoinmarketcapFearGreedDefaultParams]) -> CoinmarketcapFearGreedResponse: ...
    @overload
    async def fear_greed_history(self, **params: Unpack[CoinmarketcapFearGreedHistoryStreamParams]) -> BinaryIO: ...
    @overload
    async def fear_greed_history(self, **params: Unpack[CoinmarketcapFearGreedHistoryTextResponseParams]) -> str: ...
    @overload
    async def fear_greed_history(self, **params: Unpack[CoinmarketcapFearGreedHistoryDefaultParams]) -> CoinmarketcapFearGreedHistoryResponse: ...
    @overload
    async def global_metrics(self, **params: Unpack[CoinmarketcapGlobalMetricsStreamParams]) -> BinaryIO: ...
    @overload
    async def global_metrics(self, **params: Unpack[CoinmarketcapGlobalMetricsTextResponseParams]) -> str: ...
    @overload
    async def global_metrics(self, **params: Unpack[CoinmarketcapGlobalMetricsDefaultParams]) -> CoinmarketcapGlobalMetricsResponse: ...
    @overload
    async def cmc100(self, **params: Unpack[CoinmarketcapCmc100StreamParams]) -> BinaryIO: ...
    @overload
    async def cmc100(self, **params: Unpack[CoinmarketcapCmc100TextResponseParams]) -> str: ...
    @overload
    async def cmc100(self, **params: Unpack[CoinmarketcapCmc100DefaultParams]) -> CoinmarketcapCmc100Response: ...
    @overload
    async def cmc100_history(self, **params: Unpack[CoinmarketcapCmc100HistoryStreamParams]) -> BinaryIO: ...
    @overload
    async def cmc100_history(self, **params: Unpack[CoinmarketcapCmc100HistoryTextResponseParams]) -> str: ...
    @overload
    async def cmc100_history(self, **params: Unpack[CoinmarketcapCmc100HistoryDefaultParams]) -> CoinmarketcapCmc100HistoryResponse: ...
    @overload
    async def cmc20(self, **params: Unpack[CoinmarketcapCmc20StreamParams]) -> BinaryIO: ...
    @overload
    async def cmc20(self, **params: Unpack[CoinmarketcapCmc20TextResponseParams]) -> str: ...
    @overload
    async def cmc20(self, **params: Unpack[CoinmarketcapCmc20DefaultParams]) -> CoinmarketcapCmc20Response: ...
    @overload
    async def cmc20_history(self, **params: Unpack[CoinmarketcapCmc20HistoryStreamParams]) -> BinaryIO: ...
    @overload
    async def cmc20_history(self, **params: Unpack[CoinmarketcapCmc20HistoryTextResponseParams]) -> str: ...
    @overload
    async def cmc20_history(self, **params: Unpack[CoinmarketcapCmc20HistoryDefaultParams]) -> CoinmarketcapCmc20HistoryResponse: ...
    @overload
    async def simple_price(self, **params: Unpack[CoinmarketcapSimplePriceStreamParams]) -> BinaryIO: ...
    @overload
    async def simple_price(self, **params: Unpack[CoinmarketcapSimplePriceTextResponseParams]) -> str: ...
    @overload
    async def simple_price(self, **params: Unpack[CoinmarketcapSimplePriceDefaultParams]) -> CoinmarketcapSimplePriceResponse: ...
    @overload
    async def price_conversion(self, **params: Unpack[CoinmarketcapPriceConversionStreamParams]) -> BinaryIO: ...
    @overload
    async def price_conversion(self, **params: Unpack[CoinmarketcapPriceConversionTextResponseParams]) -> str: ...
    @overload
    async def price_conversion(self, **params: Unpack[CoinmarketcapPriceConversionDefaultParams]) -> CoinmarketcapPriceConversionResponse: ...

class _AsyncCoinmarketcapGroup:
    @overload
    async def altcoin_season(self, **params: Unpack[CoinmarketcapAltcoinSeasonStreamParams]) -> BinaryIO: ...
    @overload
    async def altcoin_season(self, **params: Unpack[CoinmarketcapAltcoinSeasonTextResponseParams]) -> str: ...
    @overload
    async def altcoin_season(self, **params: Unpack[CoinmarketcapAltcoinSeasonDefaultParams]) -> CoinmarketcapAltcoinSeasonResponse: ...
    @overload
    async def altcoin_season_history(self, **params: Unpack[CoinmarketcapAltcoinSeasonHistoryStreamParams]) -> BinaryIO: ...
    @overload
    async def altcoin_season_history(self, **params: Unpack[CoinmarketcapAltcoinSeasonHistoryTextResponseParams]) -> str: ...
    @overload
    async def altcoin_season_history(self, **params: Unpack[CoinmarketcapAltcoinSeasonHistoryDefaultParams]) -> CoinmarketcapAltcoinSeasonHistoryResponse: ...
    @overload
    async def categories(self, **params: Unpack[CoinmarketcapCategoriesStreamParams]) -> BinaryIO: ...
    @overload
    async def categories(self, **params: Unpack[CoinmarketcapCategoriesTextResponseParams]) -> str: ...
    @overload
    async def categories(self, **params: Unpack[CoinmarketcapCategoriesDefaultParams]) -> CoinmarketcapCategoriesResponse: ...
    @overload
    async def category(self, **params: Unpack[CoinmarketcapCategoryStreamParams]) -> BinaryIO: ...
    @overload
    async def category(self, **params: Unpack[CoinmarketcapCategoryTextResponseParams]) -> str: ...
    @overload
    async def category(self, **params: Unpack[CoinmarketcapCategoryDefaultParams]) -> CoinmarketcapCategoryResponse: ...
    @overload
    async def info(self, **params: Unpack[CoinmarketcapInfoStreamParams]) -> BinaryIO: ...
    @overload
    async def info(self, **params: Unpack[CoinmarketcapInfoTextResponseParams]) -> str: ...
    @overload
    async def info(self, **params: Unpack[CoinmarketcapInfoDefaultParams]) -> CoinmarketcapInfoResponse: ...
    @overload
    async def listings(self, **params: Unpack[CoinmarketcapListingsStreamParams]) -> BinaryIO: ...
    @overload
    async def listings(self, **params: Unpack[CoinmarketcapListingsTextResponseParams]) -> str: ...
    @overload
    async def listings(self, **params: Unpack[CoinmarketcapListingsDefaultParams]) -> CoinmarketcapListingsResponse: ...
    @overload
    async def map(self, **params: Unpack[CoinmarketcapMapStreamParams]) -> BinaryIO: ...
    @overload
    async def map(self, **params: Unpack[CoinmarketcapMapTextResponseParams]) -> str: ...
    @overload
    async def map(self, **params: Unpack[CoinmarketcapMapDefaultParams]) -> CoinmarketcapMapResponse: ...
    @overload
    async def quotes(self, **params: Unpack[CoinmarketcapQuotesStreamParams]) -> BinaryIO: ...
    @overload
    async def quotes(self, **params: Unpack[CoinmarketcapQuotesTextResponseParams]) -> str: ...
    @overload
    async def quotes(self, **params: Unpack[CoinmarketcapQuotesDefaultParams]) -> CoinmarketcapQuotesResponse: ...
    @overload
    async def exchange_map(self, **params: Unpack[CoinmarketcapExchangeMapStreamParams]) -> BinaryIO: ...
    @overload
    async def exchange_map(self, **params: Unpack[CoinmarketcapExchangeMapTextResponseParams]) -> str: ...
    @overload
    async def exchange_map(self, **params: Unpack[CoinmarketcapExchangeMapDefaultParams]) -> CoinmarketcapExchangeMapResponse: ...
    @overload
    async def fear_greed(self, **params: Unpack[CoinmarketcapFearGreedStreamParams]) -> BinaryIO: ...
    @overload
    async def fear_greed(self, **params: Unpack[CoinmarketcapFearGreedTextResponseParams]) -> str: ...
    @overload
    async def fear_greed(self, **params: Unpack[CoinmarketcapFearGreedDefaultParams]) -> CoinmarketcapFearGreedResponse: ...
    @overload
    async def fear_greed_history(self, **params: Unpack[CoinmarketcapFearGreedHistoryStreamParams]) -> BinaryIO: ...
    @overload
    async def fear_greed_history(self, **params: Unpack[CoinmarketcapFearGreedHistoryTextResponseParams]) -> str: ...
    @overload
    async def fear_greed_history(self, **params: Unpack[CoinmarketcapFearGreedHistoryDefaultParams]) -> CoinmarketcapFearGreedHistoryResponse: ...
    @overload
    async def global_metrics(self, **params: Unpack[CoinmarketcapGlobalMetricsStreamParams]) -> BinaryIO: ...
    @overload
    async def global_metrics(self, **params: Unpack[CoinmarketcapGlobalMetricsTextResponseParams]) -> str: ...
    @overload
    async def global_metrics(self, **params: Unpack[CoinmarketcapGlobalMetricsDefaultParams]) -> CoinmarketcapGlobalMetricsResponse: ...
    @overload
    async def cmc100(self, **params: Unpack[CoinmarketcapCmc100StreamParams]) -> BinaryIO: ...
    @overload
    async def cmc100(self, **params: Unpack[CoinmarketcapCmc100TextResponseParams]) -> str: ...
    @overload
    async def cmc100(self, **params: Unpack[CoinmarketcapCmc100DefaultParams]) -> CoinmarketcapCmc100Response: ...
    @overload
    async def cmc100_history(self, **params: Unpack[CoinmarketcapCmc100HistoryStreamParams]) -> BinaryIO: ...
    @overload
    async def cmc100_history(self, **params: Unpack[CoinmarketcapCmc100HistoryTextResponseParams]) -> str: ...
    @overload
    async def cmc100_history(self, **params: Unpack[CoinmarketcapCmc100HistoryDefaultParams]) -> CoinmarketcapCmc100HistoryResponse: ...
    @overload
    async def cmc20(self, **params: Unpack[CoinmarketcapCmc20StreamParams]) -> BinaryIO: ...
    @overload
    async def cmc20(self, **params: Unpack[CoinmarketcapCmc20TextResponseParams]) -> str: ...
    @overload
    async def cmc20(self, **params: Unpack[CoinmarketcapCmc20DefaultParams]) -> CoinmarketcapCmc20Response: ...
    @overload
    async def cmc20_history(self, **params: Unpack[CoinmarketcapCmc20HistoryStreamParams]) -> BinaryIO: ...
    @overload
    async def cmc20_history(self, **params: Unpack[CoinmarketcapCmc20HistoryTextResponseParams]) -> str: ...
    @overload
    async def cmc20_history(self, **params: Unpack[CoinmarketcapCmc20HistoryDefaultParams]) -> CoinmarketcapCmc20HistoryResponse: ...
    @overload
    async def simple_price(self, **params: Unpack[CoinmarketcapSimplePriceStreamParams]) -> BinaryIO: ...
    @overload
    async def simple_price(self, **params: Unpack[CoinmarketcapSimplePriceTextResponseParams]) -> str: ...
    @overload
    async def simple_price(self, **params: Unpack[CoinmarketcapSimplePriceDefaultParams]) -> CoinmarketcapSimplePriceResponse: ...
    @overload
    async def price_conversion(self, **params: Unpack[CoinmarketcapPriceConversionStreamParams]) -> BinaryIO: ...
    @overload
    async def price_conversion(self, **params: Unpack[CoinmarketcapPriceConversionTextResponseParams]) -> str: ...
    @overload
    async def price_conversion(self, **params: Unpack[CoinmarketcapPriceConversionDefaultParams]) -> CoinmarketcapPriceConversionResponse: ...

CoinmarketcapAltcoinSeasonDefaultParams = TypedDict('CoinmarketcapAltcoinSeasonDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
}, total=False)

CoinmarketcapAltcoinSeasonTextResponseParams = TypedDict('CoinmarketcapAltcoinSeasonTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
}, total=False)

CoinmarketcapAltcoinSeasonStreamParams = TypedDict('CoinmarketcapAltcoinSeasonStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
}, total=False)

CoinmarketcapAltcoinSeasonHistoryDefaultParams = TypedDict('CoinmarketcapAltcoinSeasonHistoryDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'timeframe': NotRequired[Literal['7d', '30d', '90d']],
}, total=False)

CoinmarketcapAltcoinSeasonHistoryTextResponseParams = TypedDict('CoinmarketcapAltcoinSeasonHistoryTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'timeframe': NotRequired[Literal['7d', '30d', '90d']],
}, total=False)

CoinmarketcapAltcoinSeasonHistoryStreamParams = TypedDict('CoinmarketcapAltcoinSeasonHistoryStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'timeframe': NotRequired[Literal['7d', '30d', '90d']],
}, total=False)

CoinmarketcapCategoriesDefaultParams = TypedDict('CoinmarketcapCategoriesDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'start': NotRequired[int],
    'limit': NotRequired[int],
    'id': NotRequired[str],
    'slug': NotRequired[str],
    'symbol': NotRequired[str],
}, total=False)

CoinmarketcapCategoriesTextResponseParams = TypedDict('CoinmarketcapCategoriesTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'start': NotRequired[int],
    'limit': NotRequired[int],
    'id': NotRequired[str],
    'slug': NotRequired[str],
    'symbol': NotRequired[str],
}, total=False)

CoinmarketcapCategoriesStreamParams = TypedDict('CoinmarketcapCategoriesStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'start': NotRequired[int],
    'limit': NotRequired[int],
    'id': NotRequired[str],
    'slug': NotRequired[str],
    'symbol': NotRequired[str],
}, total=False)

CoinmarketcapCategoryDefaultParams = TypedDict('CoinmarketcapCategoryDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'id': Required[str],
    'start': NotRequired[int],
    'limit': NotRequired[int],
    'convert': NotRequired[str],
    'convert_id': NotRequired[str],
}, total=False)

CoinmarketcapCategoryTextResponseParams = TypedDict('CoinmarketcapCategoryTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'id': Required[str],
    'start': NotRequired[int],
    'limit': NotRequired[int],
    'convert': NotRequired[str],
    'convert_id': NotRequired[str],
}, total=False)

CoinmarketcapCategoryStreamParams = TypedDict('CoinmarketcapCategoryStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'id': Required[str],
    'start': NotRequired[int],
    'limit': NotRequired[int],
    'convert': NotRequired[str],
    'convert_id': NotRequired[str],
}, total=False)

CoinmarketcapInfoDefaultParams = TypedDict('CoinmarketcapInfoDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'id': NotRequired[str],
    'slug': NotRequired[str],
    'symbol': NotRequired[str],
    'address': NotRequired[str],
    'skip_invalid': NotRequired[bool],
    'aux': NotRequired[str],
}, total=False)

CoinmarketcapInfoTextResponseParams = TypedDict('CoinmarketcapInfoTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'id': NotRequired[str],
    'slug': NotRequired[str],
    'symbol': NotRequired[str],
    'address': NotRequired[str],
    'skip_invalid': NotRequired[bool],
    'aux': NotRequired[str],
}, total=False)

CoinmarketcapInfoStreamParams = TypedDict('CoinmarketcapInfoStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'id': NotRequired[str],
    'slug': NotRequired[str],
    'symbol': NotRequired[str],
    'address': NotRequired[str],
    'skip_invalid': NotRequired[bool],
    'aux': NotRequired[str],
}, total=False)

CoinmarketcapListingsDefaultParams = TypedDict('CoinmarketcapListingsDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'start': NotRequired[int],
    'limit': NotRequired[int],
    'price_min': NotRequired[float],
    'price_max': NotRequired[float],
    'market_cap_min': NotRequired[float],
    'market_cap_max': NotRequired[float],
    'volume_24h_min': NotRequired[float],
    'volume_24h_max': NotRequired[float],
    'circulating_supply_min': NotRequired[float],
    'circulating_supply_max': NotRequired[float],
    'percent_change_24h_min': NotRequired[float],
    'percent_change_24h_max': NotRequired[float],
    'convert': NotRequired[str],
    'convert_id': NotRequired[str],
    'sort': NotRequired[Literal['name', 'symbol', 'date_added', 'market_cap', 'market_cap_strict', 'price', 'circulating_supply', 'total_supply', 'max_supply', 'num_market_pairs', 'volume_24h', 'percent_change_1h', 'percent_change_24h', 'percent_change_7d', 'market_cap_by_total_supply_strict', 'volume_7d', 'volume_30d']],
    'sort_dir': NotRequired[Literal['asc', 'desc']],
    'cryptocurrency_type': NotRequired[Literal['all', 'coins', 'tokens']],
    'tag': NotRequired[str],
    'aux': NotRequired[str],
}, total=False)

CoinmarketcapListingsTextResponseParams = TypedDict('CoinmarketcapListingsTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'start': NotRequired[int],
    'limit': NotRequired[int],
    'price_min': NotRequired[float],
    'price_max': NotRequired[float],
    'market_cap_min': NotRequired[float],
    'market_cap_max': NotRequired[float],
    'volume_24h_min': NotRequired[float],
    'volume_24h_max': NotRequired[float],
    'circulating_supply_min': NotRequired[float],
    'circulating_supply_max': NotRequired[float],
    'percent_change_24h_min': NotRequired[float],
    'percent_change_24h_max': NotRequired[float],
    'convert': NotRequired[str],
    'convert_id': NotRequired[str],
    'sort': NotRequired[Literal['name', 'symbol', 'date_added', 'market_cap', 'market_cap_strict', 'price', 'circulating_supply', 'total_supply', 'max_supply', 'num_market_pairs', 'volume_24h', 'percent_change_1h', 'percent_change_24h', 'percent_change_7d', 'market_cap_by_total_supply_strict', 'volume_7d', 'volume_30d']],
    'sort_dir': NotRequired[Literal['asc', 'desc']],
    'cryptocurrency_type': NotRequired[Literal['all', 'coins', 'tokens']],
    'tag': NotRequired[str],
    'aux': NotRequired[str],
}, total=False)

CoinmarketcapListingsStreamParams = TypedDict('CoinmarketcapListingsStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'start': NotRequired[int],
    'limit': NotRequired[int],
    'price_min': NotRequired[float],
    'price_max': NotRequired[float],
    'market_cap_min': NotRequired[float],
    'market_cap_max': NotRequired[float],
    'volume_24h_min': NotRequired[float],
    'volume_24h_max': NotRequired[float],
    'circulating_supply_min': NotRequired[float],
    'circulating_supply_max': NotRequired[float],
    'percent_change_24h_min': NotRequired[float],
    'percent_change_24h_max': NotRequired[float],
    'convert': NotRequired[str],
    'convert_id': NotRequired[str],
    'sort': NotRequired[Literal['name', 'symbol', 'date_added', 'market_cap', 'market_cap_strict', 'price', 'circulating_supply', 'total_supply', 'max_supply', 'num_market_pairs', 'volume_24h', 'percent_change_1h', 'percent_change_24h', 'percent_change_7d', 'market_cap_by_total_supply_strict', 'volume_7d', 'volume_30d']],
    'sort_dir': NotRequired[Literal['asc', 'desc']],
    'cryptocurrency_type': NotRequired[Literal['all', 'coins', 'tokens']],
    'tag': NotRequired[str],
    'aux': NotRequired[str],
}, total=False)

CoinmarketcapMapDefaultParams = TypedDict('CoinmarketcapMapDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'listing_status': NotRequired[str],
    'start': NotRequired[int],
    'limit': NotRequired[int],
    'sort': NotRequired[Literal['cmc_rank', 'id']],
    'symbol': NotRequired[str],
    'aux': NotRequired[str],
}, total=False)

CoinmarketcapMapTextResponseParams = TypedDict('CoinmarketcapMapTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'listing_status': NotRequired[str],
    'start': NotRequired[int],
    'limit': NotRequired[int],
    'sort': NotRequired[Literal['cmc_rank', 'id']],
    'symbol': NotRequired[str],
    'aux': NotRequired[str],
}, total=False)

CoinmarketcapMapStreamParams = TypedDict('CoinmarketcapMapStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'listing_status': NotRequired[str],
    'start': NotRequired[int],
    'limit': NotRequired[int],
    'sort': NotRequired[Literal['cmc_rank', 'id']],
    'symbol': NotRequired[str],
    'aux': NotRequired[str],
}, total=False)

CoinmarketcapQuotesDefaultParams = TypedDict('CoinmarketcapQuotesDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'id': NotRequired[str],
    'slug': NotRequired[str],
    'symbol': NotRequired[str],
    'convert': NotRequired[str],
    'convert_id': NotRequired[str],
    'aux': NotRequired[str],
    'skip_invalid': NotRequired[bool],
}, total=False)

CoinmarketcapQuotesTextResponseParams = TypedDict('CoinmarketcapQuotesTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'id': NotRequired[str],
    'slug': NotRequired[str],
    'symbol': NotRequired[str],
    'convert': NotRequired[str],
    'convert_id': NotRequired[str],
    'aux': NotRequired[str],
    'skip_invalid': NotRequired[bool],
}, total=False)

CoinmarketcapQuotesStreamParams = TypedDict('CoinmarketcapQuotesStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'id': NotRequired[str],
    'slug': NotRequired[str],
    'symbol': NotRequired[str],
    'convert': NotRequired[str],
    'convert_id': NotRequired[str],
    'aux': NotRequired[str],
    'skip_invalid': NotRequired[bool],
}, total=False)

CoinmarketcapExchangeMapDefaultParams = TypedDict('CoinmarketcapExchangeMapDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'listing_status': NotRequired[str],
    'slug': NotRequired[str],
    'start': NotRequired[int],
    'limit': NotRequired[int],
    'sort': NotRequired[Literal['volume_24h', 'id']],
    'aux': NotRequired[str],
    'crypto_id': NotRequired[str],
}, total=False)

CoinmarketcapExchangeMapTextResponseParams = TypedDict('CoinmarketcapExchangeMapTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'listing_status': NotRequired[str],
    'slug': NotRequired[str],
    'start': NotRequired[int],
    'limit': NotRequired[int],
    'sort': NotRequired[Literal['volume_24h', 'id']],
    'aux': NotRequired[str],
    'crypto_id': NotRequired[str],
}, total=False)

CoinmarketcapExchangeMapStreamParams = TypedDict('CoinmarketcapExchangeMapStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'listing_status': NotRequired[str],
    'slug': NotRequired[str],
    'start': NotRequired[int],
    'limit': NotRequired[int],
    'sort': NotRequired[Literal['volume_24h', 'id']],
    'aux': NotRequired[str],
    'crypto_id': NotRequired[str],
}, total=False)

CoinmarketcapFearGreedDefaultParams = TypedDict('CoinmarketcapFearGreedDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
}, total=False)

CoinmarketcapFearGreedTextResponseParams = TypedDict('CoinmarketcapFearGreedTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
}, total=False)

CoinmarketcapFearGreedStreamParams = TypedDict('CoinmarketcapFearGreedStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
}, total=False)

CoinmarketcapFearGreedHistoryDefaultParams = TypedDict('CoinmarketcapFearGreedHistoryDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'start': NotRequired[int],
    'limit': NotRequired[int],
}, total=False)

CoinmarketcapFearGreedHistoryTextResponseParams = TypedDict('CoinmarketcapFearGreedHistoryTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'start': NotRequired[int],
    'limit': NotRequired[int],
}, total=False)

CoinmarketcapFearGreedHistoryStreamParams = TypedDict('CoinmarketcapFearGreedHistoryStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'start': NotRequired[int],
    'limit': NotRequired[int],
}, total=False)

CoinmarketcapGlobalMetricsDefaultParams = TypedDict('CoinmarketcapGlobalMetricsDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'convert': NotRequired[str],
    'convert_id': NotRequired[str],
}, total=False)

CoinmarketcapGlobalMetricsTextResponseParams = TypedDict('CoinmarketcapGlobalMetricsTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'convert': NotRequired[str],
    'convert_id': NotRequired[str],
}, total=False)

CoinmarketcapGlobalMetricsStreamParams = TypedDict('CoinmarketcapGlobalMetricsStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'convert': NotRequired[str],
    'convert_id': NotRequired[str],
}, total=False)

CoinmarketcapCmc100DefaultParams = TypedDict('CoinmarketcapCmc100DefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
}, total=False)

CoinmarketcapCmc100TextResponseParams = TypedDict('CoinmarketcapCmc100TextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
}, total=False)

CoinmarketcapCmc100StreamParams = TypedDict('CoinmarketcapCmc100StreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
}, total=False)

CoinmarketcapCmc100HistoryDefaultParams = TypedDict('CoinmarketcapCmc100HistoryDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'time_start': NotRequired[str],
    'time_end': NotRequired[str],
    'count': NotRequired[int],
    'interval': NotRequired[Literal['5m', '15m', 'daily']],
}, total=False)

CoinmarketcapCmc100HistoryTextResponseParams = TypedDict('CoinmarketcapCmc100HistoryTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'time_start': NotRequired[str],
    'time_end': NotRequired[str],
    'count': NotRequired[int],
    'interval': NotRequired[Literal['5m', '15m', 'daily']],
}, total=False)

CoinmarketcapCmc100HistoryStreamParams = TypedDict('CoinmarketcapCmc100HistoryStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'time_start': NotRequired[str],
    'time_end': NotRequired[str],
    'count': NotRequired[int],
    'interval': NotRequired[Literal['5m', '15m', 'daily']],
}, total=False)

CoinmarketcapCmc20DefaultParams = TypedDict('CoinmarketcapCmc20DefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
}, total=False)

CoinmarketcapCmc20TextResponseParams = TypedDict('CoinmarketcapCmc20TextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
}, total=False)

CoinmarketcapCmc20StreamParams = TypedDict('CoinmarketcapCmc20StreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
}, total=False)

CoinmarketcapCmc20HistoryDefaultParams = TypedDict('CoinmarketcapCmc20HistoryDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'time_start': NotRequired[str],
    'time_end': NotRequired[str],
    'count': NotRequired[int],
    'interval': NotRequired[Literal['5m', '15m', 'daily']],
}, total=False)

CoinmarketcapCmc20HistoryTextResponseParams = TypedDict('CoinmarketcapCmc20HistoryTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'time_start': NotRequired[str],
    'time_end': NotRequired[str],
    'count': NotRequired[int],
    'interval': NotRequired[Literal['5m', '15m', 'daily']],
}, total=False)

CoinmarketcapCmc20HistoryStreamParams = TypedDict('CoinmarketcapCmc20HistoryStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'time_start': NotRequired[str],
    'time_end': NotRequired[str],
    'count': NotRequired[int],
    'interval': NotRequired[Literal['5m', '15m', 'daily']],
}, total=False)

CoinmarketcapSimplePriceDefaultParams = TypedDict('CoinmarketcapSimplePriceDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'id': NotRequired[str],
    'slug': NotRequired[str],
    'symbol': NotRequired[str],
    'convert': NotRequired[str],
    'convert_id': NotRequired[str],
    'include_market_cap': NotRequired[bool],
    'include_24h_volume': NotRequired[bool],
    'include_24h_change': NotRequired[bool],
    'include_last_updated': NotRequired[bool],
    'include_all': NotRequired[bool],
    'precision': NotRequired[int],
    'skip_invalid': NotRequired[bool],
}, total=False)

CoinmarketcapSimplePriceTextResponseParams = TypedDict('CoinmarketcapSimplePriceTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'id': NotRequired[str],
    'slug': NotRequired[str],
    'symbol': NotRequired[str],
    'convert': NotRequired[str],
    'convert_id': NotRequired[str],
    'include_market_cap': NotRequired[bool],
    'include_24h_volume': NotRequired[bool],
    'include_24h_change': NotRequired[bool],
    'include_last_updated': NotRequired[bool],
    'include_all': NotRequired[bool],
    'precision': NotRequired[int],
    'skip_invalid': NotRequired[bool],
}, total=False)

CoinmarketcapSimplePriceStreamParams = TypedDict('CoinmarketcapSimplePriceStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'id': NotRequired[str],
    'slug': NotRequired[str],
    'symbol': NotRequired[str],
    'convert': NotRequired[str],
    'convert_id': NotRequired[str],
    'include_market_cap': NotRequired[bool],
    'include_24h_volume': NotRequired[bool],
    'include_24h_change': NotRequired[bool],
    'include_last_updated': NotRequired[bool],
    'include_all': NotRequired[bool],
    'precision': NotRequired[int],
    'skip_invalid': NotRequired[bool],
}, total=False)

CoinmarketcapPriceConversionDefaultParams = TypedDict('CoinmarketcapPriceConversionDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'amount': Required[float],
    'id': NotRequired[str],
    'symbol': NotRequired[str],
    'time': NotRequired[str],
    'convert': NotRequired[str],
    'convert_id': NotRequired[str],
}, total=False)

CoinmarketcapPriceConversionTextResponseParams = TypedDict('CoinmarketcapPriceConversionTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'amount': Required[float],
    'id': NotRequired[str],
    'symbol': NotRequired[str],
    'time': NotRequired[str],
    'convert': NotRequired[str],
    'convert_id': NotRequired[str],
}, total=False)

CoinmarketcapPriceConversionStreamParams = TypedDict('CoinmarketcapPriceConversionStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'amount': Required[float],
    'id': NotRequired[str],
    'symbol': NotRequired[str],
    'time': NotRequired[str],
    'convert': NotRequired[str],
    'convert_id': NotRequired[str],
}, total=False)
