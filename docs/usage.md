# CoinMarketCap API endpoint reference and client usage

This reference lists all 18 public CoinMarketCap API endpoints exposed by the JavaScript/TypeScript, Python, Go, Ruby, Java, PHP, and Rust clients, including the `@crawlora-org/coinmarketcap`, `crawlora-coinmarketcap`, and `crawlora-coinmarketcap` packages. The clients call Crawlora's hosted API. Set `CRAWLORA_API_KEY` to a key for your Crawlora account before making requests. Service usage is billed under that account. These clients do not run a browser or scrape CoinMarketCap locally; Crawlora is independent from and not endorsed by CoinMarketCap or its owners.

The package tracks the public API contract revision `sha256:039af7aa0927c2fa0d3fca6b8a8274508f5f0396220a379eb7c78ffb5f3e3f09` bundled with release `0.1.0`. Maintainers can preview daily contract updates with the repository's `Sync live API contract` workflow; unchanged contracts do not produce package releases.

All language packages expose the selected public API operations in the bundled contract. JavaScript uses camelCase methods, Python and Rust use snake_case methods. JavaScript, Python, and Rust methods are grouped under `coinmarketcap`; Rust uses typed parameter structs and returns the complete HTTP response.

## Examples

The checked-in examples discover current entities or feeds before making the related requests, using parameter names and values supported by the API contract:

- [JavaScript](../examples/javascript.mjs)
- [Python](../examples/python.py)
- [Rust](../rust/examples/quick_start.rs)



## Complete operation reference

Required and optional parameter names below come from this package's generated OpenAPI contract. Path parameters are passed alongside query and body values in the same method argument object/keywords.

