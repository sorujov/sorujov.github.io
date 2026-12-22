# Makes cv_boost.csv: five-fold cross-validation of gradient boosting on the 1,000 training houses.
# Run from the lecture folder. Takes several minutes, so it is not part of the slides.
library(gbm)
h <- read.csv("data/ames.csv", stringsAsFactors = TRUE)
set.seed(2027); train <- sample(nrow(h), 1000)
z <- h[train, ]; z$y <- log(z$Sale_Price); z$Sale_Price <- NULL
fold <- sample(rep(1:5, 200))
rate <- c(.01, .02, .05, .1, .2, .4, .7); trees <- round(exp(seq(log(5), log(2000), length.out = 22)))
out <- do.call(rbind, lapply(rate, function(r) {
  E <- sapply(1:5, function(k) {
    g <- gbm(y ~ ., data = z[fold != k, ], distribution = "gaussian", n.trees = 2000, interaction.depth = 4, shrinkage = r, bag.fraction = .5)
    f <- function(s) colMeans((z$y[s] - predict(g, z[s, ], n.trees = trees))^2)
    c(f(fold == k), f(fold != k)) })
  m <- sqrt(rowMeans(E)); data.frame(rate = r, trees = trees, cv = m[1:22], training = m[23:44]) }))
write.csv(transform(out, cv = round(cv, 5), training = round(training, 5)), "data/cv_boost.csv", row.names = FALSE)
