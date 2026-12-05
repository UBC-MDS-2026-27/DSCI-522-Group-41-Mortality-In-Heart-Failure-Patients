"""Check 1: the input file format."""

from pathlib import Path

import pandas as pd


def check_file_format(path):
    """Check 1: the input file must be a CSV file that pandas can read.

    Raises a ValueError if the file does not end in .csv or cannot be read.
    """
    path = Path(path)

    if path.suffix.lower() != ".csv":
        raise ValueError(f"Check 1 failed: expected a .csv file, got '{path.name}'.")

    try:
        pd.read_csv(path, nrows=5)
    except Exception as error:
        raise ValueError(
            f"Check 1 failed: '{path.name}' could not be read as a CSV file."
        ) from error