| JavaScript | Python | Rust | Endpoint | Parameters | Description |
| --- | --- | --- | --- | --- | --- |
| `altcoinSeason` | `altcoin_season` | `coinmarketcap.altcoin_season` | `GET /coinmarketcap/altcoin-season` | — | Get the CMC Altcoin Season index |
| `altcoinSeasonHistory` | `altcoin_season_history` | `coinmarketcap.altcoin_season_history` | `GET /coinmarketcap/altcoin-season/history` | `timeframe` (query, optional; values: `7d`, `30d`, `90d`) | Get CMC Altcoin Season history |
| `categories` | `categories` | `coinmarketcap.categories` | `GET /coinmarketcap/cryptocurrency/categories` | `start` (query, optional), `limit` (query, optional), `id` (query, optional), `slug` (query, optional), `symbol` (query, optional) | List CoinMarketCap categories |
| `category` | `category` | `coinmarketcap.category` | `GET /coinmarketcap/cryptocurrency/category` | `id` (query, required), `start` (query, optional), `limit` (query, optional), `convert` (query, optional), `convert_id` (query, optional) | Get one CoinMarketCap category |
| `cmc100` | `cmc100` | `coinmarketcap.cmc100` | `GET /coinmarketcap/index/cmc100` | — | Get the latest CMC 100 index |
| `cmc100History` | `cmc100_history` | `coinmarketcap.cmc100_history` | `GET /coinmarketcap/index/cmc100/history` | `time_start` (query, optional), `time_end` (query, optional), `count` (query, optional), `interval` (query, optional; values: `5m`, `15m`, `daily`) | Get CMC 100 index history |
| `cmc20` | `cmc20` | `coinmarketcap.cmc20` | `GET /coinmarketcap/index/cmc20` | — | Get the latest CMC 20 index |
| `cmc20History` | `cmc20_history` | `coinmarketcap.cmc20_history` | `GET /coinmarketcap/index/cmc20/history` | `time_start` (query, optional), `time_end` (query, optional), `count` (query, optional), `interval` (query, optional; values: `5m`, `15m`, `daily`) | Get CMC 20 index history |
| `exchangeMap` | `exchange_map` | `coinmarketcap.exchange_map` | `GET /coinmarketcap/exchange/map` | `listing_status` (query, optional), `slug` (query, optional), `start` (query, optional), `limit` (query, optional), `sort` (query, optional; values: `volume_24h`, `id`), `aux` (query, optional), `crypto_id` (query, optional) | Get the CoinMarketCap exchange id map |
| `fearGreed` | `fear_greed` | `coinmarketcap.fear_greed` | `GET /coinmarketcap/fear-and-greed` | — | Get the CMC Fear and Greed index |
| `fearGreedHistory` | `fear_greed_history` | `coinmarketcap.fear_greed_history` | `GET /coinmarketcap/fear-and-greed/history` | `start` (query, optional), `limit` (query, optional) | Get CMC Fear and Greed history |
| `globalMetrics` | `global_metrics` | `coinmarketcap.global_metrics` | `GET /coinmarketcap/global-metrics` | `convert` (query, optional), `convert_id` (query, optional) | Get CoinMarketCap global market metrics |
| `info` | `info` | `coinmarketcap.info` | `GET /coinmarketcap/cryptocurrency/info` | `id` (query, optional), `slug` (query, optional), `symbol` (query, optional), `address` (query, optional), `skip_invalid` (query, optional), `aux` (query, optional) | Get CoinMarketCap cryptocurrency metadata |
| `listings` | `listings` | `coinmarketcap.listings` | `GET /coinmarketcap/cryptocurrency/listings` | `start` (query, optional), `limit` (query, optional), `price_min` (query, optional), `price_max` (query, optional), `market_cap_min` (query, optional), `market_cap_max` (query, optional), `volume_24h_min` (query, optional), `volume_24h_max` (query, optional), `circulating_supply_min` (query, optional), `circulating_supply_max` (query, optional), `percent_change_24h_min` (query, optional), `percent_change_24h_max` (query, optional), `convert` (query, optional), `convert_id` (query, optional), `sort` (query, optional; values: `name`, `symbol`, `date_added`, `market_cap`, `market_cap_strict`, `price`, `circulating_supply`, `total_supply`, `max_supply`, `num_market_pairs`, `volume_24h`, `percent_change_1h`, `percent_change_24h`, `percent_change_7d`, `market_cap_by_total_supply_strict`, `volume_7d`, `volume_30d`), `sort_dir` (query, optional; values: `asc`, `desc`), `cryptocurrency_type` (query, optional; values: `all`, `coins`, `tokens`), `tag` (query, optional), `aux` (query, optional) | List CoinMarketCap cryptocurrencies |
| `map` | `map` | `coinmarketcap.map` | `GET /coinmarketcap/cryptocurrency/map` | `listing_status` (query, optional), `start` (query, optional), `limit` (query, optional), `sort` (query, optional; values: `cmc_rank`, `id`), `symbol` (query, optional), `aux` (query, optional) | Get the CoinMarketCap cryptocurrency id map |
| `priceConversion` | `price_conversion` | `coinmarketcap.price_conversion` | `GET /coinmarketcap/tools/price-conversion` | `amount` (query, required), `id` (query, optional), `symbol` (query, optional), `time` (query, optional), `convert` (query, optional), `convert_id` (query, optional) | Convert an amount with CoinMarketCap prices |
| `quotes` | `quotes` | `coinmarketcap.quotes` | `GET /coinmarketcap/cryptocurrency/quotes` | `id` (query, optional), `slug` (query, optional), `symbol` (query, optional), `convert` (query, optional), `convert_id` (query, optional), `aux` (query, optional), `skip_invalid` (query, optional) | Get CoinMarketCap latest quotes |
| `simplePrice` | `simple_price` | `coinmarketcap.simple_price` | `GET /coinmarketcap/simple/price` | `id` (query, optional), `slug` (query, optional), `symbol` (query, optional), `convert` (query, optional), `convert_id` (query, optional), `include_market_cap` (query, optional), `include_24h_volume` (query, optional), `include_24h_change` (query, optional), `include_last_updated` (query, optional), `include_all` (query, optional), `precision` (query, optional), `skip_invalid` (query, optional) | Get CoinMarketCap simple prices |

## Client forms

- JavaScript: import `CoinMarketCapClient` (also exported as `Client`) from `@crawlora-org/coinmarketcap`; use `new CoinMarketCapClient({ apiKey })` and `await client.method({ ... })`.
- Python: import `CoinMarketCapClient` (also exported as `Client`) from `crawlora_coinmarketcap`; use `with CoinMarketCapClient(api_key=...) as client` and `client.method(...)`.
- Python async class: `AsyncCoinMarketCapClient`, used with `async with` and `await`.
- Rust: add `crawlora-coinmarketcap` with Cargo; import `Client` and the generated operation parameter struct, then call `client.coinmarketcap.<snake_case_method>(params).await`. See the [Rust example](https://github.com/Crawlora-org/crawlora-coinmarketcap/blob/main/rust/examples/quick_start.rs).

See the package READMEs for installation details. Keep API keys in environment variables or a secret store; do not commit them.
