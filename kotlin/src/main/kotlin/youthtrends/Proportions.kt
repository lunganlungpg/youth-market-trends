package youthtrends

import kotlin.math.max
import kotlin.math.min
import kotlin.math.pow
import kotlin.math.sqrt

data class Interval(val low: Double, val high: Double)

/** Wilson score interval for a share [p] seen in [n] answers. */
fun wilson(p: Double, n: Double, level: Double = 0.95, designEffect: Double = 1.0): Interval {
    require(p in 0.0..1.0 && n > 0 && designEffect >= 1)
    val z = Normal.quantile(0.5 + level / 2)
    val m = n / designEffect
    val centre = (p + z * z / (2 * m)) / (1 + z * z / m)
    val half = z * sqrt(p * (1 - p) / m + z * z / (4 * m * m)) / (1 + z * z / m)
    return Interval(max(0.0, min(p, centre - half)), min(1.0, max(p, centre + half)))
}

/** Newcombe interval for p1 - p2, two shares from separate samples. */
fun difference(p1: Double, n1: Double, p2: Double, n2: Double, level: Double = 0.95): Interval {
    val a = wilson(p1, n1, level)
    val b = wilson(p2, n2, level)
    val d = p1 - p2
    return Interval(
        d - sqrt((p1 - a.low).pow(2) + (b.high - p2).pow(2)),
        d + sqrt((a.high - p1).pow(2) + (p2 - b.low).pow(2)),
    )
}
