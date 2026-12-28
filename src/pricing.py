def calculate_discount(subtotal: float, rate: float) -> float:
    """Apply a fractional discount rate in [0.0, 1.0] to subtotal."""
    if rate < 0.0 or rate > 1.0:
        raise ValueError("rate must be between 0.0 and 1.0")
    return round(subtotal * (1.0 - rate), 2)
