# Section: Visualizing Multidimensional Data

from plotnine import aes, geom_point, ggplot, labs
from plotnine.data import mpg

(
    ggplot(mpg)
    + aes(x="cyl", y="hwy", color="class")
    + labs(
        x="Engine Cylinders",
        y="Miles per Gallon",
        color="Vehicle Class",
        title="Miles per Gallon for Engine Cylinders and Vehicle Classes",
    )
    + geom_point()
).show()
