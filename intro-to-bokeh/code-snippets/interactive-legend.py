# Bokeh Libraries
from bokeh.plotting import figure, show
from bokeh.io import output_file
from bokeh.models import ColumnDataSource, CDSView, GroupFilter
from bokeh.layouts import row

# Output to file
output_file("lebron-vs-durant.html", title="LeBron James vs. Kevin Durant")

# Store the data in a ColumnDataSource
player_gm_stats = ColumnDataSource(player_stats)  # noqa: F821

# Create a view for each player
lebron_filter = GroupFilter(
    column_name="playFNm", group="LeBron"
) & GroupFilter(column_name="playLNm", group="James")
lebron_view = CDSView(filter=lebron_filter)

durant_filter = GroupFilter(
    column_name="playFNm", group="Kevin"
) & GroupFilter(column_name="playLNm", group="Durant")
durant_view = CDSView(filter=durant_filter)

# Consolidate the common keyword arguments in dicts
common_figure_kwargs = {
    "width": 400,
    "x_axis_label": "Points",
    "toolbar_location": None,
}
common_circle_kwargs = {
    "x": "playPTS",
    "y": "playTRB",
    "source": player_gm_stats,
    "size": 12,
    "alpha": 0.7,
}
common_lebron_kwargs = {
    "view": lebron_view,
    "color": "#002859",
    "legend_label": "LeBron James",
}
common_durant_kwargs = {
    "view": durant_view,
    "color": "#FFC324",
    "legend_label": "Kevin Durant",
}

# Create the two figures and draw the data
hide_fig = figure(
    **common_figure_kwargs,
    title="Click Legend to HIDE Data",
    y_axis_label="Rebounds",
)
hide_fig.scatter(**common_circle_kwargs, **common_lebron_kwargs)
hide_fig.scatter(**common_circle_kwargs, **common_durant_kwargs)

mute_fig = figure(**common_figure_kwargs, title="Click Legend to MUTE Data")
mute_fig.scatter(
    **common_circle_kwargs, **common_lebron_kwargs, muted_alpha=0.1
)
mute_fig.scatter(
    **common_circle_kwargs, **common_durant_kwargs, muted_alpha=0.1
)

# Add interactivity to the legend
hide_fig.legend.click_policy = "hide"
mute_fig.legend.click_policy = "mute"

# Visualize
show(row(hide_fig, mute_fig))
