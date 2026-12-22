# Bokeh libraries
from bokeh.plotting import figure, show  # noqa: F401
from bokeh.models import ColumnDataSource

# Create a ColumnDataSource for each team
celtics_cds = ColumnDataSource(standings[standings["teamAbbr"] == "BOS"])  # noqa: F821
raptors_cds = ColumnDataSource(standings[standings["teamAbbr"] == "TOR"])  # noqa: F821
rockets_cds = ColumnDataSource(standings[standings["teamAbbr"] == "HOU"])  # noqa: F821
warriors_cds = ColumnDataSource(standings[standings["teamAbbr"] == "GS"])  # noqa: F821

# Create and configure the figure
east_fig = figure(
    x_axis_type="datetime",
    height=300,
    x_axis_label="Date",
    y_axis_label="Wins",
    toolbar_location=None,
)

west_fig = figure(
    x_axis_type="datetime",
    height=300,
    x_axis_label="Date",
    y_axis_label="Wins",
    toolbar_location=None,
)

# Configure the figures for each conference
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

west_fig.step(
    "stDate",
    "gameWon",
    color="#CE1141",
    legend_label="Rockets",
    source=rockets_cds,
)
west_fig.step(
    "stDate",
    "gameWon",
    color="#006BB6",
    legend_label="Warriors",
    source=warriors_cds,
)

# Move the legend to the upper left corner
east_fig.legend.location = "top_left"
west_fig.legend.location = "top_left"
