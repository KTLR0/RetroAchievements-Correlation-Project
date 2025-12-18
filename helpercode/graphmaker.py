"""Graph handling functions."""

import holoviews as hv
import panel as pn
import numpy as np
from bokeh.models import HoverTool

# Specific franchises to analyze
franchise_colors = {
    "Mario": "red",
    "Zelda": "green",
    "Metroid": "purple",
    "Dragon Quest": "blue",
    "Smash Bros": "pink",
    "Fire Emblem": "orange",
    "Kirby": "pink",
}

# Stack Overflow hover formatting
hovers = HoverTool(
    tooltips=[
        ("Date", "@Date{%Y-%m-%d}"),  # Thank you stack overflow
        ("Count", "@Count"),
    ],
    formatters={
        "@Date": "datetime",
    },
)


def date_slider_constructor(year_dataframe):
    """
    Creates and returns a date slider widget based on the years in a year dataframe.

    Parameters:
    - year_dataframe: The dataframe to base the slider on.
    """
    return pn.widgets.DateRangeSlider(
        name="Select Date Range",
        start=year_dataframe.index.min(),
        end=year_dataframe.index.max(),
        value=(year_dataframe.index.min(), year_dataframe.index.max()),
    )


def franchise_selector_constructor(year_dataframe):
    """
    Creates and returns a select widget based on a the franchises in a year dataframe.

    Parameters:
    - year_dataframe: The dataframe to base the selector on.
    """
    return pn.widgets.Select(
        name="Select Franchise", options=year_dataframe["Franchise"].unique().tolist()
    )


def year_select_constructor(years):
    """
    Creates and returns a select widget based on the years in a year dataframe.

    Parameters:
    - years: Dictionary with years as the keys
    """
    return pn.widgets.Select(
        name="Pick Year",
        options=sorted(years.keys()),  # choices = [2016, 2017, 2018, 2021]
        value=sorted(years.keys())[0],
    )


def bar_annual_franchise_count(year_dataframe, franchise, date_range):
    """
    Returns a graph of daily completions for a given year.

    Parameters:
    - year_dataframe: DataFrame with columns ['Date', 'Count', 'Franchise']
    - franchise: Franchise name (e.g. 'Mario')
    - date_range: tuple in the form of (start_date, end_date)
    """

    start, end = date_range
    start = np.datetime64(start)
    end = np.datetime64(end)

    # Mask on year range
    subset_mask = year_dataframe[
        (year_dataframe["Franchise"] == franchise)
        & (year_dataframe.index >= start)
        & (year_dataframe.index <= end)
    ]

    return hv.Bars(subset_mask, kdims="Date", vdims="Count").opts(
        title=f"{franchise} Franchise Daily Completions {end.item().year}",
        xlabel="Date",
        ylabel="# Completions",
        xlim=(start, end),
        tools=[hovers],
        line_width=0,
        color=franchise_colors.get(franchise),
        framewise=True,
    )


def bar_multiannual_franchise_count(master_dataframe, franchise, date_range, year):
    """
    Returns a graph of daily completions for a given year.

    Parameters:
    - master_dataframe: DataFrame with columns ['Date', 'Count', 'Franchise']
    - franchise: Franchise name (e.g. 'Mario')
    - date_range: Date tuple (start_date, end_date)
    - year: Desired year to visualize
    """

    start, end = date_range
    start = np.datetime64(start)
    end = np.datetime64(end)

    # Mask on year range
    subset_mask = master_dataframe[year][
        (master_dataframe[year]["Franchise"] == franchise)
        & (master_dataframe[year].index >= start)
        & (master_dataframe[year].index <= end)
    ].reset_index()

    ## rolling averages (to get trend lines)
    subset_mask["rolling_7"] = subset_mask["Count"].rolling(30, min_periods=1).mean()

    ## exponentially weighted moving average (used in stock charts)
    subset_mask["ema"] = subset_mask["Count"].ewm(span=10, adjust=False).mean()

    ymax = subset_mask["Count"].max() if not subset_mask.empty else 0

    bar_plot = hv.Bars(subset_mask, kdims="Date", vdims="Count").opts(
        title=f"{franchise} Franchise Daily Completions ({year})",
        xlabel="Date",
        ylabel="# Completions",
        xlim=(start, end),
        ylim=(0, ymax + 10),  # Ease of viewing
        tools=[hovers],
        line_width=0,
        color=franchise_colors.get(franchise),
        framewise=True,
    )

    # curves to overlay with bar_plots
    rolling_7_curve = hv.Curve(
        subset_mask, kdims="Date", vdims="rolling_7", label="7-day rolling Avg"
    ).opts(color="black", tools=["hover"])

    ema_curve = hv.Curve(
        subset_mask, kdims="Date", vdims="ema", label="EMA Trend"
    ).opts(color="yellow", tools=["hover"])

    return bar_plot * rolling_7_curve * ema_curve
