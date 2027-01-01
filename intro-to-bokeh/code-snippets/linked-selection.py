# Bokeh Libraries
from bokeh.plotting import figure, show
from bokeh.io import output_file
from bokeh.models import (
    ColumnDataSource,
    CategoricalColorMapper,
    NumeralTickFormatter,
)
from bokeh.layouts import gridplot

# Output to file
output_file(
    "phi-gm-linked-selections.html", title="76ers Percentages vs. Win-Loss"
)

# Store the data in a ColumnDataSource
gm_stats_cds = ColumnDataSource(phi_gm_stats_2)  # noqa: F821

# Create a CategoricalColorMapper that assigns specific colors to wins
# and losses
win_loss_mapper = CategoricalColorMapper(
    factors=["W", "L"], palette=["Green", "Red"]
)

# Specify the tools
tool_list = ["lasso_select", "tap", "reset", "save"]

# Create a figure relating the percentages
pct_fig = figure(
    title="2PT FG % vs 3PT FG %, 2017-18 Regular Season",
    height=400,
    width=400,
    tools=tool_list,
    x_axis_label="2PT FG%",
    y_axis_label="3PT FG%",
)

# Draw with circle markers
pct_fig.scatter(
    x="team2P%", y="team3P%", source=gm_stats_cds, size=12, color="black"
)

# Format the axis tick labels as percentages
pct_fig.xaxis[0].formatter = NumeralTickFormatter(format="00.0%")
pct_fig.yaxis[0].formatter = NumeralTickFormatter(format="00.0%")

# Create a figure relating the totals
tot_fig = figure(
    title="Team Points vs Opponent Points, 2017-18 Regular Season",
    height=400,
    width=400,
    tools=tool_list,
    x_axis_label="Team Points",
    y_axis_label="Opponent Points",
)

# Draw with square markers
tot_fig.scatter(
    x="teamPTS",
    y="opptPTS",
    source=gm_stats_cds,
    size=10,
    marker="square",
    color=dict(field="winLoss", transform=win_loss_mapper),
)

# Create layout
grid = gridplot([[pct_fig, tot_fig]])

# Visualize
show(grid)
