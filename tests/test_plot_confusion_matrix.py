
"""Tests for the confusion matrix plotting function."""

import pandas as pd
import pytest

from src.plot_confusion_matrix import plot_confusion_matrix


def test_saves_confusion_matrix_png(tmp_path):
    """Normal: save a valid 2-by-2 confusion matrix as a PNG."""
    cm_df = pd.DataFrame(
        [[36, 5], [11, 8]],
        index=["Actual Survived", "Actual Died"],
        columns=["Predicted Survived", "Predicted Died"],
    )
    output = tmp_path / "confusion_matrix.png"

    assert plot_confusion_matrix(cm_df, output) is None
    assert output.is_file()
    assert output.read_bytes().startswith(b"\x89PNG\r\n\x1a\n")


def test_accepts_string_path_and_creates_directory(tmp_path):
    """Normal: support a string path and create its parent folders."""
    cm_df = pd.DataFrame([[10, 2], [3, 9]])
    output = tmp_path / "figures" / "confusion_matrix.png"

    plot_confusion_matrix(cm_df, str(output))

    assert output.is_file()


def test_accepts_all_zero_counts(tmp_path):
    """Edge: a zero-count matrix is allowed."""
    cm_df = pd.DataFrame([[0, 0], [0, 0]])
    output = tmp_path / "zeros.png"

    plot_confusion_matrix(cm_df, output)

    assert output.is_file()


def test_rejects_wrong_shape(tmp_path):
    """Error: reject a matrix that is not 2-by-2."""
    cm_df = pd.DataFrame([[1, 2, 3], [4, 5, 6]])

    with pytest.raises(ValueError, match="exactly 2 rows and 2 columns"):
        plot_confusion_matrix(cm_df, tmp_path / "bad.png")


def test_rejects_negative_counts(tmp_path):
    """Error: reject negative confusion matrix counts."""
    cm_df = pd.DataFrame([[1, -1], [2, 3]])

    with pytest.raises(ValueError, match="cannot be negative"):
        plot_confusion_matrix(cm_df, tmp_path / "bad.png")


def test_rejects_non_dataframe(tmp_path):
    """Error: reject an input that is not a DataFrame."""
    with pytest.raises(TypeError, match="pandas DataFrame"):
        plot_confusion_matrix([[1, 2], [3, 4]], tmp_path / "bad.png")
