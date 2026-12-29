# Run inside this folder with Rscript analysis.R (base R only).
p0 <- 0.60
p1 <- 0.70
alpha <- 0.05
sizes <- c(30L, 150L)
set.seed(42)
draws <- lapply(sizes, function(n) rbinom(10000, n, p0))
threshold <- ceiling(p1 * sizes)
sim <- mapply(function(x, k) mean(x >= k), draws, threshold)
exact <- pbinom(threshold - 1, sizes, p0, lower.tail = FALSE)
comparison <- data.frame(pitches = sizes, threshold, sim, exact)
print(comparison)
example <- binom.test(72, 100, p0, alternative = "greater")
print(example$p.value)

# First integer strike count whose upper tail under p0 is at most alpha.
n <- 1:500
critical <- qbinom(1 - alpha, n, p0) + 1
tail_prob <- function(p) pbinom(critical - 1, n, p, lower.tail = FALSE)
power <- tail_prob(p1)
first <- min(n[power >= 0.8])
print(data.frame(n, critical, power)[c(30,100,first,150,160,300), ])
source("checks.R")

# Portable chart with no external resources or author metadata.
x <- 72 + n * 1.32
y <- 350 - power * 270
points <- paste(sprintf("%.2f,%.2f", x, y), collapse = " ")
svg_lines <- c(
'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 780 440" role="img" aria-labelledby="title desc">',
'<title id="title">Detecting a rise from 60% to 70% strikes</title>',
'<desc id="desc">Exact one-sided power first reaches 80% at 143 pitches. At 160 pitches power is 82.9%.</desc>',
'<rect width="780" height="440" fill="#f8fafc"/>',
'<g font-family="sans-serif" font-size="15" fill="#163149">',
'<text x="34" y="35" font-size="23" font-weight="bold">How many pitches reveal a real improvement?</text>',
'<text x="34" y="60">Power to detect 60% to 70% strikes at a 5% significance level</text>',
sprintf('<path d="M72 %d H732" stroke="#cddae4"/>',350-54*(0:5)),
sprintf('<text x="62" y="%d" text-anchor="end">%d%%</text>',355-54*(0:5),20*(0:5)),
sprintf('<text x="%d" y="375" text-anchor="middle">%d</text>',72+132*(0:5),100*(0:5)),
'<path d="M72 134H732" stroke="#a65114" stroke-dasharray="6 4"/>',
sprintf('<polyline points="%s" fill="none" stroke="#126989" stroke-width="1.8"/>',points),
sprintf('<circle cx="%.2f" cy="%.2f" r="5" fill="#a65114"/>',x[160],y[160]),
'<path d="M283 132V198H320" fill="none" stroke="#a65114"/>',
'<text x="330" y="204" font-weight="bold">160 pitches · 82.9% power</text>',
'<text x="402" y="412" text-anchor="middle">Pitches evaluated after the adjustment</text></g></svg>')
writeLines(svg_lines, "power.svg", useBytes = TRUE)
