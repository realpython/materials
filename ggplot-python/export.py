# Section: Exporting Plots to Files

from plotnine import aes, geom_line, ggplot
from plotnine.data import economics

my_plot = ggplot(economics) + aes(x="date", y="pop") + geom_line()
my_plot.save("myplot.png", dpi=600)
