# Crawlora CoinMarketCap API client for PHP (`crawlora/coinmarketcap`)

This PHP package calls Crawlora's hosted CoinMarketCap API at `https://api.crawlora.net/api/v1`. It exposes 18 endpoints covering cryptocurrency listings and quotes, asset categories, global metrics, and market indices. It does not call or scrape CoinMarketCap directly. Requests require a Crawlora API key and use your Crawlora account's service plan.

[Try in Playground](https://crawlora.net/playground?utm_source=packagist&utm_medium=referral&utm_campaign=platform-clients&utm_content=coinmarketcap-php-playground) · [Sign up](https://crawlora.net/signup?utm_source=packagist&utm_medium=referral&utm_campaign=platform-clients&utm_content=coinmarketcap-php-signup) · [Get an API key](https://crawlora.net/app/api-keys?utm_source=packagist&utm_medium=referral&utm_campaign=platform-clients&utm_content=coinmarketcap-php-api-keys) · [Pricing](https://crawlora.net/pricing?utm_source=packagist&utm_medium=referral&utm_campaign=platform-clients&utm_content=coinmarketcap-php-pricing)

## Install

```sh
composer require crawlora/coinmarketcap
```

Create an account at [crawlora.net](https://crawlora.net/signup?utm_source=packagist&utm_medium=referral&utm_campaign=platform-clients&utm_content=coinmarketcap-php-signup), open the [Crawlora console](https://crawlora.net/app?utm_source=packagist&utm_medium=referral&utm_campaign=platform-clients&utm_content=coinmarketcap-php-console) to get an API key, then set `CRAWLORA_API_KEY` in your environment.

```php
<?php
require __DIR__ . '/vendor/autoload.php';

$client = new Crawlora\Coinmarketcap\Client(apiKey: getenv('CRAWLORA_API_KEY'));
$result = $client->request("coinmarketcap-categories", ['start' => 1, 'limit' => 10]);
print_r($result);
$client->close();
```

The client uses PHP cURL and JSON. Constructor options are `apiKey`, `baseUrl`, and `timeout`. Call the operation-specific method for direct access to each supported operation, or `request($operationId, $params, $responseType)` to dispatch by operation ID. Set `$responseType` to `text` for raw text output such as transcript formats. The package includes 18 API operations.

## Supported CoinMarketCap API endpoints

Browse every route included in this Composer package. The [endpoint reference](https://github.com/Crawlora-org/crawlora-coinmarketcap/blob/main/docs/usage.md) includes parameter and response details.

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

See [Crawlora](https://crawlora.net/?utm_source=packagist&utm_medium=referral&utm_campaign=platform-clients&utm_content=coinmarketcap-php-homepage), the [API documentation](https://crawlora.net/docs?utm_source=packagist&utm_medium=referral&utm_campaign=platform-clients&utm_content=coinmarketcap-php-api-docs), and the [PHP client source](https://github.com/Crawlora-org/crawlora-coinmarketcap). The complete operation and parameter reference is in the [platform repository](https://github.com/Crawlora-org/crawlora-coinmarketcap/blob/main/docs/usage.md).
