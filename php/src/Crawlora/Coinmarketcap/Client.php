<?php

declare(strict_types=1);

namespace Crawlora\Coinmarketcap;

class CrawloraException extends \RuntimeException
{
    public function __construct(string $message, public readonly ?int $status = null, public readonly ?string $operationId = null, public readonly ?string $responseBody = null, ?\Throwable $previous = null)
    {
        parent::__construct($message, 0, $previous);
    }
}

class ClientException extends CrawloraException {}
class ServerException extends CrawloraException {}
class NetworkException extends CrawloraException {}

final class Client
{
    private static array $operations;
    private bool $closed = false;
    private string $apiKey;
    private string $baseUrl;
    private float $timeout;
    private ?\Closure $transport;

    public const PLATFORM = 'coinmarketcap';
    public const VERSION = '0.1.0';
    public const OPERATION_COUNT = 18;
    public const OPERATION_IDS = ["coinmarketcap-altcoin-season", "coinmarketcap-altcoin-season-history", "coinmarketcap-categories", "coinmarketcap-category", "coinmarketcap-cmc100", "coinmarketcap-cmc100-history", "coinmarketcap-cmc20", "coinmarketcap-cmc20-history", "coinmarketcap-exchange-map", "coinmarketcap-fear-greed", "coinmarketcap-fear-greed-history", "coinmarketcap-global-metrics", "coinmarketcap-info", "coinmarketcap-listings", "coinmarketcap-map", "coinmarketcap-price-conversion", "coinmarketcap-quotes", "coinmarketcap-simple-price"];

