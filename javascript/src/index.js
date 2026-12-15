import { groups } from "./operations.js";
import {
  CrawloraClient,
  CrawloraClientError,
  CrawloraError,
  CrawloraNetworkError,
  CrawloraServerError
} from "./client.js";

export class CoinMarketCapClient extends CrawloraClient {
  constructor(options = {}) {
    super({ ...options, userAgent: options.userAgent ?? "crawlora-coinmarketcap-js/0.1.0" });
    this["altcoinSeason"] = (...args) => this.request("coinmarketcap-altcoin-season", ...args);
    this["altcoinSeasonHistory"] = (...args) => this.request("coinmarketcap-altcoin-season-history", ...args);
    this["categories"] = (...args) => this.request("coinmarketcap-categories", ...args);
    this["category"] = (...args) => this.request("coinmarketcap-category", ...args);
    this["info"] = (...args) => this.request("coinmarketcap-info", ...args);
    this["listings"] = (...args) => this.request("coinmarketcap-listings", ...args);
    this["map"] = (...args) => this.request("coinmarketcap-map", ...args);
    this["quotes"] = (...args) => this.request("coinmarketcap-quotes", ...args);
    this["exchangeMap"] = (...args) => this.request("coinmarketcap-exchange-map", ...args);
    this["fearGreed"] = (...args) => this.request("coinmarketcap-fear-greed", ...args);
    this["fearGreedHistory"] = (...args) => this.request("coinmarketcap-fear-greed-history", ...args);
    this["globalMetrics"] = (...args) => this.request("coinmarketcap-global-metrics", ...args);
    this["cmc100"] = (...args) => this.request("coinmarketcap-cmc100", ...args);
    this["cmc100History"] = (...args) => this.request("coinmarketcap-cmc100-history", ...args);
    this["cmc20"] = (...args) => this.request("coinmarketcap-cmc20", ...args);
    this["cmc20History"] = (...args) => this.request("coinmarketcap-cmc20-history", ...args);
    this["simplePrice"] = (...args) => this.request("coinmarketcap-simple-price", ...args);
    this["priceConversion"] = (...args) => this.request("coinmarketcap-price-conversion", ...args);
  }
}

export { CoinMarketCapClient as Client };
export {
  CrawloraClient,
  CrawloraClientError,
  CrawloraError,
  CrawloraNetworkError,
  CrawloraServerError
};
export { groups, operations, operationCount, OperationIds } from "./operations.js";
export const VERSION = "0.1.0";
export default CoinMarketCapClient;
