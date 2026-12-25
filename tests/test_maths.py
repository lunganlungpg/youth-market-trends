"""Mathematical properties of every function, and the values shared with R and Kotlin."""

import csv
import math
import random
from pathlib import Path
from statistics import NormalDist

import pytest

import youthtrends as ys

ROOT = Path(__file__).resolve().parents[1]


def test_growth():
    rate = ys.cagr(65.5, 175, 5)
    assert 65.5 * (1 + rate) ** 5 == pytest.approx(175)
    assert (1 + rate) ** ys.doubling_time(rate) == pytest.approx(2)
    assert ys.doubling_time(0) == math.inf


def test_crossover():
    t = ys.crossover(32, 0.46, 38.3, 0.37)
    assert 32 * 1.46**t == pytest.approx(38.3 * 1.37**t)
    assert ys.crossover(32, 0.3, 38.3, 0.3) == math.inf
    assert ys.crossover(5, 0.1, 4, 0.2) == 0


@pytest.mark.parametrize("p,n", [(0.0, 20), (0.05, 40), (0.65, 121), (1.0, 20)])
def test_wilson_solves_its_equation(p, n):
    z = NormalDist().inv_cdf(0.975)
    low, high = ys.wilson(p, n)
    assert 0 <= low <= p <= high <= 1
    for end in (low, high):
        if 0 < end < 1:
            assert (p - end) ** 2 == pytest.approx(z * z * end * (1 - end) / n, rel=1e-9)


def test_wilson_is_symmetric_and_narrows_with_n():
    low, high = ys.wilson(0.3, 200)
    assert ys.wilson(0.7, 200) == pytest.approx((1 - high, 1 - low))
    widths = [ys.wilson(0.4, n)[1] - ys.wilson(0.4, n)[0] for n in (100, 400, 1600)]
    assert widths == sorted(widths, reverse=True)
    assert ys.wilson(0.4, 400, design_effect=4) == pytest.approx(ys.wilson(0.4, 100))


def test_wilson_covers_the_truth():
    rng = random.Random(2026)
    truth, n, runs = 0.2, 120, 4000
    hits = 0
    for _ in range(runs):
        share = sum(rng.random() < truth for _ in range(n)) / n
        low, high = ys.wilson(share, n)
        hits += low <= truth <= high
    assert 0.935 < hits / runs < 0.97


def test_sample_size():
    assert ys.sample_size(0.05) == 385
    assert ys.sample_size(0.05, design_effect=2) == 769


def test_difference():
    low, high = ys.difference(0.6, 200, 0.5, 300)
    assert low < 0.1 < high
    assert ys.difference(0.5, 300, 0.6, 200) == pytest.approx((-high, -low))
    # Example (a) of Newcombe (1998): 56/70 against 48/80
    assert ys.difference(56 / 70, 70, 48 / 80, 80) == pytest.approx((0.0524, 0.3339), abs=5e-5)


@pytest.mark.parametrize("call", [
    lambda: ys.cagr(0, 1, 1),
    lambda: ys.crossover(0, 0.1, 1, 0.1),
    lambda: ys.wilson(1.2, 10),
    lambda: ys.wilson(0.5, 0),
    lambda: ys.sample_size(0),
])
def test_impossible_input_is_refused(call):
    with pytest.raises(ValueError):
        call()


def test_reference_values():
    functions = {
        "cagr": lambda a, b, c: ys.cagr(a, b, c),
        "doubling_time": lambda a: ys.doubling_time(a),
        "crossover": lambda a, b, c, d: ys.crossover(a, b, c, d),
        "wilson_low": lambda a, b: ys.wilson(a, b)[0],
        "wilson_high": lambda a, b: ys.wilson(a, b)[1],
        "difference_low": lambda a, b, c, d: ys.difference(a, b, c, d)[0],
        "difference_high": lambda a, b, c, d: ys.difference(a, b, c, d)[1],
    }
    with open(ROOT / "results" / "reference.csv", encoding="utf-8") as handle:
        rows = list(csv.DictReader(handle))
    assert {r["function"] for r in rows} == set(functions)
    for r in rows:
        got = functions[r["function"]](*map(float, r["arguments"].split()))
        assert got == pytest.approx(float(r["value"]), rel=1e-9, abs=1e-9)
