import type {
  CrawloraGeneratedGroups,
  OperationId,
  OperationParamsMap,
  OperationRequestArgs,
  OperationResponseMap
} from "./types.js";

export type CrawloraParams = Record<string, unknown>;
export type CrawloraLogEvent = { event: string; [key: string]: unknown };
export interface CrawloraRequestContext { operationId: string; method: string; url: string; headers: Record<string, string> }
export type CrawloraBeforeRequest = (ctx: CrawloraRequestContext) => void | Promise<void>;
export type CrawloraAfterResponse = (operationId: string, status: number, headers: Record<string, string>, body: unknown) => unknown;

export interface CrawloraClientOptions {
  apiKey?: string;
  jwtToken?: string;
  baseUrl?: string;
  timeout?: number;
  retries?: number;
  retryDelay?: number;
  maxRetryDelay?: number;
  retryStatuses?: Iterable<number>;
  isRetryable?: (status: number, error: CrawloraError) => boolean;
  onRetry?: (attempt: number, error: CrawloraError, delay: number) => void;
  requestId?: boolean;
  idempotencyKeys?: boolean;
  rateLimit?: number;
  maxConcurrency?: number;
  logger?: (event: CrawloraLogEvent) => void;
  beforeRequest?: CrawloraBeforeRequest | Iterable<CrawloraBeforeRequest>;
  afterResponse?: CrawloraAfterResponse | Iterable<CrawloraAfterResponse>;
  headers?: Record<string, string>;
  userAgent?: string | false;
  fetch?: typeof globalThis.fetch;
}

export interface CrawloraRequestOptions {
  headers?: Record<string, string>;
  responseType?: "auto" | "json" | "text" | "stream";
  timeout?: number;
  signal?: AbortSignal;
  retries?: number;
  isRetryable?: (status: number, error: CrawloraError) => boolean;
}

export interface OperationDefinition {
  id: string; method: string; path: string; pathParams: string[];
  queryParams: Array<{ name: string; in?: "query"; collectionFormat?: string; type?: string; required?: boolean; enum?: string[] }>;
  formParams: Array<{ name: string; in?: "formData"; type?: string; required?: boolean; enum?: string[] }>;
  bodyParam?: string; bodyRequired?: boolean; consumes: string[]; produces: string[]; security: string[];
  paginatable?: boolean; cursorParams?: string[];
}

export class CrawloraError extends Error {
  status: number; code?: number; body: unknown; headers: Record<string, string>;
  response?: Response; cause?: unknown; retryable?: boolean; requestId?: string;
}
export class CrawloraClientError extends CrawloraError {}
export class CrawloraServerError extends CrawloraError {}
export class CrawloraNetworkError extends CrawloraError {}

export interface CrawloraPaginateOptions extends CrawloraRequestOptions {
  pageParam?: string; cursorParam?: string; nextCursor?: (page: unknown) => unknown;
  start?: unknown; step?: number; maxPages?: number;
}
export interface CrawloraPaginateItemsOptions extends CrawloraPaginateOptions {
  items?: (page: unknown) => Iterable<unknown>;
}

