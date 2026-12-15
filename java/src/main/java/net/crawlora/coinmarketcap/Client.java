package net.crawlora.coinmarketcap;

import net.crawlora.Json;

import java.io.IOException;
import java.net.URI;
import java.net.URLEncoder;
import java.net.http.HttpClient;
import java.net.http.HttpRequest;
import java.net.http.HttpResponse;
import java.nio.charset.StandardCharsets;
import java.time.Duration;
import java.util.ArrayList;
import java.util.Collections;
import java.util.LinkedHashMap;
import java.util.List;
import java.util.Map;
import java.util.Objects;
import java.util.Set;
import java.util.TreeSet;

/** Client for the CoinMarketCap endpoints hosted by Crawlora. */
public final class Client implements AutoCloseable {
    public static final String DEFAULT_BASE_URL = "https://api.crawlora.net/api/v1";
    public static final int OPERATION_COUNT = 18;
    public static final List<String> OPERATION_IDS = List.of(
            "coinmarketcap-altcoin-season",
            "coinmarketcap-altcoin-season-history",
            "coinmarketcap-categories",
            "coinmarketcap-category",
            "coinmarketcap-cmc100",
            "coinmarketcap-cmc100-history",
            "coinmarketcap-cmc20",
            "coinmarketcap-cmc20-history",
            "coinmarketcap-exchange-map",
            "coinmarketcap-fear-greed",
            "coinmarketcap-fear-greed-history",
            "coinmarketcap-global-metrics",
            "coinmarketcap-info",
            "coinmarketcap-listings",
            "coinmarketcap-map",
            "coinmarketcap-price-conversion",
            "coinmarketcap-quotes",
            "coinmarketcap-simple-price"
    );

