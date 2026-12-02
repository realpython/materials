# Section: Statistical Transformations: Aggregate and Transform Your Data

from plotnine import (
    aes,
    geom_bar,
    geom_boxplot,
    geom_histogram,
    ggplot,
    stat_bin,
)
from plotnine.data import huron

# Levels of Lake Huron 1875-1975
print(huron)

(ggplot(huron) + aes(x="level") + stat_bin(bins=10) + geom_bar()).show()
(ggplot(huron) + aes(x="level") + geom_histogram(bins=10)).show()
(ggplot(huron) + aes(x="factor(decade)", y="level") + geom_boxplot()).show()
