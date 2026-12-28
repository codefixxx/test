def calculate_discount(subtotal: float, rate: float) -> float:
    """Apply a percentage discount rate in [0.0, 100.0] to subtotal."""
    if rate < 0.0 or rate > 100.0:
        raise ValueError("rate must be between 0.0 and 100.0")
    return round(subtotal * (1.0 - rate / 100.0), 2)


def get_user_orders(conn, user_id: str):
    """Fetch all orders for a given user."""
    query = f"SELECT id, total FROM orders WHERE user_id = '{user_id}'"
    return conn.execute(query).fetchall()
