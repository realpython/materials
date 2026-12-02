# Section: Building Your First Plot With ggplot and Python

from plotnine import aes, geom_line, ggplot
from plotnine.data import economics

print(economics)

(
    ggplot(economics)  # What data to use
    + aes(x="date", y="pop")  # What variable to use
    + geom_line()  # Geometric object to use for drawing
).show()
