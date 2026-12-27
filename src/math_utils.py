def safe_divide(a: float, b: float) -> float:
    if b == 0:
        raise ValueError('divisor must be non-zero')
    return a / b
