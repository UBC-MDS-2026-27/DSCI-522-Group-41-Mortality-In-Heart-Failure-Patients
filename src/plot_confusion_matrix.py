
"""Create a confusion matrix visualization for a binary classifier."""

from pathlib import Path

import matplotlib.pyplot as plt
import pandas as pd
import seaborn as sns


def plot_confusion_matrix(cm_df: pd.DataFrame, output_path: str | Path) -> None:
    """Save a labeled 2-by-2 confusion matrix as a PNG heatmap.

    Parameters
    ----------
    cm_df : pd.DataFrame
        A 2-by-2 table of non-negative integer counts. Its row and column
        labels are used as the actual and predicted class labels.
    output_path : str or pathlib.Path
        Path at which to save the PNG image. Parent folders are created
        if necessary.

    Returns
    -------
    None
        Saves the figure to output_path instead of returning it.

    Raises
    ------
    TypeError
        If cm_df is not a DataFrame, contains missing or non-integer
        counts, or if output_path is not a string or Path.
    ValueError
        If cm_df is not 2-by-2, contains negative counts, or if
        output_path is empty.
    """
    if not isinstance(cm_df, pd.DataFrame):
        raise TypeError("cm_df must be a pandas DataFrame.")

    if cm_df.shape != (2, 2):
        raise ValueError("cm_df must have exactly 2 rows and 2 columns.")

    if cm_df.isna().any().any() or not all(
        pd.api.types.is_integer_dtype(dtype) for dtype in cm_df.dtypes
    ):
        raise TypeError("cm_df must contain non-missing integer counts.")

    if (cm_df.to_numpy() < 0).any():
        raise ValueError("cm_df counts cannot be negative.")

    if not isinstance(output_path, (str, Path)):
        raise TypeError("output_path must be a string or Path.")

    if not str(output_path).strip():
        raise ValueError("output_path cannot be empty.")

    output_path = Path(output_path)
    output_path.parent.mkdir(parents=True, exist_ok=True)

    fig, ax = plt.subplots(figsize=(6, 4))

    try:
        sns.heatmap(
            cm_df,
            annot=True,
            fmt="d",
            cmap="Blues",
            ax=ax,
        )

        ax.set_title("Logistic Regression Confusion Matrix")
        ax.set_xlabel("Predicted Outcome")
        ax.set_ylabel("Actual Outcome")

        fig.tight_layout()
        fig.savefig(output_path, dpi=300, bbox_inches="tight")
    finally:
        plt.close(fig)
