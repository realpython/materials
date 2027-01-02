# Bokeh libraries
from bokeh.io import output_file
from bokeh.layouts import gridplot

# Output to file
output_file(
    "east-west-top-2-gridplot.html", title="Conference Top 2 Teams Wins Race"
)

# Reduce the width of both figures
east_fig.width = west_fig.width = 300  # noqa: F821

# Edit the titles
east_fig.title.text = "Eastern Conference"  # noqa: F821
west_fig.title.text = "Western Conference"  # noqa: F821

# Plot the two visualizations with placeholders
east_west_gridplot = gridplot(
    [[west_fig, None], [None, east_fig]],  # noqa: F821
    toolbar_location="right",
)

# Plot the two visualizations in a horizontal configuration
show(east_west_gridplot)  # noqa: F821
