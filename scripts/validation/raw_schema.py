"""Checks 2-9: pandera schema for the raw data.

The file has three parts:
1. Small functions with the rule behind each custom check.
2. Helpers that build one column of the schema.
3. The schema itself and the function that runs it.
"""

import pandera.pandas as pa

from .config import (
    BINARY_COLUMNS,
    MAX_DEATH_PROPORTION,
    MAX_MISSING_PROPORTION,
    MIN_DEATH_PROPORTION,
    NUMERIC_COLUMNS,
    TARGET,
)

# ---------------------------------------------------------------------------
# 1. Rules for the custom checks
# ---------------------------------------------------------------------------


def no_empty_rows(df):
    """Check 3: True for each row that has at least one value."""
    return ~df.isna().all(axis=1)


def missingness_below_threshold(df):
    """Check 4: True if no column has too many missing values."""
    missing_share = df.isna().mean()
    return (missing_share <= MAX_MISSING_PROPORTION).all()


def no_duplicate_rows(df):
    """Check 6: True for each row that is not a copy of an earlier row."""
    return ~df.duplicated()


def has_both_values(column):
    """Check 8: True if a 0/1 column contains both 0 and 1."""
    return column.nunique() == 2


def death_proportion_in_range(column):
    """Check 9: True if the share of deaths is in the expected range."""
    death_share = column.mean()
    return MIN_DEATH_PROPORTION <= death_share <= MAX_DEATH_PROPORTION


# ---------------------------------------------------------------------------
# 2. Helpers that build one column
# ---------------------------------------------------------------------------


def numeric_column(dtype, low, high):
    """Checks 5 and 7: correct data type and a clinically plausible range."""
    return pa.Column(
        dtype,
        checks=pa.Check.between(low, high),
        nullable=True,
    )


def binary_column():
    """Checks 5 and 8: an integer column with only the values 0 and 1."""
    return pa.Column(
        int,
        checks=[
            pa.Check.isin([0, 1]),
            pa.Check(
                has_both_values,
                error="Check 8 failed: column has a single value only",
            ),
        ],
        nullable=True,
    )


def target_column():
    """Checks 5, 8 and 9: the target is 0/1 with the expected share of deaths."""
    return pa.Column(
        int,
        checks=[
            pa.Check.isin([0, 1]),
            pa.Check(
                has_both_values,
                error="Check 8 failed: target has a single value only",
            ),
            pa.Check(
                death_proportion_in_range,
                error="Check 9 failed: share of deaths is outside the expected range",
            ),
        ],
        nullable=True,
    )


# ---------------------------------------------------------------------------
# 3. The schema
# ---------------------------------------------------------------------------


def build_columns():
    """Check 2: list every expected column with its own checks."""
    columns = {}

    for name, (dtype, low, high) in NUMERIC_COLUMNS.items():
        columns[name] = numeric_column(dtype, low, high)

    for name in BINARY_COLUMNS:
        columns[name] = binary_column()

    columns[TARGET] = target_column()

    return columns


TABLE_CHECKS = [
    pa.Check(
        no_empty_rows,
        error="Check 3 failed: empty observation (all values missing)",
        ignore_na=False,  # by default pandera skips all-missing rows
    ),
    pa.Check(
        missingness_below_threshold,
        error="Check 4 failed: a column has too many missing values",
    ),
    pa.Check(
        no_duplicate_rows,
        error="Check 6 failed: duplicate observation",
    ),
]

RAW_SCHEMA = pa.DataFrameSchema(
    columns=build_columns(),
    checks=TABLE_CHECKS,
    strict=True,  # check 2: reject any column that is not expected
)


def validate_raw_data(df):
    """Checks 2-9: validate the raw data before splitting.

    lazy=True runs every check and raises one error that lists all failures.
    """
    return RAW_SCHEMA.validate(df, lazy=True)