    private static final Map<String, Operation> OPERATIONS;
    static {
        Map<String, Operation> operations = new LinkedHashMap<>();
        operations.put("coinmarketcap-altcoin-season", new Operation("coinmarketcap-altcoin-season", "GET", "/coinmarketcap/altcoin-season", Map.of(), List.of("application/json")));
        operations.put("coinmarketcap-altcoin-season-history", new Operation("coinmarketcap-altcoin-season-history", "GET", "/coinmarketcap/altcoin-season/history", Map.ofEntries(Map.entry("timeframe", new Param("timeframe", "query", false, "string", List.of("7d", "30d", "90d"), "csv"))), List.of("application/json")));
        operations.put("coinmarketcap-categories", new Operation("coinmarketcap-categories", "GET", "/coinmarketcap/cryptocurrency/categories", Map.ofEntries(Map.entry("start", new Param("start", "query", false, "integer", List.of(), "csv")), Map.entry("limit", new Param("limit", "query", false, "integer", List.of(), "csv")), Map.entry("id", new Param("id", "query", false, "string", List.of(), "csv")), Map.entry("slug", new Param("slug", "query", false, "string", List.of(), "csv")), Map.entry("symbol", new Param("symbol", "query", false, "string", List.of(), "csv"))), List.of("application/json")));
        operations.put("coinmarketcap-category", new Operation("coinmarketcap-category", "GET", "/coinmarketcap/cryptocurrency/category", Map.ofEntries(Map.entry("id", new Param("id", "query", true, "string", List.of(), "csv")), Map.entry("start", new Param("start", "query", false, "integer", List.of(), "csv")), Map.entry("limit", new Param("limit", "query", false, "integer", List.of(), "csv")), Map.entry("convert", new Param("convert", "query", false, "string", List.of(), "csv")), Map.entry("convert_id", new Param("convert_id", "query", false, "string", List.of(), "csv"))), List.of("application/json")));
        operations.put("coinmarketcap-info", new Operation("coinmarketcap-info", "GET", "/coinmarketcap/cryptocurrency/info", Map.ofEntries(Map.entry("id", new Param("id", "query", false, "string", List.of(), "csv")), Map.entry("slug", new Param("slug", "query", false, "string", List.of(), "csv")), Map.entry("symbol", new Param("symbol", "query", false, "string", List.of(), "csv")), Map.entry("address", new Param("address", "query", false, "string", List.of(), "csv")), Map.entry("skip_invalid", new Param("skip_invalid", "query", false, "boolean", List.of(), "csv")), Map.entry("aux", new Param("aux", "query", false, "string", List.of(), "csv"))), List.of("application/json")));
        operations.put("coinmarketcap-listings", new Operation("coinmarketcap-listings", "GET", "/coinmarketcap/cryptocurrency/listings", Map.ofEntries(Map.entry("start", new Param("start", "query", false, "integer", List.of(), "csv")), Map.entry("limit", new Param("limit", "query", false, "integer", List.of(), "csv")), Map.entry("price_min", new Param("price_min", "query", false, "number", List.of(), "csv")), Map.entry("price_max", new Param("price_max", "query", false, "number", List.of(), "csv")), Map.entry("market_cap_min", new Param("market_cap_min", "query", false, "number", List.of(), "csv")), Map.entry("market_cap_max", new Param("market_cap_max", "query", false, "number", List.of(), "csv")), Map.entry("volume_24h_min", new Param("volume_24h_min", "query", false, "number", List.of(), "csv")), Map.entry("volume_24h_max", new Param("volume_24h_max", "query", false, "number", List.of(), "csv")), Map.entry("circulating_supply_min", new Param("circulating_supply_min", "query", false, "number", List.of(), "csv")), Map.entry("circulating_supply_max", new Param("circulating_supply_max", "query", false, "number", List.of(), "csv")), Map.entry("percent_change_24h_min", new Param("percent_change_24h_min", "query", false, "number", List.of(), "csv")), Map.entry("percent_change_24h_max", new Param("percent_change_24h_max", "query", false, "number", List.of(), "csv")), Map.entry("convert", new Param("convert", "query", false, "string", List.of(), "csv")), Map.entry("convert_id", new Param("convert_id", "query", false, "string", List.of(), "csv")), Map.entry("sort", new Param("sort", "query", false, "string", List.of("name", "symbol", "date_added", "market_cap", "market_cap_strict", "price", "circulating_supply", "total_supply", "max_supply", "num_market_pairs", "volume_24h", "percent_change_1h", "percent_change_24h", "percent_change_7d", "market_cap_by_total_supply_strict", "volume_7d", "volume_30d"), "csv")), Map.entry("sort_dir", new Param("sort_dir", "query", false, "string", List.of("asc", "desc"), "csv")), Map.entry("cryptocurrency_type", new Param("cryptocurrency_type", "query", false, "string", List.of("all", "coins", "tokens"), "csv")), Map.entry("tag", new Param("tag", "query", false, "string", List.of(), "csv")), Map.entry("aux", new Param("aux", "query", false, "string", List.of(), "csv"))), List.of("application/json")));
        operations.put("coinmarketcap-map", new Operation("coinmarketcap-map", "GET", "/coinmarketcap/cryptocurrency/map", Map.ofEntries(Map.entry("listing_status", new Param("listing_status", "query", false, "string", List.of(), "csv")), Map.entry("start", new Param("start", "query", false, "integer", List.of(), "csv")), Map.entry("limit", new Param("limit", "query", false, "integer", List.of(), "csv")), Map.entry("sort", new Param("sort", "query", false, "string", List.of("cmc_rank", "id"), "csv")), Map.entry("symbol", new Param("symbol", "query", false, "string", List.of(), "csv")), Map.entry("aux", new Param("aux", "query", false, "string", List.of(), "csv"))), List.of("application/json")));
        operations.put("coinmarketcap-quotes", new Operation("coinmarketcap-quotes", "GET", "/coinmarketcap/cryptocurrency/quotes", Map.ofEntries(Map.entry("id", new Param("id", "query", false, "string", List.of(), "csv")), Map.entry("slug", new Param("slug", "query", false, "string", List.of(), "csv")), Map.entry("symbol", new Param("symbol", "query", false, "string", List.of(), "csv")), Map.entry("convert", new Param("convert", "query", false, "string", List.of(), "csv")), Map.entry("convert_id", new Param("convert_id", "query", false, "string", List.of(), "csv")), Map.entry("aux", new Param("aux", "query", false, "string", List.of(), "csv")), Map.entry("skip_invalid", new Param("skip_invalid", "query", false, "boolean", List.of(), "csv"))), List.of("application/json")));
        operations.put("coinmarketcap-exchange-map", new Operation("coinmarketcap-exchange-map", "GET", "/coinmarketcap/exchange/map", Map.ofEntries(Map.entry("listing_status", new Param("listing_status", "query", false, "string", List.of(), "csv")), Map.entry("slug", new Param("slug", "query", false, "string", List.of(), "csv")), Map.entry("start", new Param("start", "query", false, "integer", List.of(), "csv")), Map.entry("limit", new Param("limit", "query", false, "integer", List.of(), "csv")), Map.entry("sort", new Param("sort", "query", false, "string", List.of("volume_24h", "id"), "csv")), Map.entry("aux", new Param("aux", "query", false, "string", List.of(), "csv")), Map.entry("crypto_id", new Param("crypto_id", "query", false, "string", List.of(), "csv"))), List.of("application/json")));
        operations.put("coinmarketcap-fear-greed", new Operation("coinmarketcap-fear-greed", "GET", "/coinmarketcap/fear-and-greed", Map.of(), List.of("application/json")));
        operations.put("coinmarketcap-fear-greed-history", new Operation("coinmarketcap-fear-greed-history", "GET", "/coinmarketcap/fear-and-greed/history", Map.ofEntries(Map.entry("start", new Param("start", "query", false, "integer", List.of(), "csv")), Map.entry("limit", new Param("limit", "query", false, "integer", List.of(), "csv"))), List.of("application/json")));
        operations.put("coinmarketcap-global-metrics", new Operation("coinmarketcap-global-metrics", "GET", "/coinmarketcap/global-metrics", Map.ofEntries(Map.entry("convert", new Param("convert", "query", false, "string", List.of(), "csv")), Map.entry("convert_id", new Param("convert_id", "query", false, "string", List.of(), "csv"))), List.of("application/json")));
        operations.put("coinmarketcap-cmc100", new Operation("coinmarketcap-cmc100", "GET", "/coinmarketcap/index/cmc100", Map.of(), List.of("application/json")));
        operations.put("coinmarketcap-cmc100-history", new Operation("coinmarketcap-cmc100-history", "GET", "/coinmarketcap/index/cmc100/history", Map.ofEntries(Map.entry("time_start", new Param("time_start", "query", false, "string", List.of(), "csv")), Map.entry("time_end", new Param("time_end", "query", false, "string", List.of(), "csv")), Map.entry("count", new Param("count", "query", false, "integer", List.of(), "csv")), Map.entry("interval", new Param("interval", "query", false, "string", List.of("5m", "15m", "daily"), "csv"))), List.of("application/json")));
        operations.put("coinmarketcap-cmc20", new Operation("coinmarketcap-cmc20", "GET", "/coinmarketcap/index/cmc20", Map.of(), List.of("application/json")));
        operations.put("coinmarketcap-cmc20-history", new Operation("coinmarketcap-cmc20-history", "GET", "/coinmarketcap/index/cmc20/history", Map.ofEntries(Map.entry("time_start", new Param("time_start", "query", false, "string", List.of(), "csv")), Map.entry("time_end", new Param("time_end", "query", false, "string", List.of(), "csv")), Map.entry("count", new Param("count", "query", false, "integer", List.of(), "csv")), Map.entry("interval", new Param("interval", "query", false, "string", List.of("5m", "15m", "daily"), "csv"))), List.of("application/json")));
        operations.put("coinmarketcap-simple-price", new Operation("coinmarketcap-simple-price", "GET", "/coinmarketcap/simple/price", Map.ofEntries(Map.entry("id", new Param("id", "query", false, "string", List.of(), "csv")), Map.entry("slug", new Param("slug", "query", false, "string", List.of(), "csv")), Map.entry("symbol", new Param("symbol", "query", false, "string", List.of(), "csv")), Map.entry("convert", new Param("convert", "query", false, "string", List.of(), "csv")), Map.entry("convert_id", new Param("convert_id", "query", false, "string", List.of(), "csv")), Map.entry("include_market_cap", new Param("include_market_cap", "query", false, "boolean", List.of(), "csv")), Map.entry("include_24h_volume", new Param("include_24h_volume", "query", false, "boolean", List.of(), "csv")), Map.entry("include_24h_change", new Param("include_24h_change", "query", false, "boolean", List.of(), "csv")), Map.entry("include_last_updated", new Param("include_last_updated", "query", false, "boolean", List.of(), "csv")), Map.entry("include_all", new Param("include_all", "query", false, "boolean", List.of(), "csv")), Map.entry("precision", new Param("precision", "query", false, "integer", List.of(), "csv")), Map.entry("skip_invalid", new Param("skip_invalid", "query", false, "boolean", List.of(), "csv"))), List.of("application/json")));
        operations.put("coinmarketcap-price-conversion", new Operation("coinmarketcap-price-conversion", "GET", "/coinmarketcap/tools/price-conversion", Map.ofEntries(Map.entry("amount", new Param("amount", "query", true, "number", List.of(), "csv")), Map.entry("id", new Param("id", "query", false, "string", List.of(), "csv")), Map.entry("symbol", new Param("symbol", "query", false, "string", List.of(), "csv")), Map.entry("time", new Param("time", "query", false, "string", List.of(), "csv")), Map.entry("convert", new Param("convert", "query", false, "string", List.of(), "csv")), Map.entry("convert_id", new Param("convert_id", "query", false, "string", List.of(), "csv"))), List.of("application/json")));
        OPERATIONS = Collections.unmodifiableMap(operations);
    }

