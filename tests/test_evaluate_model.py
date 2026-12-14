import numpy as np
import pandas as pd
import pytest
from sklearn.dummy import DummyClassifier
from sklearn.linear_model import LogisticRegression

from src.evaluate_model import evaluate_model

METRICS = ["Accuracy", "Precision", "Recall", "F1-score", "ROC-AUC"]


@pytest.fixture
def X():
    """Ten patients with one feature each: 0, 1, ..., 9."""
    return pd.DataFrame({"feature": range(10)})


@pytest.fixture
def y():
    """True outcome: the first 5 patients survive (0), the last 5 die (1)."""
    return pd.Series([0] * 5 + [1] * 5)


@pytest.fixture
def model(X, y):
    """A logistic regression trained on the data above."""
    return LogisticRegression().fit(X, y)


# ---------- Normal cases ----------


def test_result_has_all_metrics(model, X, y):
    result = evaluate_model(model, X, y, model_name="Logistic")

    assert list(result) == ["Model"] + METRICS
    assert result["Model"] == "Logistic"


def test_perfect_model_scores_one(model, X, y):
    result = evaluate_model(model, X, y)

    for metric in METRICS:
        assert result[metric] == pytest.approx(1.0)


# ---------- Edge cases ----------


def test_model_that_always_predicts_zero(X):
    # 8 patients survive and 2 die, but the dummy always says "survives"
    y = pd.Series([0] * 8 + [1] * 2)
    dummy = DummyClassifier(strategy="most_frequent").fit(X, y)

    result = evaluate_model(dummy, X, y)

    assert result["Accuracy"] == pytest.approx(0.8)
    assert result["Precision"] == 0.0
    assert result["Recall"] == 0.0
    assert result["ROC-AUC"] == pytest.approx(0.5)


def test_roc_auc_is_nan_without_scores(X, y):
    class OnlyPredict:
        """A model with predict but no probabilities."""

        def predict(self, X):
            return np.zeros(len(X), dtype=int)

    result = evaluate_model(OnlyPredict(), X, y)

    assert np.isnan(result["ROC-AUC"])


# ---------- Error cases ----------


def test_error_if_model_cannot_predict(X, y):
    with pytest.raises(TypeError, match="predict"):
        evaluate_model("not a model", X, y)


def test_error_if_X_is_not_a_dataframe(model, y):
    with pytest.raises(TypeError, match="DataFrame"):
        evaluate_model(model, [[1], [2]], y)


def test_error_if_X_and_y_differ_in_length(model, X, y):
    with pytest.raises(ValueError, match="differ in length"):
        evaluate_model(model, X, y.iloc[:-1])


def test_error_if_y_is_not_binary(model, X):
    y_with_a_two = pd.Series([0, 1, 2] * 3 + [0])

    with pytest.raises(ValueError, match="binary"):
        evaluate_model(model, X, y_with_a_two)
