"""Growth at a constant yearly rate."""

from math import inf, log


def cagr(start, end, years):
    """Compound annual growth rate, as a fraction."""
    if start <= 0 or end <= 0 or years <= 0:
        raise ValueError("start, end and years must be positive")
    return (end / start) ** (1 / years) - 1


def doubling_time(rate):
    """Years until a quantity growing at this rate has doubled."""
    return log(2) / log(1 + rate) if rate > 0 else inf


def crossover(a, rate_a, b, rate_b):
    """Years until a (now smaller) catches b. Infinite if a does not grow faster."""
    if a <= 0 or b <= 0:
        raise ValueError("a and b must be positive")
    if a >= b:
        return 0.0
    gain = log(1 + rate_a) - log(1 + rate_b)
    return log(b / a) / gain if gain > 0 else inf
