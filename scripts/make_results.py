"""Recompute results/ (consistency checks, reference values for R and Kotlin) and the page data.

    python scripts/make_results.py
"""

import csv
import json
import re
from pathlib import Path

import youthtrends as ys

ROOT = Path(__file__).resolve().parents[1]
C = ys.load_claims()


def v(key):
    return ys.value(C, key)


def checks():
    """Rows: check, worked out, reported, unit, reading."""
    n1, n2 = v("genz_india") / v("genz_india_share"), v("mill_india") / v("mill_india_share")
    low = ys.cagr(C["eretail_2025"]["high"], C["eretail_2030"]["low"], 5)
    high = ys.cagr(C["eretail_2025"]["low"], C["eretail_2030"]["high"], 5)
    total = (v("agent_pr_count") / 0.40) / (v("agent_pr_count") / 6 / 0.17)
    return [
        ("India's population, from Gen Z and from Millennials", f"{100 * n1:.0f}",
         f"{100 * n2:.0f}", "million people", "agrees"),
        ("Yearly growth of e-retail, 2025 to 2030", f"{100 * low:.1f} to {100 * high:.1f}",
         "20", "% (reported: more than 20)", "agrees"),
        ("Agent-started pull requests, share in September over March", f"{0.40 / 0.17:.1f}", "",
         "times", "the number rose 6 times, the share much less"),
        ("All pull requests, September over March", f"{total:.1f}", "", "times, at most",
         "derived"),
        ("Top brands that act on Gen Z", f"{v('brands_act') / 100 * C['brands_act']['n']:.1f}", "",
         "of 30 brands", "not a whole number, so 30 cannot be the number of answers"),
    ]


def reference():
    """Rows: function, arguments separated by spaces, value."""
    rows = []

    def add(name, args, result):
        rows.append((name, " ".join(repr(float(x)) for x in args), repr(float(result))))

    add("cagr", (65.5, 175, 5), ys.cagr(65.5, 175, 5))
    add("doubling_time", (0.2,), ys.doubling_time(0.2))
    add("crossover", (32, 0.46, 38.3, 0.37), ys.crossover(32, 0.46, 38.3, 0.37))
    add("crossover", (5, 0.1, 4, 0.2), ys.crossover(5, 0.1, 4, 0.2))
    add("wilson_low", (0.65, 121), ys.wilson(0.65, 121)[0])
    add("wilson_low", (0.74, 1250), ys.wilson(0.74, 1250)[0])
    add("wilson_low", (0, 50), ys.wilson(0, 50)[0])
    add("wilson_low", (1, 50), ys.wilson(1, 50)[0])
    add("wilson_high", (0.65, 121), ys.wilson(0.65, 121)[1])
    add("wilson_high", (0.74, 1250), ys.wilson(0.74, 1250)[1])
    add("wilson_high", (0, 50), ys.wilson(0, 50)[1])
    add("wilson_high", (1, 50), ys.wilson(1, 50)[1])
    add("difference_low", (0.34, 14384, 0.3, 8211), ys.difference(0.34, 14384, 0.3, 8211)[0])
    add("difference_low", (0.6, 40, 0.5, 30), ys.difference(0.6, 40, 0.5, 30)[0])
    add("difference_high", (0.34, 14384, 0.3, 8211), ys.difference(0.34, 14384, 0.3, 8211)[1])
    add("difference_high", (0.6, 40, 0.5, 30), ys.difference(0.6, 40, 0.5, 30)[1])
    return rows


def write(name, header, rows):
    path = ROOT / "results" / name
    with open(path, "w", encoding="utf-8", newline="") as handle:
        out = csv.writer(handle, lineterminator="\n")
        out.writerow(header)
        out.writerows(rows)
    print(f"{path.relative_to(ROOT)}: {len(rows)} rows")


def embed():
    """Put the claims into docs/index.html, which must work as a single file."""
    keep = ("id", "topic", "region", "group", "metric", "value", "low", "high", "unit", "period",
            "n", "source", "check", "check_url", "note")
    data = [{k: r[k] for k in keep if r[k] not in ("", None)} for r in C.values()]
    text = ",\n".join(json.dumps(d, ensure_ascii=False) for d in data).replace("</", "<\\/")
    path = ROOT / "docs" / "index.html"
    page = path.read_text(encoding="utf-8")
    page, found = re.subn(r"/\*claims\*/.*?/\*end\*/", lambda _: f"/*claims*/[{text}]/*end*/", page,
                          count=1, flags=re.S)
    if not found:
        raise SystemExit("docs/index.html has no place for the claims")
    path.write_text(page, encoding="utf-8")
    print(f"docs/index.html: {len(data)} claims")


if __name__ == "__main__":
    write("checks.csv", ("check", "worked_out", "reported", "unit", "reading"), checks())
    write("reference.csv", ("function", "arguments", "value"), reference())
    embed()
