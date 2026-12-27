"""Portfolio sample: price a bill with one company's rates. Demo data only."""
from decimal import Decimal

RATES = {
    "Company A": {"chair": Decimal("4500.00"), "desk": Decimal("9800.00")},
    "Company B": {"chair": Decimal("4650.00"), "desk": Decimal("9600.00")},
}


def bill_total(company: str, items: dict[str, int]) -> Decimal:
    rates = RATES[company]
    missing = sorted(set(items) - set(rates))
    if missing:
        raise ValueError(f"No {company} rate for: {', '.join(missing)}")
    if any(qty <= 0 for qty in items.values()):
        raise ValueError("Quantities must be greater than zero")
    return sum((rates[name] * qty for name, qty in items.items()), Decimal("0"))


if __name__ == "__main__":
    order = {"chair": 10, "desk": 2}
    assert bill_total("Company A", order) == Decimal("64600.00")
    assert bill_total("Company B", order) == Decimal("65700.00")
    print("All checks passed")
