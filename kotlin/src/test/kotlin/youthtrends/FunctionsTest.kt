package youthtrends

import java.io.File
import kotlin.math.abs
import kotlin.math.max
import kotlin.test.Test
import kotlin.test.assertEquals
import kotlin.test.assertFailsWith
import kotlin.test.assertTrue

class FunctionsTest {
    private val functions: Map<String, (List<Double>) -> Double> = mapOf(
        "cagr" to { a -> cagr(a[0], a[1], a[2]) },
        "doubling_time" to { a -> doublingTime(a[0]) },
        "crossover" to { a -> crossover(a[0], a[1], a[2], a[3]) },
        "wilson_low" to { a -> wilson(a[0], a[1]).low },
        "wilson_high" to { a -> wilson(a[0], a[1]).high },
        "difference_low" to { a -> difference(a[0], a[1], a[2], a[3]).low },
        "difference_high" to { a -> difference(a[0], a[1], a[2], a[3]).high },
    )

    @Test
    fun `same values as the Python version`() {
        val rows = File("../results/reference.csv").readLines().drop(1).map { it.split(",") }
        assertEquals(functions.keys, rows.map { it[0] }.toSet())
        for ((name, arguments, value) in rows) {
            val want = value.toDouble()
            val got = functions.getValue(name)(arguments.split(" ").map(String::toDouble))
            assertTrue(abs(got - want) <= 1e-9 * max(1.0, abs(want)), "$name($arguments): $got, not $want")
        }
    }

    @Test
    fun `normal distribution`() {
        assertEquals(0.975, Normal.cdf(1.959963984540054), 1e-14)
        assertEquals(2.866515718791939e-7, Normal.cdf(-5.0), 1e-18)
        assertEquals(Normal.cdf(-2.9999999999), Normal.cdf(-3.0000000001), 1e-11)
        assertEquals(9.865876450376946e-10, Normal.cdf(-6.0), 1e-20)
        for (p in listOf(1e-6, 0.01, 0.5, 0.9, 0.999)) assertEquals(p, Normal.cdf(Normal.quantile(p)), 1e-13)
    }

    @Test
    fun `impossible input is refused`() {
        assertFailsWith<IllegalArgumentException> { cagr(0.0, 1.0, 1.0) }
        assertFailsWith<IllegalArgumentException> { wilson(1.5, 10.0) }
    }
}
