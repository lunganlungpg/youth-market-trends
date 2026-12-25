# Methods

How the numbers were tested, with the assumptions behind each formula. The code is in [`src/youthtrends`](../src/youthtrends). The interactive page uses the same formulas.

1. [How fast must it grow?](#1-how-fast-must-it-grow)
2. [Who catches up?](#2-who-catches-up)
3. [Number or share?](#3-number-or-share)
4. [How sure is a percentage?](#4-how-sure-is-a-percentage)
5. [Limits](#5-limits)

## 1. How fast must it grow?

A quantity that goes from $`x_0`$ to $`x_1`$ in $`t`$ years has grown by

```math
r = \left( \frac{x_1}{x_0} \right)^{1/t} - 1
```

a year, and at that rate it doubles in $`\ln 2 / \ln(1+r)`$ years. E-retail in India would have to grow by 20.8% to 22.6% a year to get from US$65–66 billion to US$170–180 billion in five years. That fits the "more than 20%" in the report.

## 2. Who catches up?

If $`a < b`$ grow at rates $`r_a > r_b`$, then $`a`$ catches up after

```math
t = \frac{\ln(b/a)}{\ln(1+r_a) - \ln(1+r_b)} \text{ years.}
```

![GitHub accounts and e-retail](../figures/growth_paths.svg)

*In the year to September 2026, India added 10.08 million GitHub accounts and the US 10.30 million.*

With last year's percentages (46% and 37%), India leads after 2.8 years. With last year's numbers, the gap widens. Both are simple continuations, not forecasts.

## 3. Number or share?

GitHub says that agents started about 6 times as many pull requests in September 2026 as in March, and that their share rose from 17% to over 40%. The share rose at most $`0.40/0.17 = 2.4`$ times. Both are true, because the total number of pull requests grew as well, by up to $`6/2.4 = 2.6`$ times.

## 4. How sure is a percentage?

Of $`n`$ people who answer, a share $`\hat p`$ says yes. Assume a simple random sample. The **Wilson interval** contains every true share $`p`$ for which this result is not surprising:

```math
(\hat p - p)^2 \le z^2 \, \frac{p(1-p)}{n}, \qquad z = 1.96 \text{ for } 95\%.
```

Solving the quadratic equation gives

```math
\frac{1}{1 + z^2/n} \left( \hat p + \frac{z^2}{2n} \pm z \sqrt{\frac{\hat p (1 - \hat p)}{n} + \frac{z^2}{4n^2}} \right).
```

It stays between 0 and 1 and works for small samples. Real surveys use weights and quotas. Their **design effect** $`d`$ makes them only as precise as a random sample of $`n/d`$ people. Reports seldom give it, so the intervals here use $`d = 1`$ and are a lower limit of the uncertainty.

![Shares with 95% intervals](../figures/margins.svg)

*Orange: fewer than 500 answers. 807 people took part in the Adobe survey, but only about 121 were Gen Z, so 65% could be anything from 56% to 73%. The two shares from 30 brands say almost nothing about brands in general.*

## 5. Limits

- This is a **desk survey**. It collects what others published. Nobody was interviewed for it.
- Many figures come from companies that sell something related. The source is always named.
- Most reports do not publish their data, so weights, question wording and response rates could not be looked at.
- GitHub counts accounts, not people, and places them by the country in the profile.
- Forecasts to 2030 are assumptions, not data.
