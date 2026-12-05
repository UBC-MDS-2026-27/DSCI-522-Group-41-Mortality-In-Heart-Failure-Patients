"""Prepare heart failure data and split it into training and test sets.

Read the raw CSV file, remove follow-up time from the predictors,
and save stratified training and test datasets.
"""

from pathlib import Path

import click
import pandas as pd
from sklearn.model_selection import train_test_split

from validate_data import (
    check_file_format,
    validate_raw_data,
    validate_train_correlations,
)


@click.command()
@click.option(
    "--input",
    "input_path",
    type=click.Path(exists=True, dir_okay=False, path_type=Path),
    default="data/raw/heart_failure_clinical_records_dataset.csv",
    show_default=True,
    help="Path to the raw input CSV file.",
)
@click.option(
    "--train-output",
    type=click.Path(dir_okay=False, path_type=Path),
    default="data/processed/train.csv",
    show_default=True,
    help="Path to save the training dataset.",
)
@click.option(
    "--test-output",
    type=click.Path(dir_okay=False, path_type=Path),
    default="data/processed/test.csv",
    show_default=True,
    help="Path to save the test dataset.",
)
@click.option(
    "--seed",
    type=int,
    default=522,
    show_default=True,
    help="Random seed for reproducible data splitting.",
)
def main(input_path: Path, train_output: Path, test_output: Path, seed: int):
    """Prepare and split the heart failure dataset."""

    # Check 1: file format, before reading the file
    check_file_format(input_path)

    # Load the raw dataset
    df = pd.read_csv(input_path)

    # Checks 2-9: validate the raw data
    df = validate_raw_data(df)

    # Check required columns
    required_columns = {"DEATH_EVENT", "time"}
    missing_columns = required_columns - set(df.columns)

    if missing_columns:
        raise ValueError(f"Missing required columns: {missing_columns}")

    # Inspect data quality without changing existing observations
    print(f"Missing values: {df.isna().sum().sum()}")
    print(f"Duplicate rows: {df.duplicated().sum()}")

    # Remove target and follow-up time from predictors
    X = df.drop(columns=["DEATH_EVENT", "time"])
    y = df["DEATH_EVENT"]

    # Stratified 80/20 train-test split
    X_train, X_test, y_train, y_test = train_test_split(
        X,
        y,
        test_size=0.2,
        stratify=y,
        random_state=seed,
    )

    # Combine predictors and target
    train_df = X_train.copy()
    train_df["DEATH_EVENT"] = y_train

    # Checks 10-11: correlations on the training data only
    validate_train_correlations(train_df)

    test_df = X_test.copy()
    test_df["DEATH_EVENT"] = y_test

    # Create output directories
    train_output.parent.mkdir(parents=True, exist_ok=True)
    test_output.parent.mkdir(parents=True, exist_ok=True)

    # Save processed datasets
    train_df.to_csv(train_output, index=False)
    test_df.to_csv(test_output, index=False)

    print(f"Training set: {train_df.shape}")
    print(f"Test set: {test_df.shape}")
    print(f"Saved training data to: {train_output}")
    print(f"Saved test data to: {test_output}")


if __name__ == "__main__":
    main()
