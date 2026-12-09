import numpy as np
import pandas as pd
from sklearn.metrics import (
    accuracy_score,
    f1_score,
    precision_score,
    recall_score,
    roc_auc_score,
)


def _validate_inputs(model, X, y, model_name):
    """Raise a clear error if any input of evaluate_model is invalid."""
    if not hasattr(model, "predict"):
        raise TypeError("model must have a 'predict' method.")
    if not isinstance(X, pd.DataFrame):
        raise TypeError("X must be a pandas DataFrame.")
    if not isinstance(model_name, str):
        raise TypeError("model_name must be a string.")
    if X.empty:
        raise ValueError("X must not be empty.")
    if len(X) != len(y):
        raise ValueError(f"X and y differ in length: {len(X)} vs {len(y)}.")
    if set(pd.Series(y).unique()) != {0, 1}:
        raise ValueError("y must be binary (0 and 1) with both classes present.")


def _get_scores(model, X):
    """Return probability-like scores for the positive class, or None."""
    if hasattr(model, "predict_proba"):
        return model.predict_proba(X)[:, 1]
    if hasattr(model, "decision_function"):
        return model.decision_function(X)
    return None


def evaluate_model(model, X, y, model_name="Model"):
    """Calculate accuracy, precision, recall, F1-score and ROC-AUC.

    Parameters
    ----------
    model : estimator
        Fitted classifier with a ``predict`` method.
    X : pandas.DataFrame
        Predictors.
    y : pandas.Series
        True binary target (0 and 1).
    model_name : str, default="Model"
        Label stored in the ``Model`` entry of the result.

    Returns
    -------
    dict
        Keys: Model, Accuracy, Precision, Recall, F1-score, ROC-AUC.
        ROC-AUC is ``nan`` if the model cannot output scores.

    Raises
    ------
    TypeError
        If model, X or model_name has the wrong type.
    ValueError
        If X is empty, X and y differ in length, or y is not binary.
    """
    _validate_inputs(model, X, y, model_name)

    y_pred = model.predict(X)
    scores = _get_scores(model, X)

    return {
        "Model": model_name,
        "Accuracy": accuracy_score(y, y_pred),
        "Precision": precision_score(y, y_pred, zero_division=0),
        "Recall": recall_score(y, y_pred, zero_division=0),
        "F1-score": f1_score(y, y_pred, zero_division=0),
        "ROC-AUC": np.nan if scores is None else roc_auc_score(y, scores),
    }
