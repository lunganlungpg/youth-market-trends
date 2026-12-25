# Youth market trends 2026–2027

[![tests](https://github.com/lunganlungpg/youth-market-trends/actions/workflows/tests.yml/badge.svg)](https://github.com/lunganlungpg/youth-market-trends/actions/workflows/tests.yml)

How Gen Z and Millennials shop, search and build software in 2026–2027, in India and the world, and which of the published numbers hold up.

![Left: e-retail in India to 2030. Right: with equal percentage growth India passes the US in GitHub accounts in 2029, with equal numbers added it never does](figures/growth_paths.svg)

*Will India have more GitHub accounts than the US? With last year's percentages yes, in 2029. With last year's numbers never. A forecast depends on which of the two is assumed.*

## In short

| figure | check |
| --- | --- |
| Gen Z are 40–45% of online shoppers in India | confirmed |
| Online retail in India: US$65–66 billion in 2025, US$170–180 billion expected in 2030 | confirmed |
| AI agents start more than 40% of pull requests on GitHub | confirmed |
| 89% of US Gen Z prefer Google overall, from only about 121 answers | not checked |
| 95% of ChatGPT users also use Google | not checked |

Of the 23 figures in [`data/claims.csv`](data/claims.csv), 6 were confirmed, 3 were corrected and 14 were not checked.

## Read

- **[Text](docs/survey.md)**: the full text with 29 sources
- **[Methods](docs/methods.md)**: the mathematics, step by step
- **[Corrections](docs/corrections.md)**: what was changed and why
- **[Interactive page](docs/index.html)**: search the figures and try the two calculators (download the file and open it in a browser)

## Use the code

Python 3.11 or later, no other packages needed.

```bash
git clone https://github.com/lunganlungpg/youth-market-trends.git
cd youth-market-trends
pip install -e .
```

```python
import youthtrends as ys

rate = ys.cagr(65.5, 175, 5)
print(f"e-retail in India must grow {rate:.1%} a year, doubling every {ys.doubling_time(rate):.1f} years")

print(f"India catches up after {ys.crossover(32.0, 0.46, 38.3, 0.37):.1f} years")

low, high = ys.wilson(0.65, 121)
print(f"65% of 121 answers: {low:.0%} to {high:.0%}")
```

```text
e-retail in India must grow 21.7% a year, doubling every 3.5 years
India catches up after 2.8 years
65% of 121 answers: 56% to 73%
```

| file | contents |
| --- | --- |
| [`growth.py`](src/youthtrends/growth.py) | yearly growth, doubling time, catching up |
| [`proportions.py`](src/youthtrends/proportions.py) | intervals, sample size, difference of two groups |
| [`claims.py`](src/youthtrends/claims.py) | reads the table of figures |

The same functions exist in [R](R/functions.R) and [Kotlin](kotlin/src/main/kotlin/youthtrends). All are tested against [the same values](results/reference.csv).

```mermaid
flowchart LR
    T[Text] --> C[data/claims.csv]
    C --> P[Python package]
    P --> K[results/checks.csv]
    P --> F[figures]
    P --> W[docs/index.html]
    P --> V[results/reference.csv]
    V --> R[R]
    V --> J[Kotlin]
```

## Reproduce

```bash
pip install -r requirements.txt && pip install -e ".[dev]"
python scripts/make_results.py    # results and page data
python scripts/make_figures.py
pytest
Rscript R/check.R                 # base R only
cd kotlin && ./gradlew test run   # Java 17 or later
```

To add a figure, add a line to `data/claims.csv` and run the first two scripts again.

## Good to know

This is a desk survey: nobody was interviewed for it. Many figures come from companies with something to sell, and 14 key figures were not checked.

## Citation and licence

Cite with [`CITATION.cff`](CITATION.cff). Released under the [MIT licence](LICENSE). The figures quoted belong to the sources named next to them.
