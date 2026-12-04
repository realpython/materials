# Bokeh libraries
from bokeh.plotting import figure, show
from bokeh.io import output_file
from bokeh.models import ColumnDataSource

# Output to file
output_file(
    "east-top-2-standings-race.html",
    title="Eastern Conference Top 2 Teams Wins Race",
)

# Create a ColumnDataSource for each team
celtics_cds = ColumnDataSource(standings[standings["teamAbbr"] == "BOS"])  # noqa: F821
raptors_cds = ColumnDataSource(standings[standings["teamAbbr"] == "TOR"])  # noqa: F821

# Create and configure the figure
east_fig = figure(
    x_axis_type="datetime",
    height=300,
    width=600,
    title="Eastern Conference Top 2 Teams Wins Race, 2017-18",
    x_axis_label="Date",
    y_axis_label="Wins",
    toolbar_location=None,
)

# Render the race as step lines
east_fig.step(
    "stDate",
    "gameWon",
    color="#007A33",
    legend_label="Celtics",
    source=celtics_cds,
)
east_fig.step(
    "stDate",
    "gameWon",
    color="#CE1141",
    legend_label="Raptors",
    source=raptors_cds,
)

# Move the legend to the upper left corner
east_fig.legend.location = "top_left"

# Show the plot
show(east_fig)