    private final String apiKey;
    private final String baseUrl;
    private final Duration timeout;
    private final HttpClient http;
    private volatile boolean closed;

    /** Create a client using Crawlora's hosted API and the default 30 second timeout. */
    public Client(String apiKey) {
        this(apiKey, DEFAULT_BASE_URL, Duration.ofSeconds(30));
    }

    /** Create a client with an explicit hosted API base URL and request timeout. */
    public Client(String apiKey, String baseUrl, Duration timeout) {
        if (apiKey == null || apiKey.isBlank()) throw new IllegalArgumentException("apiKey is required");
        if (baseUrl == null || baseUrl.isBlank()) throw new IllegalArgumentException("baseUrl is required");
        this.apiKey = apiKey;
        this.baseUrl = baseUrl.replaceAll("/+$", "");
        this.timeout = Objects.requireNonNull(timeout, "timeout");
        if (timeout.isZero() || timeout.isNegative()) throw new IllegalArgumentException("timeout must be positive");
        this.http = HttpClient.newBuilder().connectTimeout(timeout).build();
    }

    public String getBaseUrl() { return baseUrl; }
    public Duration getTimeout() { return timeout; }
    public int getOperationCount() { return OPERATION_COUNT; }
    public List<String> getOperationIds() { return OPERATION_IDS; }
    public static Map<String, Operation> operations() { return OPERATIONS; }

