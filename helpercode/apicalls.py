"""Various API calls to RetroAchievements."""

import requests
import numpy as np
import time
import pathlib
import json

ra_url = "https://retroachievements.org/API"


def query_data(key, endpoint, params, username=""):
    """
    Function to send requests to the API.

    Parameters:
    - endpoint: endpoint to call
    - params: query parameters that are specific to that endpoint

    Returns:
    - parsed JSON response from the API
    """

    # required to call each endpoint with our credentials, so merging with parameters
    params = dict(params, z=username, y=key)
    response = requests.get(f"{ra_url}/{endpoint}", params=params)
    response.raise_for_status()
    return response.json()


def annual_completion_sample(key, year, count):
    """
    Saves a sample of game completions from every day for a year. Multiples of 100

    Parameters:
    - key: RetroAchievements Secret
    - year: The desired year to sample
    - count: The amount of game completions per DAY (in multiples of 100)
    """
    endpoint = "API_GetRecentGameAwards.php"
    filepath = f"data/recent_achievements/{year}_daily_{count}.json"
    date = np.datetime64(f"{year}-01-01")
    all_data = []

    # Purposefully doing the check manually
    if pathlib.Path(f"{filepath}").exists():
        print(f"Daily data for {year} with sample size {count} already saved!")
        return

    for i in range(365):
        try:
            if count <= 100:
                all_data.append(query_data(key, endpoint, {"c": count, "d": date}))
            else:
                offset = 0
                magnitude = (int)(count / 100.0)

                # If want more than 100 samples per day
                while offset < magnitude:
                    all_data.append(
                        query_data(
                            key, endpoint, {"c": 100, "d": date, "o": offset * 100}
                        )
                    )
                    offset += 1
            date += np.timedelta64(1, "D")
            time.sleep(0.5)
        except Exception as e:  # If a day fails, just move on to the next day.
            print(f"Error fetching on day: {i}: {e}")
            i += 1

    with open(filepath, "w") as f:
        json.dump(all_data, f, indent=2)
        print(f"Saved new file @ {filepath}")
