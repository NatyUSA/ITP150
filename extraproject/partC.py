"""Rank Colombia's 2025 export destinations for its five leading HS6 products."""

import json
from pathlib import Path

import requests


PROJECT_FOLDER = Path(__file__).parent
API_URL = "https://comtradeapi.un.org/public/v1/preview/C/A/HS"
MAX_RECORDS = 500


def load_trade_rows(products):
    query = {
        "reporterCode": 170,
        "period": 2025,
        "flowCode": "X",
        "cmdCode": ",".join(product["code"] for product in products),
        "partner2Code": 0,
        "motCode": 0,
        "customsCode": "C00",
        "maxRecords": MAX_RECORDS,
        "includeDesc": "true",
    }
    # Omitting partnerCode returns World and the individual destinations.
    response = requests.get(API_URL, params=query, timeout=30)
    response.raise_for_status()
    payload = response.json()
    rows = payload.get("data") or []
    if not rows or len(rows) >= MAX_RECORDS:
        raise ValueError("UN Comtrade returned an empty or potentially truncated result.")
    return rows, response.url


def rank_destinations(products, rows):
    rankings = []
    for product in products:
        code = product["code"]
        product_rows = [row for row in rows if row["cmdCode"] == code]
        world_rows = [row for row in product_rows if row["partnerCode"] == 0]
        if len(world_rows) != 1 or not world_rows[0]["primaryValue"]:
            raise ValueError(f"Expected one positive World total for HS {code}.")

        # In this extract, non-geographic entries use codes such as W00, X2 and S19.
        destinations = []
        for row in product_rows:
            iso = (row["partnerISO"] or "").strip()
            if row["partnerCode"] != 0 and len(iso) == 3 and iso.isascii() and iso.isalpha():
                destinations.append(row)

        partner_codes = {row["partnerCode"] for row in destinations}
        if len(destinations) < 5 or len(destinations) != len(partner_codes):
            raise ValueError(f"Expected at least five distinct destinations for HS {code}.")

        top_five = sorted(destinations, key=lambda row: row["primaryValue"], reverse=True)[:5]
        rankings.append({
            "code": code,
            "description": product["description"],
            "world_value_usd": world_rows[0]["primaryValue"],
            "destinations": [
                {
                    "partner": row["partnerDesc"],
                    "partner_iso": row["partnerISO"],
                    "export_value_usd": row["primaryValue"],
                }
                for row in top_five
            ],
        })
    return rankings


def main():
    with (PROJECT_FOLDER / "results_2025.json").open(encoding="utf-8") as file:
        products = json.load(file)["products"]

    rows, source_url = load_trade_rows(products)
    rankings = rank_destinations(products, rows)
    output = PROJECT_FOLDER / "destinations_2025.json"
    output.write_text(
        json.dumps({"source_url": source_url, "products": rankings}, ensure_ascii=False, indent=2) + "\n",
        encoding="utf-8",
    )

    for product in rankings:
        print(f"\n{product['code']} · {product['description']}")
        for rank, destination in enumerate(product["destinations"], start=1):
            value = destination["export_value_usd"]
            share = 100 * value / product["world_value_usd"]
            print(f"{rank}. {destination['partner']} — US${value:,.2f} ({share:.2f}%)")


if __name__ == "__main__":
    main()