export class CrawloraClient {
  constructor(options?: CrawloraClientOptions);
  request<I extends OperationId>(operationId: I, params: OperationParamsMap[I], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  request<I extends OperationId>(operationId: I, params: OperationParamsMap[I], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  request<I extends OperationId>(operationId: I, ...args: OperationRequestArgs<I>): Promise<OperationResponseMap[I]>;
  operation<I extends OperationId>(operationId: I, params: OperationParamsMap[I], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  operation<I extends OperationId>(operationId: I, params: OperationParamsMap[I], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  operation<I extends OperationId>(operationId: I, ...args: OperationRequestArgs<I>): Promise<OperationResponseMap[I]>;
  paginate<I extends OperationId>(operationId: I, params?: OperationParamsMap[I], options?: CrawloraPaginateOptions): AsyncGenerator<OperationResponseMap[I], void, unknown>;
  paginateItems<I extends OperationId>(operationId: I, params?: OperationParamsMap[I], options?: CrawloraPaginateItemsOptions): AsyncGenerator<unknown, void, unknown>;
  [group: string]: unknown;
}
export interface CrawloraClient extends CrawloraGeneratedGroups {}

export class CoinMarketCapClient extends CrawloraClient {
  request<I extends OperationId>(operationId: I, params: OperationParamsMap[I], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  operation<I extends OperationId>(operationId: I, params: OperationParamsMap[I], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  altcoinSeason(params?: OperationParamsMap["coinmarketcap-altcoin-season"], options?: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  altcoinSeasonHistory(params?: OperationParamsMap["coinmarketcap-altcoin-season-history"], options?: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  categories(params?: OperationParamsMap["coinmarketcap-categories"], options?: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  category(params: OperationParamsMap["coinmarketcap-category"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  info(params?: OperationParamsMap["coinmarketcap-info"], options?: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  listings(params?: OperationParamsMap["coinmarketcap-listings"], options?: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  map(params?: OperationParamsMap["coinmarketcap-map"], options?: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  quotes(params?: OperationParamsMap["coinmarketcap-quotes"], options?: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  exchangeMap(params?: OperationParamsMap["coinmarketcap-exchange-map"], options?: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  fearGreed(params?: OperationParamsMap["coinmarketcap-fear-greed"], options?: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  fearGreedHistory(params?: OperationParamsMap["coinmarketcap-fear-greed-history"], options?: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  globalMetrics(params?: OperationParamsMap["coinmarketcap-global-metrics"], options?: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  cmc100(params?: OperationParamsMap["coinmarketcap-cmc100"], options?: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  cmc100History(params?: OperationParamsMap["coinmarketcap-cmc100-history"], options?: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  cmc20(params?: OperationParamsMap["coinmarketcap-cmc20"], options?: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  cmc20History(params?: OperationParamsMap["coinmarketcap-cmc20-history"], options?: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  simplePrice(params?: OperationParamsMap["coinmarketcap-simple-price"], options?: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  priceConversion(params: OperationParamsMap["coinmarketcap-price-conversion"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  request<I extends OperationId>(operationId: I, params: OperationParamsMap[I], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  operation<I extends OperationId>(operationId: I, params: OperationParamsMap[I], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  altcoinSeason(params?: OperationParamsMap["coinmarketcap-altcoin-season"], options?: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  altcoinSeasonHistory(params?: OperationParamsMap["coinmarketcap-altcoin-season-history"], options?: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  categories(params?: OperationParamsMap["coinmarketcap-categories"], options?: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  category(params: OperationParamsMap["coinmarketcap-category"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  info(params?: OperationParamsMap["coinmarketcap-info"], options?: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  listings(params?: OperationParamsMap["coinmarketcap-listings"], options?: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  map(params?: OperationParamsMap["coinmarketcap-map"], options?: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  quotes(params?: OperationParamsMap["coinmarketcap-quotes"], options?: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  exchangeMap(params?: OperationParamsMap["coinmarketcap-exchange-map"], options?: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  fearGreed(params?: OperationParamsMap["coinmarketcap-fear-greed"], options?: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  fearGreedHistory(params?: OperationParamsMap["coinmarketcap-fear-greed-history"], options?: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  globalMetrics(params?: OperationParamsMap["coinmarketcap-global-metrics"], options?: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  cmc100(params?: OperationParamsMap["coinmarketcap-cmc100"], options?: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  cmc100History(params?: OperationParamsMap["coinmarketcap-cmc100-history"], options?: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  cmc20(params?: OperationParamsMap["coinmarketcap-cmc20"], options?: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  cmc20History(params?: OperationParamsMap["coinmarketcap-cmc20-history"], options?: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  simplePrice(params?: OperationParamsMap["coinmarketcap-simple-price"], options?: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  priceConversion(params: OperationParamsMap["coinmarketcap-price-conversion"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;

  request<I extends OperationId>(operationId: I, params: OperationParamsMap[I], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  request<I extends OperationId>(operationId: I, ...args: OperationRequestArgs<I>): Promise<OperationResponseMap[I]>;
  operation<I extends OperationId>(operationId: I, params: OperationParamsMap[I], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  operation<I extends OperationId>(operationId: I, ...args: OperationRequestArgs<I>): Promise<OperationResponseMap[I]>;
  altcoinSeason(...args: OperationRequestArgs<"coinmarketcap-altcoin-season">): Promise<OperationResponseMap["coinmarketcap-altcoin-season"]>;
  altcoinSeasonHistory(...args: OperationRequestArgs<"coinmarketcap-altcoin-season-history">): Promise<OperationResponseMap["coinmarketcap-altcoin-season-history"]>;
  categories(...args: OperationRequestArgs<"coinmarketcap-categories">): Promise<OperationResponseMap["coinmarketcap-categories"]>;
  category(...args: OperationRequestArgs<"coinmarketcap-category">): Promise<OperationResponseMap["coinmarketcap-category"]>;
  info(...args: OperationRequestArgs<"coinmarketcap-info">): Promise<OperationResponseMap["coinmarketcap-info"]>;
  listings(...args: OperationRequestArgs<"coinmarketcap-listings">): Promise<OperationResponseMap["coinmarketcap-listings"]>;
  map(...args: OperationRequestArgs<"coinmarketcap-map">): Promise<OperationResponseMap["coinmarketcap-map"]>;
  quotes(...args: OperationRequestArgs<"coinmarketcap-quotes">): Promise<OperationResponseMap["coinmarketcap-quotes"]>;
  exchangeMap(...args: OperationRequestArgs<"coinmarketcap-exchange-map">): Promise<OperationResponseMap["coinmarketcap-exchange-map"]>;
  fearGreed(...args: OperationRequestArgs<"coinmarketcap-fear-greed">): Promise<OperationResponseMap["coinmarketcap-fear-greed"]>;
  fearGreedHistory(...args: OperationRequestArgs<"coinmarketcap-fear-greed-history">): Promise<OperationResponseMap["coinmarketcap-fear-greed-history"]>;
  globalMetrics(...args: OperationRequestArgs<"coinmarketcap-global-metrics">): Promise<OperationResponseMap["coinmarketcap-global-metrics"]>;
  cmc100(...args: OperationRequestArgs<"coinmarketcap-cmc100">): Promise<OperationResponseMap["coinmarketcap-cmc100"]>;
  cmc100History(...args: OperationRequestArgs<"coinmarketcap-cmc100-history">): Promise<OperationResponseMap["coinmarketcap-cmc100-history"]>;
  cmc20(...args: OperationRequestArgs<"coinmarketcap-cmc20">): Promise<OperationResponseMap["coinmarketcap-cmc20"]>;
  cmc20History(...args: OperationRequestArgs<"coinmarketcap-cmc20-history">): Promise<OperationResponseMap["coinmarketcap-cmc20-history"]>;
  simplePrice(...args: OperationRequestArgs<"coinmarketcap-simple-price">): Promise<OperationResponseMap["coinmarketcap-simple-price"]>;
  priceConversion(...args: OperationRequestArgs<"coinmarketcap-price-conversion">): Promise<OperationResponseMap["coinmarketcap-price-conversion"]>;
}
export { CoinMarketCapClient as Client };
export const operations: Record<string, OperationDefinition>;
export const groups: Record<string, Record<string, string>>;
export const operationCount: number;
export const OperationIds: Readonly<Record<string, OperationId>>;
export const VERSION: string;
export * from "./types.js";
export default CoinMarketCapClient;
