# Compare the R functions with results/reference.csv, and the interval with prop.test().
# Run from the root of the repository: Rscript R/check.R

source("R/functions.R")
functions <- list(
  cagr = cagr,
  doubling_time = doubling_time,
  crossover = crossover,
  wilson_low = function(...) wilson(...)[["low"]],
  wilson_high = function(...) wilson(...)[["high"]],
  difference_low = function(...) difference(...)[["low"]],
  difference_high = function(...) difference(...)[["high"]]
)
ref <- read.csv("results/reference.csv")
stopifnot(setequal(unique(ref$`function.`), names(functions)))
for (i in seq_len(nrow(ref))) {
  args <- as.list(as.numeric(strsplit(ref$arguments[i], " ")[[1]]))
  got <- do.call(functions[[ref$`function.`[i]]], args)
  if (abs(got - ref$value[i]) > 1e-9 * max(1, abs(ref$value[i]))) {
    stop("row ", i, ": ", ref$`function.`[i], " gave ", got)
  }
}

# prop.test() without continuity correction is the Wilson interval
stopifnot(all.equal(unname(wilson(0.74, 1250)),
                    as.numeric(prop.test(925, 1250, correct = FALSE)$conf.int)))
cat("R agrees with all", nrow(ref), "reference values and with prop.test()\n")
