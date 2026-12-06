# Section: Facets: Plot Subsets of Data Into Panels in the Same Plot

from plotnine import aes, facet_grid, geom_point, ggplot, labs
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
).show()
