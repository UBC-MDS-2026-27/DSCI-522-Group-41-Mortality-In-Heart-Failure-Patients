"""Checks 10-11: correlations in the training data.

These checks only warn (they do not stop the script), because an unusual
correlation is a modelling concern, not broken data.
"""

import numpy as np
import pandera.pandas as pa

from .config import (
    MAX_FEATURE_FEATURE_CORRELATION,
    MAX_TARGET_FEATURE_CORRELATION,
    TARGET,
)

# ---------------------------------------------------------------------------
# 1. Rules for the custom checks
# ---------------------------------------------------------------------------


def target_feature_correlations(df):
    """Absolute correlation between the target and each feature."""
    correlations = df.corr()[TARGET].drop(TARGET)
    return correlations.abs()


def feature_feature_correlations(df):
    """Absolute correlation for each pair of features, each pair listed once."""
    correlations = df.drop(columns=TARGET).corr().abs()
    upper_triangle = np.triu(np.ones(correlations.shape, dtype=bool), k=1)
    return correlations.where(upper_triangle).stack().dropna()


def target_correlations_below_threshold(df):
    """Check 10: True if no feature is too strongly correlated with the target."""
    return (target_feature_correlations(df) < MAX_TARGET_FEATURE_CORRELATION).all()


def feature_correlations_below_threshold(df):
    """Check 11: True if no pair of features is too strongly correlated."""
    return (feature_feature_correlations(df) < MAX_FEATURE_FEATURE_CORRELATION).all()


# ---------------------------------------------------------------------------
# 2. The schema
# ---------------------------------------------------------------------------

CORRELATION_SCHEMA = pa.DataFrameSchema(
    checks=[
        pa.Check(
            target_correlations_below_threshold,
            error="Check 10 failed: a feature is too correlated with the target",
            raise_warning=True,
        ),
        pa.Check(
            feature_correlations_below_threshold,
            error="Check 11 failed: two features are too correlated with each other",
            raise_warning=True,
        ),
    ],
)


def validate_train_correlations(train_df):
    """Checks 10-11: warn about anomalous correlations in the training data.

    Run this on the training data only, after the split. The target must be
    numeric (0/1) so that its correlation with the features can be computed.
    """
    return CORRELATION_SCHEMA.validate(train_df)