    /** Dispatch a selected operation by id. Parameters use the exact OpenAPI names. */
    public Object request(String operationId, Map<String, ?> params) {
        if (closed) throw new IllegalStateException("client is closed");
        Operation operation = OPERATIONS.get(operationId);
        if (operation == null) throw new IllegalArgumentException("unknown CoinMarketCap operation: " + operationId);
        Map<String, ?> values = params == null ? Map.of() : params;
        boolean post = operation.method().equals("POST");
        Set<String> unknown = new TreeSet<>(values.keySet());
        unknown.removeAll(operation.params().keySet());
        // POST operations take their JSON body under the body parameter name or "body".
        if (post) {
            unknown.remove("body");
            unknown.remove(operation.bodyParam());
        }
        if (!unknown.isEmpty()) throw new IllegalArgumentException("unknown parameters for " + operationId + ": " + unknown);

        String path = operation.path();
        List<Map.Entry<String, String>> query = new ArrayList<>();
        for (Param param : operation.params().values()) {
            Object value = values.get(param.name());
            if (value == null) {
                if (param.required()) throw new IllegalArgumentException("missing required parameter: " + param.name());
                continue;
            }
            validateEnum(param, value);
            if (param.location().equals("path")) {
                path = path.replace("{" + param.name() + "}", pathEncode(value.toString()));
            } else {
                addQuery(query, param, value);
            }
        }
        if (path.matches(".*\\{[^}]+}.*")) throw new IllegalArgumentException("missing path parameter for " + operationId);
        StringBuilder url = new StringBuilder(baseUrl).append(path);
        for (int i = 0; i < query.size(); i++) {
            url.append(i == 0 ? '?' : '&').append(queryEncode(query.get(i).getKey()))
                    .append('=').append(queryEncode(query.get(i).getValue()));
        }
        HttpRequest.Builder builder = HttpRequest.newBuilder(URI.create(url.toString()))
                .timeout(timeout)
                .header("x-api-key", apiKey)
                .header("Accept", acceptHeader(operation));
        if (post) {
            Object body = values.get(operation.bodyParam());
            if (body == null) body = values.get("body");
            if (body == null) throw new IllegalArgumentException("missing request body for " + operationId);
            String payload = body instanceof String text ? text : Json.write(body);
            builder.header("Content-Type", "application/json")
                    .POST(HttpRequest.BodyPublishers.ofString(payload, StandardCharsets.UTF_8));
        } else {
            builder.GET();
        }
        HttpRequest request = builder.build();
        try {
            HttpResponse<String> response = http.send(request, HttpResponse.BodyHandlers.ofString(StandardCharsets.UTF_8));
            String body = response.body();
            String contentType = response.headers().firstValue("content-type").orElse("").toLowerCase();
            Object parsed = body;
            if (contentType.contains("application/json") && !body.isEmpty()) {
                try { parsed = Json.parse(body); }
                catch (RuntimeException error) { throw new CrawloraException("Crawlora returned invalid JSON", error); }
            }
            if (response.statusCode() < 200 || response.statusCode() >= 300) {
                String message = "Crawlora request failed with HTTP " + response.statusCode();
                if (parsed instanceof Map<?, ?> map && map.get("msg") != null) message = map.get("msg").toString();
                throw new CrawloraException(message, response.statusCode(), parsed);
            }
            return parsed;
        } catch (InterruptedException error) {
            Thread.currentThread().interrupt();
            throw new CrawloraException("Crawlora request interrupted", error);
        } catch (IOException error) {
            throw new CrawloraException("Crawlora network request failed", error);
        }
    }

