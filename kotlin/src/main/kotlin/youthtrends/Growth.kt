package youthtrends

import kotlin.math.ln
import kotlin.math.pow

fun cagr(start: Double, end: Double, years: Double): Double {
    require(start > 0 && end > 0 && years > 0)
    return (end / start).pow(1 / years) - 1
}

fun doublingTime(rate: Double): Double =
    if (rate > 0) ln(2.0) / ln(1 + rate) else Double.POSITIVE_INFINITY

/** Years until [a], now smaller, catches [b]. Infinite if it does not grow faster. */
fun crossover(a: Double, rateA: Double, b: Double, rateB: Double): Double {
    require(a > 0 && b > 0)
    if (a >= b) return 0.0
    val gain = ln(1 + rateA) - ln(1 + rateB)
    return if (gain > 0) ln(b / a) / gain else Double.POSITIVE_INFINITY
}
