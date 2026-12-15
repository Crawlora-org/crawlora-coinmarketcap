require "json"
require "net/http"
require "uri"

module Crawlora
  module Coinmarketcap
    module Errors
      class Error < StandardError
        attr_reader :status, :operation_id, :body

        def initialize(message, status: nil, operation_id: nil, body: nil)
          super(message)
          @status, @operation_id, @body = status, operation_id, body
        end
      end
      class ClientError < Error; end
      class ServerError < Error; end
      class NetworkError < Error; end
    end

    OPERATIONS = JSON.parse(<<~'JSON').freeze
      {"coinmarketcap-altcoin-season": {"bodyParam": null, "bodyRequired": false, "id": "coinmarketcap-altcoin-season", "method": "GET", "params": [], "path": "/coinmarketcap/altcoin-season", "pathParams": [], "produces": ["application/json"], "queryParams": [], "security": ["ApiKeyAuth"]}, "coinmarketcap-altcoin-season-history": {"bodyParam": null, "bodyRequired": false, "id": "coinmarketcap-altcoin-season-history", "method": "GET", "params": [{"description": "History window (default 7d).", "enum": ["7d", "30d", "90d"], "in": "query", "name": "timeframe", "type": "string"}], "path": "/coinmarketcap/altcoin-season/history", "pathParams": [], "produces": ["application/json"], "queryParams": [{"enum": ["7d", "30d", "90d"], "in": "query", "name": "timeframe", "type": "string"}], "security": ["ApiKeyAuth"]}, "coinmarketcap-categories": {"bodyParam": null, "bodyRequired": false, "id": "coinmarketcap-categories", "method": "GET", "params": [{"description": "1-based offset of the first item to return.", "in": "query", "minimum": 1, "name": "start", "type": "integer"}, {"description": "Number of rows to return.", "in": "query", "maximum": 5000, "minimum": 1, "name": "limit", "type": "integer"}, {"description": "One or more comma-separated CoinMarketCap ids, such as 1,1027.", "in": "query", "name": "id", "type": "string"}, {"description": "Alternatively comma-separated slugs, such as bitcoin,ethereum.", "in": "query", "name": "slug", "type": "string"}, {"description": "Alternatively comma-separated symbols, such as BTC,ETH.", "in": "query", "name": "symbol", "type": "string"}], "path": "/coinmarketcap/cryptocurrency/categories", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "start", "type": "integer"}, {"in": "query", "name": "limit", "type": "integer"}, {"in": "query", "name": "id", "type": "string"}, {"in": "query", "name": "slug", "type": "string"}, {"in": "query", "name": "symbol", "type": "string"}], "security": ["ApiKeyAuth"]}, "coinmarketcap-category": {"bodyParam": null, "bodyRequired": false, "id": "coinmarketcap-category", "method": "GET", "params": [{"description": "Category id from coinmarketcap_categories.", "in": "query", "name": "id", "required": true, "type": "string"}, {"description": "1-based offset of the first item to return.", "in": "query", "minimum": 1, "name": "start", "type": "integer"}, {"description": "Number of coins to return (default 100).", "in": "query", "maximum": 1000, "minimum": 1, "name": "limit", "type": "integer"}, {"description": "Comma-separated fiat or crypto symbols to quote in (up to 120), such as USD,EUR.", "in": "query", "name": "convert", "type": "string", "x-example": "USD"}, {"description": "Same as convert but by CoinMarketCap currency id, such as 2781 for USD.", "in": "query", "name": "convert_id", "type": "string"}], "path": "/coinmarketcap/cryptocurrency/category", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "id", "required": true, "type": "string"}, {"in": "query", "name": "start", "type": "integer"}, {"in": "query", "name": "limit", "type": "integer"}, {"in": "query", "name": "convert", "type": "string"}, {"in": "query", "name": "convert_id", "type": "string"}], "security": ["ApiKeyAuth"]}, "coinmarketcap-cmc100": {"bodyParam": null, "bodyRequired": false, "id": "coinmarketcap-cmc100", "method": "GET", "params": [], "path": "/coinmarketcap/index/cmc100", "pathParams": [], "produces": ["application/json"], "queryParams": [], "security": ["ApiKeyAuth"]}, "coinmarketcap-cmc100-history": {"bodyParam": null, "bodyRequired": false, "id": "coinmarketcap-cmc100-history", "method": "GET", "params": [{"description": "Unix or ISO 8601 start timestamp.", "in": "query", "name": "time_start", "type": "string"}, {"description": "Unix or ISO 8601 inclusive end timestamp.", "in": "query", "name": "time_end", "type": "string"}, {"description": "Number of interval periods to return (default 5 when no time range).", "in": "query", "minimum": 1, "name": "count", "type": "integer"}, {"description": "Data interval.", "enum": ["5m", "15m", "daily"], "in": "query", "name": "interval", "type": "string"}], "path": "/coinmarketcap/index/cmc100/history", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "time_start", "type": "string"}, {"in": "query", "name": "time_end", "type": "string"}, {"in": "query", "name": "count", "type": "integer"}, {"enum": ["5m", "15m", "daily"], "in": "query", "name": "interval", "type": "string"}], "security": ["ApiKeyAuth"]}, "coinmarketcap-cmc20": {"bodyParam": null, "bodyRequired": false, "id": "coinmarketcap-cmc20", "method": "GET", "params": [], "path": "/coinmarketcap/index/cmc20", "pathParams": [], "produces": ["application/json"], "queryParams": [], "security": ["ApiKeyAuth"]}, "coinmarketcap-cmc20-history": {"bodyParam": null, "bodyRequired": false, "id": "coinmarketcap-cmc20-history", "method": "GET", "params": [{"description": "Unix or ISO 8601 start timestamp.", "in": "query", "name": "time_start", "type": "string"}, {"description": "Unix or ISO 8601 inclusive end timestamp.", "in": "query", "name": "time_end", "type": "string"}, {"description": "Number of interval periods to return (default 5 when no time range).", "in": "query", "minimum": 1, "name": "count", "type": "integer"}, {"description": "Data interval.", "enum": ["5m", "15m", "daily"], "in": "query", "name": "interval", "type": "string"}], "path": "/coinmarketcap/index/cmc20/history", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "time_start", "type": "string"}, {"in": "query", "name": "time_end", "type": "string"}, {"in": "query", "name": "count", "type": "integer"}, {"enum": ["5m", "15m", "daily"], "in": "query", "name": "interval", "type": "string"}], "security": ["ApiKeyAuth"]}, "coinmarketcap-exchange-map": {"bodyParam": null, "bodyRequired": false, "id": "coinmarketcap-exchange-map", "method": "GET", "params": [{"description": "Comma-separated listing statuses: active (default), inactive, untracked.", "in": "query", "name": "listing_status", "type": "string"}, {"description": "Comma-separated exchange slugs to resolve.", "in": "query", "name": "slug", "type": "string"}, {"description": "1-based offset of the first item to return.", "in": "query", "minimum": 1, "name": "start", "type": "integer"}, {"description": "Number of rows to return.", "in": "query", "maximum": 5000, "minimum": 1, "name": "limit", "type": "integer"}, {"description": "Sort field (default id).", "enum": ["volume_24h", "id"], "in": "query", "name": "sort", "type": "string"}, {"description": "Comma-separated supplemental fields: first_historical_data,last_historical_data,is_active,status.", "in": "query", "name": "aux", "type": "string"}, {"description": "Only exchanges that list this cryptocurrency id, such as 1.", "in": "query", "name": "crypto_id", "type": "string"}], "path": "/coinmarketcap/exchange/map", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "listing_status", "type": "string"}, {"in": "query", "name": "slug", "type": "string"}, {"in": "query", "name": "start", "type": "integer"}, {"in": "query", "name": "limit", "type": "integer"}, {"enum": ["volume_24h", "id"], "in": "query", "name": "sort", "type": "string"}, {"in": "query", "name": "aux", "type": "string"}, {"in": "query", "name": "crypto_id", "type": "string"}], "security": ["ApiKeyAuth"]}, "coinmarketcap-fear-greed": {"bodyParam": null, "bodyRequired": false, "id": "coinmarketcap-fear-greed", "method": "GET", "params": [], "path": "/coinmarketcap/fear-and-greed", "pathParams": [], "produces": ["application/json"], "queryParams": [], "security": ["ApiKeyAuth"]}, "coinmarketcap-fear-greed-history": {"bodyParam": null, "bodyRequired": false, "id": "coinmarketcap-fear-greed-history", "method": "GET", "params": [{"description": "1-based offset of the first item to return.", "in": "query", "minimum": 1, "name": "start", "type": "integer"}, {"description": "Number of rows to return (default 50).", "in": "query", "maximum": 500, "minimum": 1, "name": "limit", "type": "integer"}], "path": "/coinmarketcap/fear-and-greed/history", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "start", "type": "integer"}, {"in": "query", "name": "limit", "type": "integer"}], "security": ["ApiKeyAuth"]}, "coinmarketcap-global-metrics": {"bodyParam": null, "bodyRequired": false, "id": "coinmarketcap-global-metrics", "method": "GET", "params": [{"description": "Comma-separated fiat or crypto symbols to quote in (up to 120), such as USD,EUR.", "in": "query", "name": "convert", "type": "string", "x-example": "USD"}, {"description": "Same as convert but by CoinMarketCap currency id, such as 2781 for USD.", "in": "query", "name": "convert_id", "type": "string"}], "path": "/coinmarketcap/global-metrics", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "convert", "type": "string"}, {"in": "query", "name": "convert_id", "type": "string"}], "security": ["ApiKeyAuth"]}, "coinmarketcap-info": {"bodyParam": null, "bodyRequired": false, "id": "coinmarketcap-info", "method": "GET", "params": [{"description": "One or more comma-separated CoinMarketCap ids, such as 1,1027.", "in": "query", "name": "id", "type": "string"}, {"description": "Alternatively comma-separated slugs, such as bitcoin,ethereum.", "in": "query", "name": "slug", "type": "string"}, {"description": "Alternatively comma-separated symbols, such as BTC,ETH.", "in": "query", "name": "symbol", "type": "string"}, {"description": "Alternatively a contract address.", "in": "query", "name": "address", "type": "string"}, {"description": "Skip unknown assets instead of failing the whole request.", "in": "query", "name": "skip_invalid", "type": "boolean"}, {"description": "Comma-separated supplemental fields: urls,logo,description,tags,platform,date_added,notice,status.", "in": "query", "name": "aux", "type": "string"}], "path": "/coinmarketcap/cryptocurrency/info", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "id", "type": "string"}, {"in": "query", "name": "slug", "type": "string"}, {"in": "query", "name": "symbol", "type": "string"}, {"in": "query", "name": "address", "type": "string"}, {"in": "query", "name": "skip_invalid", "type": "boolean"}, {"in": "query", "name": "aux", "type": "string"}], "security": ["ApiKeyAuth"]}, "coinmarketcap-listings": {"bodyParam": null, "bodyRequired": false, "id": "coinmarketcap-listings", "method": "GET", "params": [{"description": "1-based offset of the first item to return.", "in": "query", "minimum": 1, "name": "start", "type": "integer"}, {"description": "Number of rows to return (default 100).", "in": "query", "maximum": 5000, "minimum": 1, "name": "limit", "type": "integer"}, {"description": "Minimum USD price.", "in": "query", "name": "price_min", "type": "number"}, {"description": "Maximum USD price.", "in": "query", "name": "price_max", "type": "number"}, {"description": "Minimum market cap.", "in": "query", "name": "market_cap_min", "type": "number"}, {"description": "Maximum market cap.", "in": "query", "name": "market_cap_max", "type": "number"}, {"description": "Minimum 24h USD volume.", "in": "query", "name": "volume_24h_min", "type": "number"}, {"description": "Maximum 24h USD volume.", "in": "query", "name": "volume_24h_max", "type": "number"}, {"description": "Minimum circulating supply.", "in": "query", "name": "circulating_supply_min", "type": "number"}, {"description": "Maximum circulating supply.", "in": "query", "name": "circulating_supply_max", "type": "number"}, {"description": "Minimum 24h percent change.", "in": "query", "name": "percent_change_24h_min", "type": "number"}, {"description": "Maximum 24h percent change.", "in": "query", "name": "percent_change_24h_max", "type": "number"}, {"description": "Comma-separated fiat or crypto symbols to quote in (up to 120), such as USD,EUR.", "in": "query", "name": "convert", "type": "string", "x-example": "USD"}, {"description": "Same as convert but by CoinMarketCap currency id, such as 2781 for USD.", "in": "query", "name": "convert_id", "type": "string"}, {"description": "Sort field (default market_cap).", "enum": ["name", "symbol", "date_added", "market_cap", "market_cap_strict", "price", "circulating_supply", "total_supply", "max_supply", "num_market_pairs", "volume_24h", "percent_change_1h", "percent_change_24h", "percent_change_7d", "market_cap_by_total_supply_strict", "volume_7d", "volume_30d"], "in": "query", "name": "sort", "type": "string"}, {"description": "Sort direction (default desc).", "enum": ["asc", "desc"], "in": "query", "name": "sort_dir", "type": "string"}, {"description": "Asset type filter (default all).", "enum": ["all", "coins", "tokens"], "in": "query", "name": "cryptocurrency_type", "type": "string"}, {"description": "Tag slug filter such as defi (default all).", "in": "query", "name": "tag", "type": "string"}, {"description": "Comma-separated supplemental fields, such as num_market_pairs,cmc_rank,date_added,tags,platform,max_supply,circulating_supply,total_supply,market_cap_by_total_supply,volume_24h_reported,volume_7d,volume_7d_reported,volume_30d,volume_30d_reported,is_market_cap_included_in_calc.", "in": "query", "name": "aux", "type": "string"}], "path": "/coinmarketcap/cryptocurrency/listings", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "start", "type": "integer"}, {"in": "query", "name": "limit", "type": "integer"}, {"in": "query", "name": "price_min", "type": "number"}, {"in": "query", "name": "price_max", "type": "number"}, {"in": "query", "name": "market_cap_min", "type": "number"}, {"in": "query", "name": "market_cap_max", "type": "number"}, {"in": "query", "name": "volume_24h_min", "type": "number"}, {"in": "query", "name": "volume_24h_max", "type": "number"}, {"in": "query", "name": "circulating_supply_min", "type": "number"}, {"in": "query", "name": "circulating_supply_max", "type": "number"}, {"in": "query", "name": "percent_change_24h_min", "type": "number"}, {"in": "query", "name": "percent_change_24h_max", "type": "number"}, {"in": "query", "name": "convert", "type": "string"}, {"in": "query", "name": "convert_id", "type": "string"}, {"enum": ["name", "symbol", "date_added", "market_cap", "market_cap_strict", "price", "circulating_supply", "total_supply", "max_supply", "num_market_pairs", "volume_24h", "percent_change_1h", "percent_change_24h", "percent_change_7d", "market_cap_by_total_supply_strict", "volume_7d", "volume_30d"], "in": "query", "name": "sort", "type": "string"}, {"enum": ["asc", "desc"], "in": "query", "name": "sort_dir", "type": "string"}, {"enum": ["all", "coins", "tokens"], "in": "query", "name": "cryptocurrency_type", "type": "string"}, {"in": "query", "name": "tag", "type": "string"}, {"in": "query", "name": "aux", "type": "string"}], "security": ["ApiKeyAuth"]}, "coinmarketcap-map": {"bodyParam": null, "bodyRequired": false, "id": "coinmarketcap-map", "method": "GET", "params": [{"description": "Comma-separated listing statuses: active (default), inactive, untracked.", "in": "query", "name": "listing_status", "type": "string"}, {"description": "1-based offset of the first item to return.", "in": "query", "minimum": 1, "name": "start", "type": "integer"}, {"description": "Number of rows to return.", "in": "query", "maximum": 5000, "minimum": 1, "name": "limit", "type": "integer"}, {"description": "Sort field (default id).", "enum": ["cmc_rank", "id"], "in": "query", "name": "sort", "type": "string"}, {"description": "Comma-separated symbols to resolve; other filters are ignored when set.", "in": "query", "name": "symbol", "type": "string"}, {"description": "Comma-separated supplemental fields: platform,first_historical_data,last_historical_data,is_active,status.", "in": "query", "name": "aux", "type": "string"}], "path": "/coinmarketcap/cryptocurrency/map", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "listing_status", "type": "string"}, {"in": "query", "name": "start", "type": "integer"}, {"in": "query", "name": "limit", "type": "integer"}, {"enum": ["cmc_rank", "id"], "in": "query", "name": "sort", "type": "string"}, {"in": "query", "name": "symbol", "type": "string"}, {"in": "query", "name": "aux", "type": "string"}], "security": ["ApiKeyAuth"]}, "coinmarketcap-price-conversion": {"bodyParam": null, "bodyRequired": false, "id": "coinmarketcap-price-conversion", "method": "GET", "params": [{"description": "Amount to convert, 0.00000001 to 1000000000000.", "in": "query", "name": "amount", "required": true, "type": "number"}, {"description": "Source currency CoinMarketCap id.", "in": "query", "name": "id", "type": "string"}, {"description": "Alternatively the source currency symbol.", "in": "query", "name": "symbol", "type": "string"}, {"description": "Unix or ISO 8601 timestamp for historical pricing.", "in": "query", "name": "time", "type": "string"}, {"description": "Comma-separated fiat or crypto symbols to quote in (up to 120), such as USD,EUR.", "in": "query", "name": "convert", "type": "string", "x-example": "USD"}, {"description": "Same as convert but by CoinMarketCap currency id, such as 2781 for USD.", "in": "query", "name": "convert_id", "type": "string"}], "path": "/coinmarketcap/tools/price-conversion", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "amount", "required": true, "type": "number"}, {"in": "query", "name": "id", "type": "string"}, {"in": "query", "name": "symbol", "type": "string"}, {"in": "query", "name": "time", "type": "string"}, {"in": "query", "name": "convert", "type": "string"}, {"in": "query", "name": "convert_id", "type": "string"}], "security": ["ApiKeyAuth"]}, "coinmarketcap-quotes": {"bodyParam": null, "bodyRequired": false, "id": "coinmarketcap-quotes", "method": "GET", "params": [{"description": "One or more comma-separated CoinMarketCap ids, such as 1,1027.", "in": "query", "name": "id", "type": "string"}, {"description": "Alternatively comma-separated slugs, such as bitcoin,ethereum.", "in": "query", "name": "slug", "type": "string"}, {"description": "Alternatively comma-separated symbols, such as BTC,ETH.", "in": "query", "name": "symbol", "type": "string"}, {"description": "Comma-separated fiat or crypto symbols to quote in (up to 120), such as USD,EUR.", "in": "query", "name": "convert", "type": "string", "x-example": "USD"}, {"description": "Same as convert but by CoinMarketCap currency id, such as 2781 for USD.", "in": "query", "name": "convert_id", "type": "string"}, {"description": "Comma-separated supplemental fields to include.", "in": "query", "name": "aux", "type": "string"}, {"description": "Skip unknown assets instead of failing the whole request.", "in": "query", "name": "skip_invalid", "type": "boolean"}], "path": "/coinmarketcap/cryptocurrency/quotes", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "id", "type": "string"}, {"in": "query", "name": "slug", "type": "string"}, {"in": "query", "name": "symbol", "type": "string"}, {"in": "query", "name": "convert", "type": "string"}, {"in": "query", "name": "convert_id", "type": "string"}, {"in": "query", "name": "aux", "type": "string"}, {"in": "query", "name": "skip_invalid", "type": "boolean"}], "security": ["ApiKeyAuth"]}, "coinmarketcap-simple-price": {"bodyParam": null, "bodyRequired": false, "id": "coinmarketcap-simple-price", "method": "GET", "params": [{"description": "One or more comma-separated CoinMarketCap ids, such as 1,1027.", "in": "query", "name": "id", "type": "string"}, {"description": "Alternatively comma-separated slugs, such as bitcoin,ethereum.", "in": "query", "name": "slug", "type": "string"}, {"description": "Alternatively comma-separated symbols, such as BTC,ETH.", "in": "query", "name": "symbol", "type": "string"}, {"description": "Comma-separated fiat or crypto symbols to quote in (up to 120), such as USD,EUR.", "in": "query", "name": "convert", "type": "string", "x-example": "USD"}, {"description": "Same as convert but by CoinMarketCap currency id, such as 2781 for USD.", "in": "query", "name": "convert_id", "type": "string"}, {"description": "Include market_cap in each quote.", "in": "query", "name": "include_market_cap", "type": "boolean"}, {"description": "Include volume_24h in each quote.", "in": "query", "name": "include_24h_volume", "type": "boolean"}, {"description": "Include percent_change_24h in each quote.", "in": "query", "name": "include_24h_change", "type": "boolean"}, {"description": "Include last_updated in each quote.", "in": "query", "name": "include_last_updated", "type": "boolean"}, {"description": "Shortcut that enables every include_* field.", "in": "query", "name": "include_all", "type": "boolean"}, {"description": "Round values to this many decimal places (0-18).", "in": "query", "maximum": 18, "minimum": 0, "name": "precision", "type": "integer"}, {"description": "Skip unknown assets instead of failing the whole request.", "in": "query", "name": "skip_invalid", "type": "boolean"}], "path": "/coinmarketcap/simple/price", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "id", "type": "string"}, {"in": "query", "name": "slug", "type": "string"}, {"in": "query", "name": "symbol", "type": "string"}, {"in": "query", "name": "convert", "type": "string"}, {"in": "query", "name": "convert_id", "type": "string"}, {"in": "query", "name": "include_market_cap", "type": "boolean"}, {"in": "query", "name": "include_24h_volume", "type": "boolean"}, {"in": "query", "name": "include_24h_change", "type": "boolean"}, {"in": "query", "name": "include_last_updated", "type": "boolean"}, {"in": "query", "name": "include_all", "type": "boolean"}, {"in": "query", "name": "precision", "type": "integer"}, {"in": "query", "name": "skip_invalid", "type": "boolean"}], "security": ["ApiKeyAuth"]}}
    JSON
    OPERATION_IDS = JSON.parse(<<~'JSON').freeze
      ["coinmarketcap-altcoin-season", "coinmarketcap-altcoin-season-history", "coinmarketcap-categories", "coinmarketcap-category", "coinmarketcap-cmc100", "coinmarketcap-cmc100-history", "coinmarketcap-cmc20", "coinmarketcap-cmc20-history", "coinmarketcap-exchange-map", "coinmarketcap-fear-greed", "coinmarketcap-fear-greed-history", "coinmarketcap-global-metrics", "coinmarketcap-info", "coinmarketcap-listings", "coinmarketcap-map", "coinmarketcap-price-conversion", "coinmarketcap-quotes", "coinmarketcap-simple-price"]
    JSON
    OPERATION_COUNT = OPERATION_IDS.length

    class Client
      attr_reader :base_url

      def initialize(api_key: ENV["CRAWLORA_API_KEY"], base_url: "https://api.crawlora.net/api/v1", timeout: 30, user_agent: "crawlora-coinmarketcap-ruby/0.1.0", transport: nil)
        @api_key = api_key
        @base_url = base_url.to_s.sub(%r{/+$}, "")
        @timeout = Float(timeout)
        @user_agent = user_agent
        @transport = transport
        @closed = false
      end

      def request(operation_id, params = {}, response_type: :auto)
        raise Errors::ClientError, "client is closed" if @closed
        operation_id = operation_id.to_s
        operation = OPERATIONS[operation_id]
        raise Errors::ClientError.new("unknown operation: #{operation_id}", operation_id: operation_id) unless operation
        raise Errors::ClientError.new("Crawlora API key is required", operation_id: operation_id) if @api_key.nil? || @api_key.to_s.empty?
        normalized = params.each_with_object({}) { |(key, value), out| out[key.to_s] = value }
        payload = request_body(operation, normalized)
        url = build_url(operation, normalized)
        uri = URI.parse(url)
        request = operation["method"] == "POST" ? Net::HTTP::Post.new(uri) : Net::HTTP::Get.new(uri)
        unless payload.nil?
          request.body = payload
          request["Content-Type"] = "application/json"
        end
        request["x-api-key"] = @api_key
        request["User-Agent"] = @user_agent
        request["Accept"] = operation["produces"].include?("text/plain") ? "application/json, text/plain" : "application/json"
        begin
          if @transport
            response = if operation["method"] == "POST"
              @transport.call(url, request.to_hash, @timeout, "POST", payload)
            else
              @transport.call(url, request.to_hash, @timeout)
            end
            status = Integer(response.fetch(:status) { response.fetch("status") })
            body = response.fetch(:body) { response.fetch("body", "") }
            headers = response.fetch(:headers) { response.fetch("headers", {}) }
            content_type = headers["content-type"] || headers["Content-Type"]
          else
            http = Net::HTTP.new(uri.host, uri.port)
            http.use_ssl = uri.scheme == "https"
            http.open_timeout = @timeout
            http.read_timeout = @timeout
            response = http.start { |connection| connection.request(request) }
            status = response.code.to_i
            body = response.body
            content_type = response["content-type"]
          end
        rescue Timeout::Error, SocketError, SystemCallError, IOError, EOFError, Net::HTTPBadResponse, Net::ProtocolError, OpenSSL::SSL::SSLError => error
          raise Errors::NetworkError.new("Crawlora request failed: #{error.message}", operation_id: operation_id)
        end
        unless status >= 200 && status < 300
          klass = status >= 500 ? Errors::ServerError : Errors::ClientError
          raise klass.new("Crawlora returned HTTP #{status}", status: status, operation_id: operation_id, body: body)
        end
        parse_response(body, content_type, operation, normalized, response_type)
      end

      def close
        @closed = true
      end

      def closed?
        @closed
      end

      def with
        return self unless block_given?
        yield self
      ensure
        close if block_given?
      end

      def self.operation_count
        OPERATION_COUNT
      end

      def self.operation_ids
        OPERATION_IDS
      end

      def self.operations
        OPERATIONS
      end

            define_method('altcoin_season') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('coinmarketcap-altcoin-season', params, response_type: response_type)
      end
      define_method('altcoin_season_history') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('coinmarketcap-altcoin-season-history', params, response_type: response_type)
      end
      define_method('categories') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('coinmarketcap-categories', params, response_type: response_type)
      end
      define_method('category') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('coinmarketcap-category', params, response_type: response_type)
      end
      define_method('info') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('coinmarketcap-info', params, response_type: response_type)
      end
      define_method('listings') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('coinmarketcap-listings', params, response_type: response_type)
      end
      define_method('map') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('coinmarketcap-map', params, response_type: response_type)
      end
      define_method('quotes') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('coinmarketcap-quotes', params, response_type: response_type)
      end
      define_method('exchange_map') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('coinmarketcap-exchange-map', params, response_type: response_type)
      end
      define_method('fear_greed') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('coinmarketcap-fear-greed', params, response_type: response_type)
      end
      define_method('fear_greed_history') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('coinmarketcap-fear-greed-history', params, response_type: response_type)
      end
      define_method('global_metrics') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('coinmarketcap-global-metrics', params, response_type: response_type)
      end
      define_method('cmc100') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('coinmarketcap-cmc100', params, response_type: response_type)
      end
      define_method('cmc100_history') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('coinmarketcap-cmc100-history', params, response_type: response_type)
      end
      define_method('cmc20') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('coinmarketcap-cmc20', params, response_type: response_type)
      end
      define_method('cmc20_history') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('coinmarketcap-cmc20-history', params, response_type: response_type)
      end
      define_method('simple_price') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('coinmarketcap-simple-price', params, response_type: response_type)
      end
      define_method('price_conversion') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('coinmarketcap-price-conversion', params, response_type: response_type)
      end

      private

      # POST operations take their JSON body under the body parameter name or "body".
      def request_body(operation, params)
        name = operation["bodyParam"]
        return nil if name.nil?
        value = params.key?(name) ? params[name] : params["body"]
        if value.nil?
          raise Errors::ClientError.new("missing request body: #{name}", operation_id: operation["id"]) if operation["bodyRequired"]
          return nil
        end
        value.is_a?(String) ? value : JSON.generate(value)
      end

      def build_url(operation, params)
        known = operation["params"].map { |param| param["name"] }
        known << "body" if operation["bodyParam"]
        unknown = params.keys - known
        raise Errors::ClientError.new("unknown parameters: #{unknown.join(', ')}", operation_id: operation["id"]) unless unknown.empty?
        path = operation["path"].dup
        operation["params"].select { |param| param["in"] == "path" }.each do |param|
          value = params[param["name"]]
          raise Errors::ClientError.new("missing path parameter: #{param['name']}", operation_id: operation["id"]) if value.nil?
          path.sub!("{" + param["name"] + "}", percent_encode(value.to_s))
        end
        pairs = []
        operation["queryParams"].each do |param|
          name = param["name"]
          value = params.key?(name) ? params[name] : param["default"]
          if value.nil?
            raise Errors::ClientError.new("missing query parameter: #{name}", operation_id: operation["id"]) if param["required"]
            next
          end
          enum_values = param["enum"] || (param["items"] && param["items"]["enum"])
          if enum_values && !(value.is_a?(Array) ? value : [value]).all? { |item| enum_values.map(&:to_s).include?(item.to_s) }
            raise Errors::ClientError.new("invalid value for #{name}", operation_id: operation["id"])
          end
          if value.is_a?(Array)
            format = param["collectionFormat"] || "csv"
            if format == "multi"
              value.each { |item| pairs << [name, scalar(item)] }
            else
              separator = {"csv" => ",", "ssv" => " ", "tsv" => "\t", "pipes" => "|"}[format] || ","
              pairs << [name, value.map { |item| scalar(item) }.join(separator)]
            end
          else
            pairs << [name, scalar(value)]
          end
        end
        query = pairs.map { |name, value| "#{percent_encode(name)}=#{percent_encode(value)}" }.join("&")
        @base_url + path + (query.empty? ? "" : "?" + query)
      end

      def scalar(value)
        value == true ? "true" : (value == false ? "false" : value.to_s)
      end

      def percent_encode(value)
        URI::DEFAULT_PARSER.escape(value.to_s, /[^A-Za-z0-9\-._~]/)
      end

      def parse_response(body, content_type, operation, params, response_type)
        type = response_type.to_s
        raise Errors::ClientError.new("response_type must be auto, json, or text", operation_id: operation["id"]) unless %w[auto json text].include?(type)
        format = operation["params"].find { |param| param["name"] == "format" }
        text_formats = format && format["enum"] ? format["enum"].reject { |value| %w[json application/json].include?(value.to_s.downcase) } : []
        raw_format = params["format"] && text_formats.include?(params["format"].to_s)
        json_format = format && format["enum"] && format["enum"].any? { |value| %w[json application/json].include?(value.to_s.downcase) } && %w[json application/json].include?(params["format"].to_s.downcase)
        is_json = json_format || content_type.to_s.downcase.include?("json") || operation["produces"] == ["application/json"]
        return body if type == "text" || raw_format || (type == "auto" && !is_json)
        JSON.parse(body)
      rescue JSON::ParserError => error
        raise Errors::Error.new("invalid JSON response from Crawlora: #{error.message}", operation_id: operation["id"], body: body)
      end

      public
    end
  end
end
