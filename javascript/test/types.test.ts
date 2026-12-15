import { CoinMarketCapClient } from "../src/index.js";

const client = new CoinMarketCapClient({ apiKey: "test-key" });
void client.category({"id": "sample"});
void client.request("coinmarketcap-category", {"id": "sample"});
const streamResponse: Promise<Response> = client.request("coinmarketcap-category", {"id": "sample"}, { responseType: "stream" });
const operationStream: Promise<Response> = client.operation("coinmarketcap-category", {"id": "sample"}, { responseType: "stream" });
const directStream: Promise<Response> = client.category({"id": "sample"}, { responseType: "stream" });
void streamResponse; void operationStream; void directStream;
void client.request("coinmarketcap-category", {"id": "sample", "start": 1, "limit": 1, "convert": "sample", "convert_id": "sample"}, { responseType: "text" });
const rawText: Promise<string> = client.request("coinmarketcap-category", {"id": "sample"}, { responseType: "text" });
void rawText;


void client.altcoinSeason();
void client.request("coinmarketcap-altcoin-season");
// @ts-expect-error The selected operation requires its documented params.
void client.category();
