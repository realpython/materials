# Section: Themes: Improve the Look of Your Visualization

from plotnine import aes, facet_grid, geom_point, ggplot, labs, theme_dark
from plotnine.data import mpg

(
    ggplot(mpg)
    + facet_grid(rows="year", cols="class")
    + aes(x="displ", y="hwy")
    + labs(
        x="Engine Size",
        y="Miles per Gallon",
        title="Miles per Gallon for Each Year and Vehicle Class",
    )
    + geom_point()
    + theme_dark()
).show()
