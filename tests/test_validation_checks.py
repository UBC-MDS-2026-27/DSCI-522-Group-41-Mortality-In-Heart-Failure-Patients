
import sys
import warnings

import numpy as np
import pandas as pd
import pytest

sys.path.insert(0, "scripts")

from validation import (
    check_file_format,
    validate_raw_data,
    validate_train_correlations,
)


@pytest.fixture(scope="module")
def raw():
    return pd.read_csv(
        "data/raw/heart_failure_clinical_records_dataset.csv"
    )


def assert_validation_error(df, expected):
    with pytest.raises(Exception, match=expected):
        validate_raw_data(df)


# Check 1: Wrong file format
def test_file_format():
    with pytest.raises(ValueError):
        check_file_format("data/raw/not_a_csv.txt")


# Check 2: Column names
def test_extra_column(raw):
    assert_validation_error(raw.assign(extra=1), "extra")


def test_missing_column(raw):
    assert_validation_error(raw.drop(columns=["age"]), "age")


# Check 3: Empty observation
def test_empty_row(raw):
    empty_row = pd.DataFrame(
        [[np.nan] * raw.shape[1]],
        columns=raw.columns,
    )
    df = pd.concat([raw, empty_row], ignore_index=True)

    assert_validation_error(df, "Check 3")


# Check 4: Too much missingness
def test_missingness(raw):
    missing = raw.copy()
    missing.loc[:29, "serum_creatinine"] = np.nan

    assert_validation_error(missing, "Check 4")


# Check 5: Wrong data type
def test_wrong_data_type(raw):
    wrong_type = raw.copy()
    wrong_type["serum_sodium"] = wrong_type["serum_sodium"].astype(str)

    assert_validation_error(wrong_type, "serum_sodium")


# Check 6: Duplicate observation
def test_duplicate_observation(raw):
    duplicated = pd.concat(
        [raw, raw.iloc[[0]]],
        ignore_index=True,
    )

    assert_validation_error(duplicated, "Check 6")


# Check 7: Outlier
def test_outlier(raw):
    outlier = raw.copy()
    outlier.loc[0, "age"] = 500.0

    assert_validation_error(outlier, "age")


# Check 8: Wrong category level
def test_wrong_category_level(raw):
    category = raw.copy()
    category.loc[0, "sex"] = 2

    assert_validation_error(category, "sex")


# Check 9: Target distribution
def test_target_distribution(raw):
    target = raw.copy()
    target.loc[:199, "DEATH_EVENT"] = 1

    assert_validation_error(target, "Check 9")


@pytest.fixture
def correlation_warnings(raw):
    train = raw.drop(columns="time").copy()
    train["leak"] = train["DEATH_EVENT"]
    train["age_copy"] = train["age"]

    with warnings.catch_warnings(record=True) as caught:
        warnings.simplefilter("always")
        validate_train_correlations(train)

    return " ".join(str(w.message) for w in caught)


# Check 10: Target correlation
def test_target_correlation(correlation_warnings):
    assert "Check 10" in correlation_warnings


# Check 11: Feature correlation
def test_feature_correlation(correlation_warnings):
    assert "Check 11" in correlation_warnings
