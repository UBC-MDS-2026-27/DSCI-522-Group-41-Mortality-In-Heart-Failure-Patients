import sys
import warnings

import numpy as np
import pandas as pd

sys.path.insert(0, "scripts")
from validation import check_file_format, validate_raw_data, validate_train_correlations

raw = pd.read_csv("data/raw/heart_failure_clinical_records_dataset.csv")


def expect_error(name, df, expected):
    try:
        validate_raw_data(df)
        print(f"NOT CAUGHT  {name}")
    except Exception as error:
        ok = expected in str(error)
        print(f"{'caught     ' if ok else 'CAUGHT, but different message'} {name}")


# Check 1: wrong file format
try:
    check_file_format("data/raw/not_a_csv.txt")
    print("NOT CAUGHT  1 file format")
except ValueError:
    print("caught      1 file format")

# Check 2: column names
expect_error("2 extra column", raw.assign(extra=1), "extra")
expect_error("2 missing column", raw.drop(columns=["age"]), "age")

# Check 3: empty observation
empty_row = pd.DataFrame([[np.nan] * raw.shape[1]], columns=raw.columns)
expect_error("3 empty row", pd.concat([raw, empty_row], ignore_index=True), "Check 3")

# Check 4: too much missingness
missing = raw.copy()
missing.loc[:29, "serum_creatinine"] = np.nan
expect_error("4 missingness", missing, "Check 4")

# Check 5: wrong data type
wrong_type = raw.copy()
wrong_type["serum_sodium"] = wrong_type["serum_sodium"].astype(str)
expect_error("5 data type", wrong_type, "serum_sodium")

# Check 6: duplicate observation
expect_error("6 duplicate", pd.concat([raw, raw.iloc[[0]]]), "Check 6")

# Check 7: outlier
outlier = raw.copy()
outlier.loc[0, "age"] = 500.0
expect_error("7 outlier", outlier, "age")

# Check 8: wrong category level
category = raw.copy()
category.loc[0, "sex"] = 2
expect_error("8 category", category, "sex")

# Check 9: target distribution
target = raw.copy()
target.loc[:199, "DEATH_EVENT"] = 1
expect_error("9 target distribution", target, "Check 9")

# Checks 10-11: correlations (these only warn)
train = raw.drop(columns="time").copy()
train["leak"] = train["DEATH_EVENT"]
train["age_copy"] = train["age"]
with warnings.catch_warnings(record=True) as caught:
    warnings.simplefilter("always")
    validate_train_correlations(train)
text = " ".join(str(w.message) for w in caught)
print("caught      10 target correlation" if "Check 10" in text else "NOT CAUGHT  10")
print("caught      11 feature correlation" if "Check 11" in text else "NOT CAUGHT  11")
