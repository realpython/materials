# Section: Scales: Change Data Scale According to Its Meaning

from plotnine import aes, geom_line, ggplot, labs, scale_x_timedelta
from plotnine.data import economics

(
    ggplot(economics)
    + aes(x="date - date.min()", y="pop")
    + scale_x_timedelta(name="Time since July 1967")
    + labs(title="Population Evolution", y="Population")
    + geom_line()
).show()
