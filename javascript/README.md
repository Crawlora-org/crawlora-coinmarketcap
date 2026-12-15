# @crawlora-org/coinmarketcap — CoinMarketCap API client for JavaScript and TypeScript

JavaScript and TypeScript client for Crawlora's hosted CoinMarketCap API.
It exposes 18 API endpoints for cryptocurrency listings and quotes, asset categories, global metrics, and market indices through [Crawlora](https://crawlora.net/?utm_source=npm&utm_medium=referral&utm_campaign=platform-clients&utm_content=coinmarketcap-javascript-homepage). It does not run a browser or scrape CoinMarketCap locally. A Crawlora account and `CRAWLORA_API_KEY` are required, and API use is billed under your Crawlora account. Crawlora is independent from and not endorsed by CoinMarketCap or its owners.

[Try in Playground](https://crawlora.net/playground?utm_source=npm&utm_medium=referral&utm_campaign=platform-clients&utm_content=coinmarketcap-javascript-playground) · [Sign up](https://crawlora.net/signup?utm_source=npm&utm_medium=referral&utm_campaign=platform-clients&utm_content=coinmarketcap-javascript-signup) · [Get an API key](https://crawlora.net/app/api-keys?utm_source=npm&utm_medium=referral&utm_campaign=platform-clients&utm_content=coinmarketcap-javascript-api-keys) · [Pricing](https://crawlora.net/pricing?utm_source=npm&utm_medium=referral&utm_campaign=platform-clients&utm_content=coinmarketcap-javascript-pricing)

## Install

```sh
npm install @crawlora-org/coinmarketcap
```

## Get an API key

Create an account at [crawlora.net](https://crawlora.net/signup?utm_source=npm&utm_medium=referral&utm_campaign=platform-clients&utm_content=coinmarketcap-javascript-signup), then open the [Crawlora console](https://crawlora.net/app?utm_source=npm&utm_medium=referral&utm_campaign=platform-clients&utm_content=coinmarketcap-javascript-console) for API-key setup. Set your key in the shell before running the client:

```sh
export CRAWLORA_API_KEY="your-crawlora-api-key"
```

## Use

Save this example as `example.mjs`, then run `node example.mjs` after installing the package and setting your API key.

```js
import process from "node:process";
import { CoinMarketCapClient } from "@crawlora-org/coinmarketcap";

const apiKey = process.env.CRAWLORA_API_KEY;
if (!apiKey) throw new Error("Set CRAWLORA_API_KEY before running this example.");
const client = new CoinMarketCapClient({ apiKey });
const result1 = await client.categories({ start: 1, limit: 10 });
console.log(result1);
const result2 = await client.altcoinSeason({});
console.log(result2);
```

The client also exports `Client` as an alias for `CoinMarketCapClient`. Operation
methods are available directly in camelCase and through the `coinmarketcap`
group. See the full method and parameter list in the [online reference](https://github.com/Crawlora-org/crawlora-coinmarketcap/blob/main/docs/usage.md).

Methods return promises and can be awaited. See the [runnable example](https://github.com/Crawlora-org/crawlora-coinmarketcap/blob/main/examples/javascript.mjs) for a complete usage example.

## Supported CoinMarketCap API endpoints

This package exposes each route below as a direct method and through the `coinmarketcap` group. See the [endpoint and parameter reference](https://github.com/Crawlora-org/crawlora-coinmarketcap/blob/main/docs/usage.md) for complete input details.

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

Pass your key through `apiKey` or set `CRAWLORA_API_KEY` and read it from the
environment. Keep credentials out of source control and logs. Requests are
made to Crawlora's hosted API. Response data and availability depend on
Crawlora's current API behavior.
