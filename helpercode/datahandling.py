"""Dataframe handling helper functions."""

import pandas as pd


def process_raw_year(year_json_dump):
    """
    Creates a dataframe from a json of raw yearly API data

    Parameters:
    - year_json_dump: The json file of the year data.
    """
    return pd.DataFrame(
        [
            completion
            for day_data in year_json_dump
            for completion in day_data["Results"]
            # There are some entries and days that are returned as empty or otherwise are problems.
            if isinstance(completion, dict)
        ]
    )


def clean_dates(dataframe):
    """
    Cleans the dates from a dataframe

    Parameters:
    - dataframe: The dataframe of year data.
    """
    dataframe["AwardDate"] = pd.to_datetime(dataframe["AwardDate"])
    # extract date only (we don't care about the exact completion time)
    dataframe["Date"] = dataframe["AwardDate"].dt.date
    # this gets just the month, would be helpful in doing monthly aggregates (like num_completion_per month, spikes around certain months, maybe)
    dataframe["Month"] = dataframe["AwardDate"].dt.to_period("M")


def keyphrase_game_ids(year_data, keyphrase):
    """
    From a dataframe, creates a dictionary of game and ID based on keyphrase presence in game title

    Parameters:
    - year_data: The dataframe of year data.
    """

    return (
        year_data[year_data["GameTitle"].str.contains(keyphrase, case=False, na=False)][
            "GameID"
        ]
        .unique()
        .tolist()
    )


def franchise_collection(year_data, franchise_keyword):
    """
    Searches through the year and collects game franchises to associated IDs, and keys them to the title

    Parameters:
    - year_data: The dataframe of year data.
    - franchise_keyword: The list of franchise names (the keyphrases)
    """
    game_ids = {}
    for keyword in franchise_keyword:
        matches = year_data[
            year_data["GameTitle"].str.contains(keyword, case=False, na=False)
        ]
        # Dictionary comprehension for {ID : GameTitle}
        game_ids[keyword] = (
            matches[["GameID", "GameTitle"]]
            .drop_duplicates()
            .set_index("GameID")["GameTitle"]
            .to_dict()
        )
    return game_ids


def aggregate_completions(year_franchises, year_data):
    """
    Returns a dataframe composed of franchise completion counts on corresponding dates.

    Parameters:
    - year_franchises: The dictionary of years and corresponding franchises.
    - year_data: The full dataframe of RetroAchievements entries.
    """
    franchise_daily_counts = {}

    for franchise, ids in year_franchises.items():
        # only include rows where id is part of the franchise gameids
        subset = year_data[year_data["GameID"].isin(ids)]

        daily_counts = (
            subset.groupby("Date")
            .size()
            .reset_index(name="Count")
            .assign(Franchise=franchise)  # new column Franchise = name ("Mario")
        )

        franchise_daily_counts[franchise] = daily_counts

    # takes all dataframes inside the dict and combines into one
    return pd.concat(franchise_daily_counts.values()).set_index("Date")
