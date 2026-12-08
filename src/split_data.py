import pandas as pd
from sklearn.model_selection import train_test_split


def split_data(df, test_size=0.2, random_state=522):
    """Split the heart failure dataset into stratified training and test sets.

    Separates the predictors from the target variable and excludes the
    follow-up time column from the predictors.

    Parameters
    ----------
    df : pandas.DataFrame
        Validated heart failure dataset containing DEATH_EVENT and time.
    test_size : float, default=0.2
        Proportion of observations assigned to the test set.
    random_state : int, default=522
        Random seed used to ensure reproducibility.

    Returns
    -------
    X_train : pandas.DataFrame
        Training predictors.
    X_test : pandas.DataFrame
        Testing predictors.
    y_train : pandas.Series
        Training target values.
    y_test : pandas.Series
        Testing target values.
    """
    # Check that the input is a pandas DataFrame
    if not isinstance(df, pd.DataFrame):
        raise TypeError("Input must be a pandas DataFrame.")

    # Check that required columns exist
    required_columns = ["DEATH_EVENT", "time"]
    missing_columns = [
        column for column in required_columns if column not in df.columns
    ]

    if missing_columns:
        raise ValueError(
            f"Missing required columns: {missing_columns}"
        )

    # Separate predictors and target
    X = df.drop(columns=["DEATH_EVENT", "time"])
    y = df["DEATH_EVENT"]

    # Perform stratified train-test split
    X_train, X_test, y_train, y_test = train_test_split(
        X,
        y,
        test_size=test_size,
        stratify=y,
        random_state=random_state,
    )

    return X_train, X_test, y_train, y_test