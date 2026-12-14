import pandas as pd
import pytest

from src.split_data import split_data


@pytest.fixture
def sample_data():
    """Create a sample heart failure dataset for testing."""
    return pd.DataFrame(
        {
            "age": range(1, 21),
            "anaemia": [0, 1] * 10,
            "creatinine_phosphokinase": range(100, 120),
            "DEATH_EVENT": [0] * 12 + [1] * 8,
            "time": range(50, 70),
        }
    )


def test_split_data_default_size(sample_data):
    """Test that the function creates an 80/20 split."""
    X_train, X_test, y_train, y_test = split_data(sample_data)

    # Check the split sizes
    assert len(X_train) == 16
    assert len(X_test) == 4
    assert len(y_train) == 16
    assert len(y_test) == 4

    # Check that target and follow-up time are excluded from predictors
    assert "DEATH_EVENT" not in X_train.columns
    assert "time" not in X_train.columns
    assert "DEATH_EVENT" not in X_test.columns
    assert "time" not in X_test.columns


def test_split_data_custom_size(sample_data):
    """Test that the function supports a custom test size."""
    X_train, X_test, y_train, y_test = split_data(sample_data, test_size=0.3)

    assert len(X_train) == 14
    assert len(X_test) == 6


def test_split_data_reproducibility(sample_data):
    """Test that using the same random seed produces the same split."""
    first_split = split_data(sample_data, random_state=42)
    second_split = split_data(sample_data, random_state=42)

    for first, second in zip(first_split, second_split):
        if isinstance(first, pd.DataFrame):
            pd.testing.assert_frame_equal(first, second)
        else:
            pd.testing.assert_series_equal(first, second)


def test_split_data_missing_required_column(sample_data):
    """Test that an error is raised when a required column is missing."""
    sample_data = sample_data.drop(columns=["DEATH_EVENT"])

    with pytest.raises(ValueError):
        split_data(sample_data)


def test_split_data_smallest_test_set(sample_data):
    """Edge: the smallest stratified test set has one patient per class."""
    X_train, X_test, y_train, y_test = split_data(sample_data, test_size=2)

    assert len(X_test) == 2
    assert sorted(y_test) == [0, 1]