    public Object altcoinSeason(Map<String, ?> params) { return request("coinmarketcap-altcoin-season", params); }
    public Object altcoinSeasonHistory(Map<String, ?> params) { return request("coinmarketcap-altcoin-season-history", params); }
    public Object categories(Map<String, ?> params) { return request("coinmarketcap-categories", params); }
    public Object category(Map<String, ?> params) { return request("coinmarketcap-category", params); }
    public Object info(Map<String, ?> params) { return request("coinmarketcap-info", params); }
    public Object listings(Map<String, ?> params) { return request("coinmarketcap-listings", params); }
    public Object map(Map<String, ?> params) { return request("coinmarketcap-map", params); }
    public Object quotes(Map<String, ?> params) { return request("coinmarketcap-quotes", params); }
    public Object exchangeMap(Map<String, ?> params) { return request("coinmarketcap-exchange-map", params); }
    public Object fearGreed(Map<String, ?> params) { return request("coinmarketcap-fear-greed", params); }
    public Object fearGreedHistory(Map<String, ?> params) { return request("coinmarketcap-fear-greed-history", params); }
    public Object globalMetrics(Map<String, ?> params) { return request("coinmarketcap-global-metrics", params); }
    public Object cmc100(Map<String, ?> params) { return request("coinmarketcap-cmc100", params); }
    public Object cmc100History(Map<String, ?> params) { return request("coinmarketcap-cmc100-history", params); }
    public Object cmc20(Map<String, ?> params) { return request("coinmarketcap-cmc20", params); }
    public Object cmc20History(Map<String, ?> params) { return request("coinmarketcap-cmc20-history", params); }
    public Object simplePrice(Map<String, ?> params) { return request("coinmarketcap-simple-price", params); }
    public Object priceConversion(Map<String, ?> params) { return request("coinmarketcap-price-conversion", params); }

    private static String acceptHeader(Operation operation) {
        return operation.produces().isEmpty() ? "application/json" : String.join(", ", operation.produces());
    }

    private static void validateEnum(Param param, Object value) {
        if (param.enumValues().isEmpty()) return;
        for (Object item : items(value)) {
            if (!param.enumValues().contains(String.valueOf(item))) {
                throw new IllegalArgumentException("invalid " + param.name() + ": expected one of " + param.enumValues());
            }
        }
    }

    private static void addQuery(List<Map.Entry<String, String>> query, Param param, Object value) {
        List<?> values = items(value);
        String delimiter = switch (param.collectionFormat()) {
            case "ssv" -> " ";
            case "tsv" -> "\t";
            case "pipes" -> "|";
            default -> ",";
        };
        if (value instanceof Iterable<?> || value.getClass().isArray()) {
            String joined = String.join(delimiter, values.stream().map(String::valueOf).toList());
            query.add(Map.entry(param.name(), joined));
        } else {
            query.add(Map.entry(param.name(), String.valueOf(value)));
        }
    }

    private static List<?> items(Object value) {
        if (value instanceof Iterable<?> iterable) {
            List<Object> result = new ArrayList<>();
            iterable.forEach(result::add);
            return result;
        }
        if (value != null && value.getClass().isArray()) {
            int length = java.lang.reflect.Array.getLength(value);
            List<Object> result = new ArrayList<>(length);
            for (int i = 0; i < length; i++) result.add(java.lang.reflect.Array.get(value, i));
            return result;
        }
        return List.of(value);
    }

    private static String pathEncode(String value) {
        return URLEncoder.encode(value, StandardCharsets.UTF_8).replace("+", "%20");
    }

    private static String queryEncode(String value) {
        return URLEncoder.encode(value, StandardCharsets.UTF_8);
    }

    @Override public void close() { closed = true; }
}
