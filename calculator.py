import json
import argparse


def load_markets(path: str):
    with open(path) as f:
        data = json.load(f)
    return data if isinstance(data, list) else [data]


def calculate(market: dict) -> dict:
    tam = market["total_addressable_population"] * market["avg_revenue_per_unit"]
    sam = tam * market["serviceable_fraction"]
    som = sam * market["obtainable_fraction"]
    return {
        "market": market["name"],
        "TAM": round(tam),
        "SAM": round(sam),
        "SOM": round(som),
    }


def fmt(value: int) -> str:
    if value >= 1_000_000_000:
        return f"${value / 1_000_000_000:.1f}B"
    if value >= 1_000_000:
        return f"${value / 1_000_000:.1f}M"
    return f"${value:,}"


def print_results(r: dict) -> None:
    print(f"\n  {r['market']}")
    print(f"    TAM  {fmt(r['TAM'])}")
    print(f"    SAM  {fmt(r['SAM'])}")
    print(f"    SOM  {fmt(r['SOM'])}")


def main():
    parser = argparse.ArgumentParser(description="TAM / SAM / SOM calculator")
    parser.add_argument("--market", default="data/markets.json")
    parser.add_argument("--csv", action="store_true", help="Output as CSV")
    args = parser.parse_args()

    markets = load_markets(args.market)

    if args.csv:
        print("market,TAM,SAM,SOM")
        for m in markets:
            r = calculate(m)
            print(f"{r['market']},{r['TAM']},{r['SAM']},{r['SOM']}")
    else:
        print("\n=== Market Sizing Results ===")
        for m in markets:
            print_results(calculate(m))
        print()


if __name__ == "__main__":
    main()
