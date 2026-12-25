"""Uncertainty of a percentage from a sample."""

from math import ceil, sqrt
from statistics import NormalDist


def _z(level):
    if not 0 < level < 1:
        raise ValueError("level must be between 0 and 1")
    return NormalDist().inv_cdf(0.5 + level / 2)


def wilson(p, n, level=0.95, design_effect=1.0):
    """Wilson score interval for a share p seen in n answers.

    The design effect (at least 1) says how many times larger the variance is than in a simple
    random sample. It lowers the effective sample size to n / design_effect.
    """
    if not 0 <= p <= 1 or n <= 0 or design_effect < 1:
        raise ValueError("need 0 <= p <= 1, n > 0 and design_effect >= 1")
    z, m = _z(level), n / design_effect
    centre = (p + z * z / (2 * m)) / (1 + z * z / m)
    half = z * sqrt(p * (1 - p) / m + z * z / (4 * m * m)) / (1 + z * z / m)
    return max(0.0, min(p, centre - half)), min(1.0, max(p, centre + half))


def sample_size(margin, p=0.5, level=0.95, design_effect=1.0):
    """Answers needed for a margin of error of +/- margin (normal approximation)."""
    if not 0 < margin < 1:
        raise ValueError("margin must be between 0 and 1")
    return ceil(design_effect * _z(level) ** 2 * p * (1 - p) / margin**2 - 1e-9)


def difference(p1, n1, p2, n2, level=0.95):
    """Newcombe interval for p1 - p2, two shares from separate samples."""
    low1, high1 = wilson(p1, n1, level)
    low2, high2 = wilson(p2, n2, level)
    d = p1 - p2
    return d - sqrt((p1 - low1) ** 2 + (high2 - p2) ** 2), d + sqrt(
        (high1 - p1) ** 2 + (p2 - low2) ** 2)
