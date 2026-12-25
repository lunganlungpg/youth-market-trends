"""Draw all figures: python scripts/make_figures.py. Output: figures/*.svg, *.png."""

from pathlib import Path

import matplotlib as mpl

mpl.use("Agg")
import matplotlib.pyplot as plt

import youthtrends as ys

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "figures"
BLUE, ORANGE = "#257de0", "#e0601f"
INK, MUTED, GREY = "#191919", "#666666", "#a3a3a3"
mpl.rcParams.update({
    "font.family": "DejaVu Sans", "font.size": 9, "axes.titlesize": 9.5, "axes.titleweight": "bold",
    "axes.titlelocation": "left", "axes.edgecolor": "#c2c2c2", "axes.labelcolor": INK,
    "text.color": INK, "xtick.color": MUTED, "ytick.color": MUTED, "axes.spines.top": False,
    "axes.spines.right": False, "axes.grid": True, "grid.color": "#e7e7e7", "grid.linewidth": 0.7,
    "axes.axisbelow": True, "legend.frameon": False, "legend.fontsize": 8.5, "lines.linewidth": 2,
    "svg.hashsalt": "youth", "figure.constrained_layout.use": True, "savefig.facecolor": "white"})
C = ys.load_claims()
SKIP = ()


def save(fig, name):
    fig.savefig(OUT / f"{name}.svg", metadata={"Date": None})
    fig.savefig(OUT / f"{name}.png", dpi=300)
    plt.close(fig)
    print(name)


def margins():
    """Shares of people with a known number of answers, with 95% intervals."""
    keys = [k for k, r in C.items() if r["unit"] == "%" and r["n"] and k not in SKIP]
    keys.sort(key=lambda k: (C[k]["n"], C[k]["value"]))
    fig, ax = plt.subplots(figsize=(7.6, 0.9 + 0.3 * len(keys)))
    for i, k in enumerate(keys):
        p, n = C[k]["value"] / 100, C[k]["n"]
        lo, hi = ys.wilson(p, n)
        color = ORANGE if n < 500 else BLUE
        ax.plot([100 * lo, 100 * hi], [i, i], color=color, lw=2.5, solid_capstyle="round")
        ax.plot(100 * p, i, "o", color=color, ms=6, mec="white", mew=1)
        ax.text(103, i, f"{n:,.0f}", va="center", ha="right", fontsize=8, color=MUTED)
    names = [f"{C[k]['metric']} ({C[k]['region']}, {C[k]['group'].split(',')[0]})" for k in keys]
    ax.set_yticks(range(len(keys)), names, color=INK, fontsize=8)
    ax.text(103, len(keys) - 0.4, "answers", ha="right", fontsize=8, color=MUTED)
    ax.set(xlim=(0, 104), ylim=(-0.6, len(keys)), xlabel="Share (%), with 95% interval")
    ax.grid(axis="y", visible=False)
    save(fig, "margins")


def growth_paths():
    fig, (a, b) = plt.subplots(1, 2, figsize=(7.6, 3.4))
    years = [2025 + i / 20 for i in range(101)]
    lo = ys.cagr(65, 170, 5)
    hi = ys.cagr(66, 180, 5)
    a.fill_between(years, [65 * (1 + lo) ** (t - 2025) for t in years],
                   [66 * (1 + hi) ** (t - 2025) for t in years], color=BLUE, alpha=0.3, lw=0)
    a.plot(years, [65.5 * (1 + ys.cagr(65.5, 175, 5)) ** (t - 2025) for t in years], color=BLUE)
    a.text(2025.15, 80, "65–66", fontsize=8.5)
    a.text(2029.05, 183, "170–180", fontsize=8.5)
    a.set(title="(a) E-retail in India", xlabel="Year", ylabel="Sales (US$ billion)",
          ylim=(0, 200), xticks=range(2025, 2031))
    india, us, add_i, add_u = 32.0, 38.3, 10.08, 10.30
    t = [i / 20 for i in range(81)]
    x = [2026 + s for s in t]
    gi, gu = india / (india - add_i) - 1, us / (us - add_u) - 1
    b.plot(x, [india * (1 + gi) ** s for s in t], color=ORANGE, label="India")
    b.plot(x, [us * (1 + gu) ** s for s in t], color=BLUE, label="United States")
    b.plot(x, [india + add_i * s for s in t], color=ORANGE, ls=(0, (4, 2)))
    b.plot(x, [us + add_u * s for s in t], color=BLUE, ls=(0, (4, 2)))
    years_to = ys.crossover(india, gi, us, gu)
    level = india * (1 + gi) ** years_to
    b.plot(2026 + years_to, level, "o", color=INK, ms=6, mec="white", mew=1)
    b.annotate("India catches up", (2026 + years_to, level), (2026.35, 122), fontsize=8.5,
               arrowprops={"arrowstyle": "-", "color": GREY})
    b.text(2030, 42, "same number\nadded each year", fontsize=8, color=MUTED, ha="right")
    b.text(2028.95, 140, "same %\ngrowth", fontsize=8, color=MUTED, ha="right")
    b.set(title="(b) GitHub accounts", xlabel="Year (September)", ylabel="Accounts (million)",
          ylim=(0, 160), xticks=range(2026, 2031))
    b.legend(loc="lower left")
    save(fig, "growth_paths")


if __name__ == "__main__":
    margins()
    growth_paths()
