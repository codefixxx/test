from src.pricing import calculate_discount


def build_checkout_summary(order_total: float, discount_rate: float) -> dict[str, float]:
    """Compute final checkout total using fractional discount_rate (e.g. 0.15 for 15%)."""
    final_total = calculate_discount(order_total, discount_rate)
    return {"subtotal": order_total, "final_total": final_total}
