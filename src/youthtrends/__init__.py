"""Youth market trends: checks and simple mathematics for published figures."""

from .claims import load_claims, value
from .growth import cagr, crossover, doubling_time
from .proportions import difference, sample_size, wilson

__all__ = [
    "cagr", "crossover", "difference", "doubling_time", "load_claims", "sample_size", "value",
    "wilson",
]
__version__ = "0.1.0"
