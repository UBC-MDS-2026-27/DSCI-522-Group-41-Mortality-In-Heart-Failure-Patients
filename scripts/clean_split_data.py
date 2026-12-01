"""Prepare heart failure data and split it into training and test sets.

Read the raw CSV file, remove follow-up time from the predictors,
and save stratified training and test datasets.
"""

import argparse
from pathlib import Path

import pandas as pd
from sklearn.model_selection import train_test_split


def main():
    """Prepare and split the heart failure dataset."""
    parser = argparse.ArgumentParser(
        description="Clean and split heart failure patient data."
    )

    parser.add_argument(
        "--input",
        type=Path,
        default=Path("data/raw/heart_failure_clinical_records_dataset.csv"),
        help="Path to the raw input CSV file.",
    )

    parser.add_argument(
        "--train-output",
        type=Path,
        default=Path("data/processed/train.csv"),
        help="Path to save the training dataset.",
    )

    parser.add_argument(
        "--test-output",
        type=Path,
        default=Path("data/processed/test.csv"),
        help="Path to save the test dataset.",
    )

    parser.add_argument(
        "--seed",
        type=int,
        default=522,
        help="Random seed for reproducible data splitting.",
    )

    args = parser.parse_args()

    # Load the raw dataset
    df = pd.read_csv(args.input)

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
        random_state=args.seed,
    )

    # Combine predictors and target
    train_df = X_train.copy()
    train_df["DEATH_EVENT"] = y_train

    test_df = X_test.copy()
    test_df["DEATH_EVENT"] = y_test

    # Create output directories
    args.train_output.parent.mkdir(parents=True, exist_ok=True)
    args.test_output.parent.mkdir(parents=True, exist_ok=True)

    # Save processed datasets
    train_df.to_csv(args.train_output, index=False)
    test_df.to_csv(args.test_output, index=False)

    print(f"Training set: {train_df.shape}")
    print(f"Test set: {test_df.shape}")
    print(f"Saved training data to: {args.train_output}")
    print(f"Saved test data to: {args.test_output}")


if __name__ == "__main__":
    main()
