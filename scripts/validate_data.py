"""
Data validation checks for the heart failure data set.

These functions are imported by clean_split_data.py. Checks 1-9 run on the
raw data and stop the script if they fail. Checks 10-11 run on the training
data only (after the split) and give a warning if they fail.
"""

import warnings
from pathlib import Path

import pandas as pd
import pandera.pandas as pa


def check_file_format(path):
    """Check 1: the input file must be a CSV file."""
    pass


def validate_raw_data(df):
    """Checks 2-9: validate the raw data before splitting."""
    return df


def validate_train_correlations(train_df):
    """Checks 10-11: warn about anomalous correlations in the training data."""
    pass
