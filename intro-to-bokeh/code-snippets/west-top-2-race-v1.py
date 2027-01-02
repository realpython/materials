# Bokeh libraries
from bokeh.plotting import figure, show
from bokeh.io import output_file
from bokeh.models import ColumnDataSource, CDSView, GroupFilter

# Output to file
output_file(
    "west-top-2-standings-race.html",
    title="Western Conference Top 2 Teams Wins Race",
)

# Create a ColumnDataSource
west_cds = ColumnDataSource(west_top_2)  # noqa: F821

# Create views for each team
rockets_view = CDSView(filter=GroupFilter(column_name="teamAbbr", group="HOU"))
warriors_view = CDSView(filter=GroupFilter(column_name="teamAbbr", group="GS"))

# Create and configure the figure
west_fig = figure(
    x_axis_type="datetime",
    height=300,
    width=600,
    title="Western Conference Top 2 Teams Wins Race, 2017-18",
    x_axis_label="Date",
    y_axis_label="Wins",
    toolbar_location=None,
)

# Render the race as markers, one per day
west_fig.scatter(
    "stDate",
    "gameWon",
    source=west_cds,
    view=rockets_view,
    color="#CE1141",
    legend_label="Rockets",
    size=4,
)
west_fig.scatter(
    "stDate",
    "gameWon",
    source=west_cds,
    view=warriors_view,
    color="#006BB6",
    legend_label="Warriors",
    size=4,
)

# Move the legend to the upper left corner
west_fig.legend.location = "top_left"

# Show the plot
show(west_fig)
