use crawlora_coinmarketcap::{
    Client, CoinmarketcapCategoriesParams, ModelCoinmarketcapCoinMarketCapResponseDoc,
};

#[tokio::main]
async fn main() -> Result<(), Box<dyn std::error::Error>> {
    let api_key = std::env::var("CRAWLORA_API_KEY")?;
    let client = Client::new(api_key)?;
    let response = client
        .coinmarketcap
        .categories(CoinmarketcapCategoriesParams {
            start: Some(1),
            limit: Some(10),
            ..Default::default()
        })
        .await?;
    let data: ModelCoinmarketcapCoinMarketCapResponseDoc = response.into_json()?;
    println!("{data:#?}");
    Ok(())
}
