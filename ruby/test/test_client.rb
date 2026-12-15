require "json"
require "minitest/autorun"
require "crawlora/coinmarketcap"

class PlatformClientTest < Minitest::Test
  def test_operation_allowlist_and_mocked_request
    calls = []
    transport = lambda do |url, headers, timeout|
      calls << [url, headers, timeout]
      { status: 200, headers: { "content-type" => "application/json" }, body: '{"ok":true}' }
    end
    client = Crawlora::Coinmarketcap::Client.new(
      api_key: "test-key",
      base_url: "https://api.example.test/api/v1",
      transport: transport
    )

    result = client.request("coinmarketcap-categories", JSON.parse("{\"start\": 1, \"limit\": 10}"))
    assert_equal({ "ok" => true }, result)
    assert_equal 1, calls.length
    assert calls.first[0].start_with?("https://api.example.test/api/v1/coinmarketcap/cryptocurrency/categories"), calls.first[0]
    assert_equal ["test-key"], calls.first[1]["x-api-key"]
    assert_equal 18, Crawlora::Coinmarketcap::Client.operation_count
    default_client = Crawlora::Coinmarketcap::Client.new(api_key: "test-key", transport: transport)
    assert_equal "https://api.crawlora.net/api/v1", default_client.base_url
    assert_raises(Crawlora::Coinmarketcap::Errors::ClientError) do
      client.request("unlisted-operation")
    end
  ensure
    client&.close
    default_client&.close
  end
end
