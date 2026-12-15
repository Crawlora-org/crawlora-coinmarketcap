import { CoinMarketCapClient } from "../javascript/src/index.js";

const apiKey = process.env.CRAWLORA_API_KEY;
if (!apiKey) throw new Error("Set CRAWLORA_API_KEY before running this example.");
const client = new CoinMarketCapClient({ apiKey });

  const categories = await client.categories({ start: 1, limit: 10 });
  console.log("categories", categories);
  const altcoinSeason = await client.altcoinSeason({  });
  console.log("altcoinSeason", altcoinSeason);