    public function __construct(?string $apiKey = null, string $baseUrl = 'https://api.crawlora.net/api/v1', float $timeout = 30.0, ?callable $transport = null)
    {
        $this->apiKey = $apiKey ?? (getenv('CRAWLORA_API_KEY') ?: '');
        $this->baseUrl = rtrim($baseUrl, '/');
        $this->timeout = $timeout;
        $this->transport = $transport === null ? null : \Closure::fromCallable($transport);
        self::$operations ??= json_decode(<<<'JSON'
{"coinmarketcap-altcoin-season": {"bodyParam": null, "bodyRequired": false, "id": "coinmarketcap-altcoin-season", "method": "GET", "params": [], "path": "/coinmarketcap/altcoin-season", "pathParams": [], "produces": ["application/json"], "queryParams": [], "security": ["ApiKeyAuth"]}, "coinmarketcap-altcoin-season-history": {"bodyParam": null, "bodyRequired": false, "id": "coinmarketcap-altcoin-season-history", "method": "GET", "params": [{"description": "History window (default 7d).", "enum": ["7d", "30d", "90d"], "in": "query", "name": "timeframe", "type": "string"}], "path": "/coinmarketcap/altcoin-season/history", "pathParams": [], "produces": ["application/json"], "queryParams": [{"enum": ["7d", "30d", "90d"], "in": "query", "name": "timeframe", "type": "string"}], "security": ["ApiKeyAuth"]}, "coinmarketcap-categories": {"bodyParam": null, "bodyRequired": false, "id": "coinmarketcap-categories", "method": "GET", "params": [{"description": "1-based offset of the first item to return.", "in": "query", "minimum": 1, "name": "start", "type": "integer"}, {"description": "Number of rows to return.", "in": "query", "maximum": 5000, "minimum": 1, "name": "limit", "type": "integer"}, {"description": "One or more comma-separated CoinMarketCap ids, such as 1,1027.", "in": "query", "name": "id", "type": "string"}, {"description": "Alternatively comma-separated slugs, such as bitcoin,ethereum.", "in": "query", "name": "slug", "type": "string"}, {"description": "Alternatively comma-separated symbols, such as BTC,ETH.", "in": "query", "name": "symbol", "type": "string"}], "path": "/coinmarketcap/cryptocurrency/categories", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "start", "type": "integer"}, {"in": "query", "name": "limit", "type": "integer"}, {"in": "query", "name": "id", "type": "string"}, {"in": "query", "name": "slug", "type": "string"}, {"in": "query", "name": "symbol", "type": "string"}], "security": ["ApiKeyAuth"]}, "coinmarketcap-category": {"bodyParam": null, "bodyRequired": false, "id": "coinmarketcap-category", "method": "GET", "params": [{"description": "Category id from coinmarketcap_categories.", "in": "query", "name": "id", "required": true, "type": "string"}, {"description": "1-based offset of the first item to return.", "in": "query", "minimum": 1, "name": "start", "type": "integer"}, {"description": "Number of coins to return (default 100).", "in": "query", "maximum": 1000, "minimum": 1, "name": "limit", "type": "integer"}, {"description": "Comma-separated fiat or crypto symbols to quote in (up to 120), such as USD,EUR.", "in": "query", "name": "convert", "type": "string", "x-example": "USD"}, {"description": "Same as convert but by CoinMarketCap currency id, such as 2781 for USD.", "in": "query", "name": "convert_id", "type": "string"}], "path": "/coinmarketcap/cryptocurrency/category", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "id", "required": true, "type": "string"}, {"in": "query", "name": "start", "type": "integer"}, {"in": "query", "name": "limit", "type": "integer"}, {"in": "query", "name": "convert", "type": "string"}, {"in": "query", "name": "convert_id", "type": "string"}], "security": ["ApiKeyAuth"]}, "coinmarketcap-cmc100": {"bodyParam": null, "bodyRequired": false, "id": "coinmarketcap-cmc100", "method": "GET", "params": [], "path": "/coinmarketcap/index/cmc100", "pathParams": [], "produces": ["application/json"], "queryParams": [], "security": ["ApiKeyAuth"]}, "coinmarketcap-cmc100-history": {"bodyParam": null, "bodyRequired": false, "id": "coinmarketcap-cmc100-history", "method": "GET", "params": [{"description": "Unix or ISO 8601 start timestamp.", "in": "query", "name": "time_start", "type": "string"}, {"description": "Unix or ISO 8601 inclusive end timestamp.", "in": "query", "name": "time_end", "type": "string"}, {"description": "Number of interval periods to return (default 5 when no time range).", "in": "query", "minimum": 1, "name": "count", "type": "integer"}, {"description": "Data interval.", "enum": ["5m", "15m", "daily"], "in": "query", "name": "interval", "type": "string"}], "path": "/coinmarketcap/index/cmc100/history", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "time_start", "type": "string"}, {"in": "query", "name": "time_end", "type": "string"}, {"in": "query", "name": "count", "type": "integer"}, {"enum": ["5m", "15m", "daily"], "in": "query", "name": "interval", "type": "string"}], "security": ["ApiKeyAuth"]}, "coinmarketcap-cmc20": {"bodyParam": null, "bodyRequired": false, "id": "coinmarketcap-cmc20", "method": "GET", "params": [], "path": "/coinmarketcap/index/cmc20", "pathParams": [], "produces": ["application/json"], "queryParams": [], "security": ["ApiKeyAuth"]}, "coinmarketcap-cmc20-history": {"bodyParam": null, "bodyRequired": false, "id": "coinmarketcap-cmc20-history", "method": "GET", "params": [{"description": "Unix or ISO 8601 start timestamp.", "in": "query", "name": "time_start", "type": "string"}, {"description": "Unix or ISO 8601 inclusive end timestamp.", "in": "query", "name": "time_end", "type": "string"}, {"description": "Number of interval periods to return (default 5 when no time range).", "in": "query", "minimum": 1, "name": "count", "type": "integer"}, {"description": "Data interval.", "enum": ["5m", "15m", "daily"], "in": "query", "name": "interval", "type": "string"}], "path": "/coinmarketcap/index/cmc20/history", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "time_start", "type": "string"}, {"in": "query", "name": "time_end", "type": "string"}, {"in": "query", "name": "count", "type": "integer"}, {"enum": ["5m", "15m", "daily"], "in": "query", "name": "interval", "type": "string"}], "security": ["ApiKeyAuth"]}, "coinmarketcap-exchange-map": {"bodyParam": null, "bodyRequired": false, "id": "coinmarketcap-exchange-map", "method": "GET", "params": [{"description": "Comma-separated listing statuses: active (default), inactive, untracked.", "in": "query", "name": "listing_status", "type": "string"}, {"description": "Comma-separated exchange slugs to resolve.", "in": "query", "name": "slug", "type": "string"}, {"description": "1-based offset of the first item to return.", "in": "query", "minimum": 1, "name": "start", "type": "integer"}, {"description": "Number of rows to return.", "in": "query", "maximum": 5000, "minimum": 1, "name": "limit", "type": "integer"}, {"description": "Sort field (default id).", "enum": ["volume_24h", "id"], "in": "query", "name": "sort", "type": "string"}, {"description": "Comma-separated supplemental fields: first_historical_data,last_historical_data,is_active,status.", "in": "query", "name": "aux", "type": "string"}, {"description": "Only exchanges that list this cryptocurrency id, such as 1.", "in": "query", "name": "crypto_id", "type": "string"}], "path": "/coinmarketcap/exchange/map", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "listing_status", "type": "string"}, {"in": "query", "name": "slug", "type": "string"}, {"in": "query", "name": "start", "type": "integer"}, {"in": "query", "name": "limit", "type": "integer"}, {"enum": ["volume_24h", "id"], "in": "query", "name": "sort", "type": "string"}, {"in": "query", "name": "aux", "type": "string"}, {"in": "query", "name": "crypto_id", "type": "string"}], "security": ["ApiKeyAuth"]}, "coinmarketcap-fear-greed": {"bodyParam": null, "bodyRequired": false, "id": "coinmarketcap-fear-greed", "method": "GET", "params": [], "path": "/coinmarketcap/fear-and-greed", "pathParams": [], "produces": ["application/json"], "queryParams": [], "security": ["ApiKeyAuth"]}, "coinmarketcap-fear-greed-history": {"bodyParam": null, "bodyRequired": false, "id": "coinmarketcap-fear-greed-history", "method": "GET", "params": [{"description": "1-based offset of the first item to return.", "in": "query", "minimum": 1, "name": "start", "type": "integer"}, {"description": "Number of rows to return (default 50).", "in": "query", "maximum": 500, "minimum": 1, "name": "limit", "type": "integer"}], "path": "/coinmarketcap/fear-and-greed/history", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "start", "type": "integer"}, {"in": "query", "name": "limit", "type": "integer"}], "security": ["ApiKeyAuth"]}, "coinmarketcap-global-metrics": {"bodyParam": null, "bodyRequired": false, "id": "coinmarketcap-global-metrics", "method": "GET", "params": [{"description": "Comma-separated fiat or crypto symbols to quote in (up to 120), such as USD,EUR.", "in": "query", "name": "convert", "type": "string", "x-example": "USD"}, {"description": "Same as convert but by CoinMarketCap currency id, such as 2781 for USD.", "in": "query", "name": "convert_id", "type": "string"}], "path": "/coinmarketcap/global-metrics", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "convert", "type": "string"}, {"in": "query", "name": "convert_id", "type": "string"}], "security": ["ApiKeyAuth"]}, "coinmarketcap-info": {"bodyParam": null, "bodyRequired": false, "id": "coinmarketcap-info", "method": "GET", "params": [{"description": "One or more comma-separated CoinMarketCap ids, such as 1,1027.", "in": "query", "name": "id", "type": "string"}, {"description": "Alternatively comma-separated slugs, such as bitcoin,ethereum.", "in": "query", "name": "slug", "type": "string"}, {"description": "Alternatively comma-separated symbols, such as BTC,ETH.", "in": "query", "name": "symbol", "type": "string"}, {"description": "Alternatively a contract address.", "in": "query", "name": "address", "type": "string"}, {"description": "Skip unknown assets instead of failing the whole request.", "in": "query", "name": "skip_invalid", "type": "boolean"}, {"description": "Comma-separated supplemental fields: urls,logo,description,tags,platform,date_added,notice,status.", "in": "query", "name": "aux", "type": "string"}], "path": "/coinmarketcap/cryptocurrency/info", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "id", "type": "string"}, {"in": "query", "name": "slug", "type": "string"}, {"in": "query", "name": "symbol", "type": "string"}, {"in": "query", "name": "address", "type": "string"}, {"in": "query", "name": "skip_invalid", "type": "boolean"}, {"in": "query", "name": "aux", "type": "string"}], "security": ["ApiKeyAuth"]}, "coinmarketcap-listings": {"bodyParam": null, "bodyRequired": false, "id": "coinmarketcap-listings", "method": "GET", "params": [{"description": "1-based offset of the first item to return.", "in": "query", "minimum": 1, "name": "start", "type": "integer"}, {"description": "Number of rows to return (default 100).", "in": "query", "maximum": 5000, "minimum": 1, "name": "limit", "type": "integer"}, {"description": "Minimum USD price.", "in": "query", "name": "price_min", "type": "number"}, {"description": "Maximum USD price.", "in": "query", "name": "price_max", "type": "number"}, {"description": "Minimum market cap.", "in": "query", "name": "market_cap_min", "type": "number"}, {"description": "Maximum market cap.", "in": "query", "name": "market_cap_max", "type": "number"}, {"description": "Minimum 24h USD volume.", "in": "query", "name": "volume_24h_min", "type": "number"}, {"description": "Maximum 24h USD volume.", "in": "query", "name": "volume_24h_max", "type": "number"}, {"description": "Minimum circulating supply.", "in": "query", "name": "circulating_supply_min", "type": "number"}, {"description": "Maximum circulating supply.", "in": "query", "name": "circulating_supply_max", "type": "number"}, {"description": "Minimum 24h percent change.", "in": "query", "name": "percent_change_24h_min", "type": "number"}, {"description": "Maximum 24h percent change.", "in": "query", "name": "percent_change_24h_max", "type": "number"}, {"description": "Comma-separated fiat or crypto symbols to quote in (up to 120), such as USD,EUR.", "in": "query", "name": "convert", "type": "string", "x-example": "USD"}, {"description": "Same as convert but by CoinMarketCap currency id, such as 2781 for USD.", "in": "query", "name": "convert_id", "type": "string"}, {"description": "Sort field (default market_cap).", "enum": ["name", "symbol", "date_added", "market_cap", "market_cap_strict", "price", "circulating_supply", "total_supply", "max_supply", "num_market_pairs", "volume_24h", "percent_change_1h", "percent_change_24h", "percent_change_7d", "market_cap_by_total_supply_strict", "volume_7d", "volume_30d"], "in": "query", "name": "sort", "type": "string"}, {"description": "Sort direction (default desc).", "enum": ["asc", "desc"], "in": "query", "name": "sort_dir", "type": "string"}, {"description": "Asset type filter (default all).", "enum": ["all", "coins", "tokens"], "in": "query", "name": "cryptocurrency_type", "type": "string"}, {"description": "Tag slug filter such as defi (default all).", "in": "query", "name": "tag", "type": "string"}, {"description": "Comma-separated supplemental fields, such as num_market_pairs,cmc_rank,date_added,tags,platform,max_supply,circulating_supply,total_supply,market_cap_by_total_supply,volume_24h_reported,volume_7d,volume_7d_reported,volume_30d,volume_30d_reported,is_market_cap_included_in_calc.", "in": "query", "name": "aux", "type": "string"}], "path": "/coinmarketcap/cryptocurrency/listings", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "start", "type": "integer"}, {"in": "query", "name": "limit", "type": "integer"}, {"in": "query", "name": "price_min", "type": "number"}, {"in": "query", "name": "price_max", "type": "number"}, {"in": "query", "name": "market_cap_min", "type": "number"}, {"in": "query", "name": "market_cap_max", "type": "number"}, {"in": "query", "name": "volume_24h_min", "type": "number"}, {"in": "query", "name": "volume_24h_max", "type": "number"}, {"in": "query", "name": "circulating_supply_min", "type": "number"}, {"in": "query", "name": "circulating_supply_max", "type": "number"}, {"in": "query", "name": "percent_change_24h_min", "type": "number"}, {"in": "query", "name": "percent_change_24h_max", "type": "number"}, {"in": "query", "name": "convert", "type": "string"}, {"in": "query", "name": "convert_id", "type": "string"}, {"enum": ["name", "symbol", "date_added", "market_cap", "market_cap_strict", "price", "circulating_supply", "total_supply", "max_supply", "num_market_pairs", "volume_24h", "percent_change_1h", "percent_change_24h", "percent_change_7d", "market_cap_by_total_supply_strict", "volume_7d", "volume_30d"], "in": "query", "name": "sort", "type": "string"}, {"enum": ["asc", "desc"], "in": "query", "name": "sort_dir", "type": "string"}, {"enum": ["all", "coins", "tokens"], "in": "query", "name": "cryptocurrency_type", "type": "string"}, {"in": "query", "name": "tag", "type": "string"}, {"in": "query", "name": "aux", "type": "string"}], "security": ["ApiKeyAuth"]}, "coinmarketcap-map": {"bodyParam": null, "bodyRequired": false, "id": "coinmarketcap-map", "method": "GET", "params": [{"description": "Comma-separated listing statuses: active (default), inactive, untracked.", "in": "query", "name": "listing_status", "type": "string"}, {"description": "1-based offset of the first item to return.", "in": "query", "minimum": 1, "name": "start", "type": "integer"}, {"description": "Number of rows to return.", "in": "query", "maximum": 5000, "minimum": 1, "name": "limit", "type": "integer"}, {"description": "Sort field (default id).", "enum": ["cmc_rank", "id"], "in": "query", "name": "sort", "type": "string"}, {"description": "Comma-separated symbols to resolve; other filters are ignored when set.", "in": "query", "name": "symbol", "type": "string"}, {"description": "Comma-separated supplemental fields: platform,first_historical_data,last_historical_data,is_active,status.", "in": "query", "name": "aux", "type": "string"}], "path": "/coinmarketcap/cryptocurrency/map", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "listing_status", "type": "string"}, {"in": "query", "name": "start", "type": "integer"}, {"in": "query", "name": "limit", "type": "integer"}, {"enum": ["cmc_rank", "id"], "in": "query", "name": "sort", "type": "string"}, {"in": "query", "name": "symbol", "type": "string"}, {"in": "query", "name": "aux", "type": "string"}], "security": ["ApiKeyAuth"]}, "coinmarketcap-price-conversion": {"bodyParam": null, "bodyRequired": false, "id": "coinmarketcap-price-conversion", "method": "GET", "params": [{"description": "Amount to convert, 0.00000001 to 1000000000000.", "in": "query", "name": "amount", "required": true, "type": "number"}, {"description": "Source currency CoinMarketCap id.", "in": "query", "name": "id", "type": "string"}, {"description": "Alternatively the source currency symbol.", "in": "query", "name": "symbol", "type": "string"}, {"description": "Unix or ISO 8601 timestamp for historical pricing.", "in": "query", "name": "time", "type": "string"}, {"description": "Comma-separated fiat or crypto symbols to quote in (up to 120), such as USD,EUR.", "in": "query", "name": "convert", "type": "string", "x-example": "USD"}, {"description": "Same as convert but by CoinMarketCap currency id, such as 2781 for USD.", "in": "query", "name": "convert_id", "type": "string"}], "path": "/coinmarketcap/tools/price-conversion", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "amount", "required": true, "type": "number"}, {"in": "query", "name": "id", "type": "string"}, {"in": "query", "name": "symbol", "type": "string"}, {"in": "query", "name": "time", "type": "string"}, {"in": "query", "name": "convert", "type": "string"}, {"in": "query", "name": "convert_id", "type": "string"}], "security": ["ApiKeyAuth"]}, "coinmarketcap-quotes": {"bodyParam": null, "bodyRequired": false, "id": "coinmarketcap-quotes", "method": "GET", "params": [{"description": "One or more comma-separated CoinMarketCap ids, such as 1,1027.", "in": "query", "name": "id", "type": "string"}, {"description": "Alternatively comma-separated slugs, such as bitcoin,ethereum.", "in": "query", "name": "slug", "type": "string"}, {"description": "Alternatively comma-separated symbols, such as BTC,ETH.", "in": "query", "name": "symbol", "type": "string"}, {"description": "Comma-separated fiat or crypto symbols to quote in (up to 120), such as USD,EUR.", "in": "query", "name": "convert", "type": "string", "x-example": "USD"}, {"description": "Same as convert but by CoinMarketCap currency id, such as 2781 for USD.", "in": "query", "name": "convert_id", "type": "string"}, {"description": "Comma-separated supplemental fields to include.", "in": "query", "name": "aux", "type": "string"}, {"description": "Skip unknown assets instead of failing the whole request.", "in": "query", "name": "skip_invalid", "type": "boolean"}], "path": "/coinmarketcap/cryptocurrency/quotes", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "id", "type": "string"}, {"in": "query", "name": "slug", "type": "string"}, {"in": "query", "name": "symbol", "type": "string"}, {"in": "query", "name": "convert", "type": "string"}, {"in": "query", "name": "convert_id", "type": "string"}, {"in": "query", "name": "aux", "type": "string"}, {"in": "query", "name": "skip_invalid", "type": "boolean"}], "security": ["ApiKeyAuth"]}, "coinmarketcap-simple-price": {"bodyParam": null, "bodyRequired": false, "id": "coinmarketcap-simple-price", "method": "GET", "params": [{"description": "One or more comma-separated CoinMarketCap ids, such as 1,1027.", "in": "query", "name": "id", "type": "string"}, {"description": "Alternatively comma-separated slugs, such as bitcoin,ethereum.", "in": "query", "name": "slug", "type": "string"}, {"description": "Alternatively comma-separated symbols, such as BTC,ETH.", "in": "query", "name": "symbol", "type": "string"}, {"description": "Comma-separated fiat or crypto symbols to quote in (up to 120), such as USD,EUR.", "in": "query", "name": "convert", "type": "string", "x-example": "USD"}, {"description": "Same as convert but by CoinMarketCap currency id, such as 2781 for USD.", "in": "query", "name": "convert_id", "type": "string"}, {"description": "Include market_cap in each quote.", "in": "query", "name": "include_market_cap", "type": "boolean"}, {"description": "Include volume_24h in each quote.", "in": "query", "name": "include_24h_volume", "type": "boolean"}, {"description": "Include percent_change_24h in each quote.", "in": "query", "name": "include_24h_change", "type": "boolean"}, {"description": "Include last_updated in each quote.", "in": "query", "name": "include_last_updated", "type": "boolean"}, {"description": "Shortcut that enables every include_* field.", "in": "query", "name": "include_all", "type": "boolean"}, {"description": "Round values to this many decimal places (0-18).", "in": "query", "maximum": 18, "minimum": 0, "name": "precision", "type": "integer"}, {"description": "Skip unknown assets instead of failing the whole request.", "in": "query", "name": "skip_invalid", "type": "boolean"}], "path": "/coinmarketcap/simple/price", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "id", "type": "string"}, {"in": "query", "name": "slug", "type": "string"}, {"in": "query", "name": "symbol", "type": "string"}, {"in": "query", "name": "convert", "type": "string"}, {"in": "query", "name": "convert_id", "type": "string"}, {"in": "query", "name": "include_market_cap", "type": "boolean"}, {"in": "query", "name": "include_24h_volume", "type": "boolean"}, {"in": "query", "name": "include_24h_change", "type": "boolean"}, {"in": "query", "name": "include_last_updated", "type": "boolean"}, {"in": "query", "name": "include_all", "type": "boolean"}, {"in": "query", "name": "precision", "type": "integer"}, {"in": "query", "name": "skip_invalid", "type": "boolean"}], "security": ["ApiKeyAuth"]}}
JSON, true, 512, JSON_THROW_ON_ERROR);
    }

    public function request(string $operationId, array $params = [], string $responseType = 'auto'): mixed
    {
        if ($this->closed) {
            throw new ClientException('Client is closed', null, $operationId);
        }
        $operation = self::$operations[$operationId] ?? null;
        if ($operation === null) {
            throw new ClientException('Unknown operation: ' . $operationId, null, $operationId);
        }
        if ($this->apiKey === '') {
            throw new ClientException('Crawlora API key is required', null, $operationId);
        }
        $payload = $this->requestBody($operation, $params);
        $url = $this->buildUrl($operation, $params);
        $headers = [
            'x-api-key: ' . $this->apiKey,
            'User-Agent: crawlora-coinmarketcap-php/0.1.0',
            'Accept: ' . (in_array('text/plain', $operation['produces'], true) ? 'application/json, text/plain' : 'application/json'),
        ];
        if ($payload !== null) {
            $headers[] = 'Content-Type: application/json';
        }
        try {
            [$status, $contentType, $body] = $this->send($url, $headers, $operationId, $operation['method'], $payload);
        } catch (CrawloraException $exception) {
            throw $exception;
        } catch (\Throwable $exception) {
            throw new NetworkException('Crawlora request failed: ' . $exception->getMessage(), null, $operationId, null, $exception);
        }
        if ($status < 200 || $status >= 300) {
            $class = $status >= 500 ? ServerException::class : ClientException::class;
            throw new $class('Crawlora returned HTTP ' . $status, $status, $operationId, $body);
        }
        return $this->parseResponse($body, $contentType, $operation, $params, $responseType);
    }

    public function close(): void
    {
        $this->closed = true;
    }

    public function isClosed(): bool
    {
        return $this->closed;
    }

    public function operationCount(): int
    {
        return self::OPERATION_COUNT;
    }

    public function operationIds(): array
    {
        return self::OPERATION_IDS;
    }

    public function operations(): array
    {
        return self::$operations;
    }

    public function altcoin_season(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("coinmarketcap-altcoin-season", $params, $responseType);
    }
    public function altcoin_season_history(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("coinmarketcap-altcoin-season-history", $params, $responseType);
    }
    public function categories(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("coinmarketcap-categories", $params, $responseType);
    }
    public function category(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("coinmarketcap-category", $params, $responseType);
    }
    public function info(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("coinmarketcap-info", $params, $responseType);
    }
    public function listings(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("coinmarketcap-listings", $params, $responseType);
    }
    public function map(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("coinmarketcap-map", $params, $responseType);
    }
    public function quotes(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("coinmarketcap-quotes", $params, $responseType);
    }
    public function exchange_map(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("coinmarketcap-exchange-map", $params, $responseType);
    }
    public function fear_greed(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("coinmarketcap-fear-greed", $params, $responseType);
    }
    public function fear_greed_history(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("coinmarketcap-fear-greed-history", $params, $responseType);
    }
    public function global_metrics(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("coinmarketcap-global-metrics", $params, $responseType);
    }
    public function cmc100(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("coinmarketcap-cmc100", $params, $responseType);
    }
    public function cmc100_history(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("coinmarketcap-cmc100-history", $params, $responseType);
    }
    public function cmc20(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("coinmarketcap-cmc20", $params, $responseType);
    }
    public function cmc20_history(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("coinmarketcap-cmc20-history", $params, $responseType);
    }
    public function simple_price(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("coinmarketcap-simple-price", $params, $responseType);
    }
    public function price_conversion(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("coinmarketcap-price-conversion", $params, $responseType);
    }

    /** POST operations take their JSON body under the body parameter name or "body". */
    private function requestBody(array $operation, array $params): ?string
    {
        $name = $operation['bodyParam'] ?? null;
        if ($name === null) {
            return null;
        }
        $value = $params[$name] ?? ($params['body'] ?? null);
        if ($value === null) {
            if ($operation['bodyRequired'] ?? false) {
                throw new ClientException('Missing request body: ' . $name, null, $operation['id']);
            }
            return null;
        }
        return is_string($value) ? $value : json_encode($value, JSON_THROW_ON_ERROR);
    }

    private function buildUrl(array $operation, array $params): string
    {
        $known = array_column($operation['params'], 'name');
        if (($operation['bodyParam'] ?? null) !== null) {
            $known[] = 'body';
        }
        $unknown = array_diff(array_keys($params), $known, ['response_type', '_response_type']);
        if ($unknown !== []) {
            throw new ClientException('Unknown parameters: ' . implode(', ', $unknown), null, $operation['id']);
        }
        $path = $operation['path'];
        foreach ($operation['params'] as $param) {
            if ($param['in'] !== 'path') {
                continue;
            }
            $name = $param['name'];
            if (!array_key_exists($name, $params) || $params[$name] === null) {
                throw new ClientException('Missing path parameter: ' . $name, null, $operation['id']);
            }
            $path = str_replace('{' . $name . '}', rawurlencode((string) $params[$name]), $path);
        }
        $pairs = [];
        foreach ($operation['queryParams'] as $param) {
            $name = $param['name'];
            $value = $params[$name] ?? ($param['default'] ?? null);
            if ($value === null) {
                if ($param['required'] ?? false) {
                    throw new ClientException('Missing query parameter: ' . $name, null, $operation['id']);
                }
                continue;
            }
            $enumValues = $param['enum'] ?? ($param['items']['enum'] ?? null);
            $values = is_array($value) ? $value : [$value];
            $invalidEnum = false;
            foreach ($values as $item) {
                if ($enumValues !== null && !in_array((string) $item, array_map('strval', $enumValues), true)) {
                    $invalidEnum = true;
                    break;
                }
            }
            if ($invalidEnum) {
                throw new ClientException('Invalid value for ' . $name, null, $operation['id']);
            }
            if (is_array($value)) {
                $format = $param['collectionFormat'] ?? 'csv';
                if ($format === 'multi') {
                    foreach ($value as $item) {
                        $pairs[] = [rawurlencode($name), rawurlencode($this->stringify($item))];
                    }
                } else {
                    $separator = ['csv' => ',', 'ssv' => ' ', 'tsv' => "\t", 'pipes' => '|'][$format] ?? ',';
                    $pairs[] = [rawurlencode($name), rawurlencode(implode($separator, array_map([$this, 'stringify'], $value)))];
                }
            } else {
                $pairs[] = [rawurlencode($name), rawurlencode($this->stringify($value))];
            }
        }
        $query = implode('&', array_map(static fn(array $pair): string => $pair[0] . '=' . $pair[1], $pairs));
        return $this->baseUrl . $path . ($query === '' ? '' : '?' . $query);
    }

    private function stringify(mixed $value): string
    {
        if (is_bool($value)) {
            return $value ? 'true' : 'false';
        }
        if (is_array($value)) {
            return json_encode($value, JSON_THROW_ON_ERROR);
        }
        return (string) $value;
    }

    private function send(string $url, array $headers, string $operationId, string $method = 'GET', ?string $payload = null): array
    {
        if ($this->transport !== null) {
            $result = $method === 'POST'
                ? ($this->transport)($url, $headers, $this->timeout, $method, $payload)
                : ($this->transport)($url, $headers, $this->timeout);
            return [(int) $result['status'], (string) ($result['content_type'] ?? ''), (string) ($result['body'] ?? '')];
        }
        $handle = curl_init($url);
        if ($handle === false) {
            throw new NetworkException('Could not initialize cURL', null, $operationId);
        }
        curl_setopt_array($handle, $method === 'POST' ? [
            CURLOPT_POST => true,
            CURLOPT_POSTFIELDS => $payload ?? '',
            CURLOPT_RETURNTRANSFER => true,
            CURLOPT_HTTPHEADER => $headers,
            CURLOPT_TIMEOUT_MS => (int) ($this->timeout * 1000),
            CURLOPT_CONNECTTIMEOUT_MS => (int) ($this->timeout * 1000),
        ] : [
            CURLOPT_HTTPGET => true,
            CURLOPT_RETURNTRANSFER => true,
            CURLOPT_HTTPHEADER => $headers,
            CURLOPT_TIMEOUT_MS => (int) ($this->timeout * 1000),
            CURLOPT_CONNECTTIMEOUT_MS => (int) ($this->timeout * 1000),
        ]);
        $body = curl_exec($handle);
        if ($body === false) {
            $message = curl_error($handle);
            curl_close($handle);
            throw new NetworkException('Crawlora request failed: ' . $message, null, $operationId);
        }
        $status = (int) curl_getinfo($handle, CURLINFO_RESPONSE_CODE);
        $contentType = (string) curl_getinfo($handle, CURLINFO_CONTENT_TYPE);
        curl_close($handle);
        return [$status, $contentType, (string) $body];
    }

    private function parseResponse(string $body, string $contentType, array $operation, array $params, string $responseType): mixed
    {
        if (!in_array($responseType, ['auto', 'json', 'text'], true)) {
            throw new ClientException('responseType must be auto, json, or text', null, $operation['id']);
        }
        $format = null;
        foreach ($operation['params'] as $param) {
            if ($param['name'] === 'format') {
                $format = $param;
                break;
            }
        }
        $textFormats = array_values(array_filter($format['enum'] ?? [], static fn($value): bool => !in_array(strtolower((string) $value), ['json', 'application/json'], true)));
        $rawFormat = isset($params['format']) && in_array((string) $params['format'], array_map('strval', $textFormats), true);
        $jsonFormat = isset($params['format']) && in_array(strtolower((string) $params['format']), ['json', 'application/json'], true);
        $isJson = $jsonFormat || stripos($contentType, 'json') !== false || $operation['produces'] === ['application/json'];
        if ($responseType === 'text' || $rawFormat || ($responseType === 'auto' && !$isJson)) {
            return $body;
        }
        try {
            return json_decode($body, true, 512, JSON_THROW_ON_ERROR);
        } catch (\JsonException $exception) {
            throw new CrawloraException('Invalid JSON response from Crawlora: ' . $exception->getMessage(), null, $operation['id'], $body, $exception);
        }
    }
}
