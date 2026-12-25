package youthtrends

/** One example of every function. */
fun main() {
    println("cagr: ${cagr(65.5, 175.0, 5.0)}")
    println("doubling time: ${doublingTime(0.2)}")
    println("crossover: ${crossover(32.0, 0.46, 38.3, 0.37)}")
    println("wilson low: ${wilson(0.65, 121.0).low}")
    println("wilson high: ${wilson(0.65, 121.0).high}")
    println("difference low: ${difference(0.34, 14384.0, 0.3, 8211.0).low}")
    println("difference high: ${difference(0.34, 14384.0, 0.3, 8211.0).high}")
}
