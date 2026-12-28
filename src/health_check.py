def is_healthy(latency_ms: float, max_latency_ms: float = 500.0) -> bool:
    """Return True when latency is non-negative and within threshold."""
    if latency_ms < 0 or max_latency_ms <= 0:
        raise ValueError("latency_ms must be >= 0 and max_latency_ms > 0")
    return latency_ms <= max_latency_ms
