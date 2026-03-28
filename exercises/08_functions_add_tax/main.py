def add_tax(price: float, tax_rate: float) -> float:
    return round(price * (1 + tax_rate), 1)
