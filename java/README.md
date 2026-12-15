# Crawlora CoinMarketCap API client for Java

The official Java client for Crawlora's hosted CoinMarketCap API. It exposes 18 endpoints covering cryptocurrency listings and quotes, asset categories, global metrics, and market indices. Requests use your `x-api-key`; the client does not connect to the upstream site directly.

[Try in Playground](https://crawlora.net/playground?utm_source=maven-central&utm_medium=referral&utm_campaign=platform-clients&utm_content=coinmarketcap-java-playground) · [Sign up](https://crawlora.net/signup?utm_source=maven-central&utm_medium=referral&utm_campaign=platform-clients&utm_content=coinmarketcap-java-signup) · [Get an API key](https://crawlora.net/app/api-keys?utm_source=maven-central&utm_medium=referral&utm_campaign=platform-clients&utm_content=coinmarketcap-java-api-keys) · [Pricing](https://crawlora.net/pricing?utm_source=maven-central&utm_medium=referral&utm_campaign=platform-clients&utm_content=coinmarketcap-java-pricing)

## Install

```xml
<dependency>
  <groupId>net.crawlora</groupId>
  <artifactId>crawlora-coinmarketcap</artifactId>
  <version>0.1.0</version>
</dependency>
```

## Use

Create an account at [crawlora.net](https://crawlora.net/signup?utm_source=maven-central&utm_medium=referral&utm_campaign=platform-clients&utm_content=coinmarketcap-java-signup), then open the [Crawlora console](https://crawlora.net/app?utm_source=maven-central&utm_medium=referral&utm_campaign=platform-clients&utm_content=coinmarketcap-java-console) to get an API key.

```java
import net.crawlora.coinmarketcap.Client;
import java.time.Duration;
import java.util.Map;

try (Client client = new Client(System.getenv("CRAWLORA_API_KEY"))) {
    Object result = client.categories(Map.ofEntries(Map.entry("start", 1), Map.entry("limit", 10)));
    System.out.println(result);
}
```

Each operation has a direct method that accepts the parameters documented for that endpoint. Use `client.request(operationId, params)` for generic dispatch. `Client.OPERATION_IDS`, `Client.OPERATION_COUNT`, `client.getOperationIds()`, and `client.getOperationCount()` describe this platform's operations only.

For custom hosted API routing and timeouts, use `new Client(apiKey, baseUrl, Duration.ofSeconds(20))`. Text responses are returned as `String`; JSON responses are parsed into Java maps, lists, and scalar values.

## Supported CoinMarketCap API endpoints

Browse every route included in this Java package. The [endpoint reference](https://github.com/Crawlora-org/crawlora-coinmarketcap/blob/main/docs/usage.md) also lists parameters and response details.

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

## Links

- [Crawlora](https://crawlora.net/?utm_source=maven-central&utm_medium=referral&utm_campaign=platform-clients&utm_content=coinmarketcap-java-homepage)
- [Crawlora platform clients](https://github.com/Crawlora-org/crawlora-coinmarketcap)
- [API documentation](https://crawlora.net/docs?utm_source=maven-central&utm_medium=referral&utm_campaign=platform-clients&utm_content=coinmarketcap-java-api-docs)
