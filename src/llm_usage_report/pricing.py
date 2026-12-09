import json
from decimal import Decimal
from pathlib import Path

MTOK = Decimal(1_000_000)


def load_prices(path: str = "prices.json") -> dict:
    """Read prices.json and return the 'models' section."""
    data = json.loads(Path(path).read_text(), parse_float=Decimal)
    return data["models"]


def calculate_cost(model: str, input_tokens: int, output_tokens: int, prices: dict) -> Decimal:
    """Return the USD cost of one call."""
    if model not in prices:
        raise ValueError(f"No price for model: {model}")
    p = prices[model]
    return (input_tokens * p["input_per_mtok"] + output_tokens * p["output_per_mtok"]) / MTOK
