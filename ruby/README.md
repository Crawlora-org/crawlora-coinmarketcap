# Crawlora CoinMarketCap API client for Ruby (`crawlora-coinmarketcap`)

This Ruby gem calls Crawlora's hosted CoinMarketCap API at `https://api.crawlora.net/api/v1`. It exposes 18 endpoints covering cryptocurrency listings and quotes, asset categories, global metrics, and market indices; it does not call or scrape CoinMarketCap directly. Requests require your Crawlora API key and use your account's service plan.

[Try in Playground](https://crawlora.net/playground?utm_source=rubygems&utm_medium=referral&utm_campaign=platform-clients&utm_content=coinmarketcap-ruby-playground) · [Sign up](https://crawlora.net/signup?utm_source=rubygems&utm_medium=referral&utm_campaign=platform-clients&utm_content=coinmarketcap-ruby-signup) · [Get an API key](https://crawlora.net/app/api-keys?utm_source=rubygems&utm_medium=referral&utm_campaign=platform-clients&utm_content=coinmarketcap-ruby-api-keys) · [Pricing](https://crawlora.net/pricing?utm_source=rubygems&utm_medium=referral&utm_campaign=platform-clients&utm_content=coinmarketcap-ruby-pricing)

## Install

```ruby
gem "crawlora-coinmarketcap"
```

Create an account at [crawlora.net](https://crawlora.net/signup?utm_source=rubygems&utm_medium=referral&utm_campaign=platform-clients&utm_content=coinmarketcap-ruby-signup), open the [Crawlora console](https://crawlora.net/app?utm_source=rubygems&utm_medium=referral&utm_campaign=platform-clients&utm_content=coinmarketcap-ruby-console) to get an API key, and set `CRAWLORA_API_KEY` before running the client:

```ruby
require "json"
require "crawlora/coinmarketcap"

client = Crawlora::Coinmarketcap::Client.new
result = client.request("coinmarketcap-categories", JSON.parse("{\"start\": 1, \"limit\": 10}"))
puts result
client.close
```

Use an operation-specific method for normal calls. `request(operation_id, params = {}, response_type: :auto)` is available for every operation. `response_type: :text` returns raw response text. This gem includes 18 API operations.

```ruby
client = Crawlora::Coinmarketcap::Client.new(api_key: ENV.fetch("CRAWLORA_API_KEY"), timeout: 30)
# client.<operation_method>(<endpoint parameters>)
client.close
```

Client options include `api_key`, `base_url`, and `timeout`. Ruby stdlib provides the HTTP and JSON support.

## Supported CoinMarketCap API endpoints

Browse every route included in this gem. The [endpoint reference](https://github.com/Crawlora-org/crawlora-coinmarketcap/blob/main/docs/usage.md) includes parameter and response details.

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

See [Crawlora](https://crawlora.net/?utm_source=rubygems&utm_medium=referral&utm_campaign=platform-clients&utm_content=coinmarketcap-ruby-homepage), the [API documentation](https://crawlora.net/docs?utm_source=rubygems&utm_medium=referral&utm_campaign=platform-clients&utm_content=coinmarketcap-ruby-api-docs), and [the package repository](https://github.com/Crawlora-org/crawlora-coinmarketcap) for account setup, the API operation reference, and release history.
