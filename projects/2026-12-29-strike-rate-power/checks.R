stopifnot(
  all(abs(sim - exact) < 4 * sqrt(exact * (1 - exact) / 10000)),
  all(abs(exact - c(0.1762865, 0.007106301)) < 1e-7),
  abs(example$p.value - 0.008433) < 1e-6,
  all(tail_prob(p0) <= alpha + 1e-12),
  all(pbinom(critical - 2, n, p0, lower.tail = FALSE) > alpha),
  first == 143, critical[160] == 107,
  abs(power[160] - 0.8289712) < 1e-7
)
