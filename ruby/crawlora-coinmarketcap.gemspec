require_relative "lib/crawlora/coinmarketcap/version"

Gem::Specification.new do |spec|
  spec.name = "crawlora-coinmarketcap"
  spec.version = Crawlora::Coinmarketcap::VERSION
  spec.summary = "CoinMarketCap API client for Crawlora (18 endpoints)"
  spec.description = "Ruby client for Crawlora's hosted CoinMarketCap API. Access cryptocurrency listings and quotes, asset categories, global metrics, and market indices. Requires a Crawlora API key."
  spec.authors = ["Crawlora"]
  spec.license = "MIT"
  spec.required_ruby_version = ">= 2.6"
  spec.files = Dir["lib/**/*.rb", "README.md", "CHANGELOG.md", "LICENSE"]
  spec.require_paths = ["lib"]
  spec.homepage = "https://crawlora.net/?utm_source=rubygems&utm_medium=referral&utm_campaign=platform-clients&utm_content=coinmarketcap-ruby-homepage"
  spec.metadata = { "source_code_uri" => "https://github.com/Crawlora-org/crawlora-coinmarketcap", "documentation_uri" => "https://github.com/Crawlora-org/crawlora-coinmarketcap/blob/main/ruby/README.md", "rubygems_mfa_required" => "true" }

end
