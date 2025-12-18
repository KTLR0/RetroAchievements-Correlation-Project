"""File handling helper functions."""

import pathlib
import json


def save_json(data, filepath):
    """
    Checks if a file exists, then saves as json to the path if it doesn't.

    Parameters:
    - data: The data to be saved as a json.
    - filepath: The full path of the file to be saved. I.e path1/.../filename
    """
    file = pathlib.Path(f"{filepath}")
    if file.exists():
        print(f"Skipping existing {filepath}")
    else:
        with open(filepath, "w") as f:
            json.dump(data, f, indent=2)
            print(f"Saved new {filepath}")


def load_json(filepath):
    """
    Load a json file.

    Parameters:
    - filepath: The path to the json file to be loaded.
    """
    with open(filepath, "r") as f:
        return json.load(f)
