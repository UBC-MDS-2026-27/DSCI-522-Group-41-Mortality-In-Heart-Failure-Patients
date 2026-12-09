"""
Train and evaluate heart failure mortality prediction models.

Read the processed training and test datasets, fit classification
models, and save evaluation results and visualizations.

Arguments:
    --train-input: Path to the training CSV file.
    --test-input: Path to the test CSV file.
    --output-dir: Directory for saving evaluation results.
    --seed: Random seed for reproducibility.
"""

import os
import sys
from pathlib import Path

sys.path.append(os.path.join(os.path.dirname(__file__), ".."))

import click
import pandas as pd

from sklearn.dummy import DummyClassifier
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import (
    accuracy_score,
    confusion_matrix,
    f1_score,
    precision_score,
    recall_score,
    roc_auc_score,
)
from sklearn.model_selection import StratifiedKFold, cross_validate
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import StandardScaler

from src.plot_confusion_matrix import plot_confusion_matrix


@click.command()
@click.option(
    "--train-input",
    type=click.Path(exists=True, dir_okay=False, path_type=Path),
    default="data/processed/train.csv",
    show_default=True,
    help="Path to the training CSV file.",
)
@click.option(
    "--test-input",
    type=click.Path(exists=True, dir_okay=False, path_type=Path),
    default="data/processed/test.csv",
    show_default=True,
    help="Path to the test CSV file.",
)
@click.option(
    "--output-dir",
    type=click.Path(file_okay=False, path_type=Path),
    default="results",
    show_default=True,
    help="Directory for saving evaluation outputs.",
)
@click.option(
    "--seed",
    type=int,
    default=522,
    show_default=True,
    help="Random seed for reproducibility.",
)
def main(train_input, test_input, output_dir, seed):
    """Train models and evaluate their performance."""

    train_df = pd.read_csv(train_input)
    test_df = pd.read_csv(test_input)

    # Create output directory
    output_dir.mkdir(parents=True, exist_ok=True)

    X_train = train_df.drop(columns=["DEATH_EVENT"])
    y_train = train_df["DEATH_EVENT"]

    X_test = test_df.drop(columns=["DEATH_EVENT"])
    y_test = test_df["DEATH_EVENT"]

    # Define the baseline model
    dummy_model = DummyClassifier(strategy="most_frequent")

    # Define the logistic regression model
    logistic_model = make_pipeline(
        StandardScaler(),
        LogisticRegression(max_iter=1000, random_state=seed),
    )

    # Train both models using the training data
    dummy_model.fit(X_train, y_train)
    logistic_model.fit(X_train, y_train)

    click.echo("Both models have been successfully trained.")

    # Define stratified 5-fold cross-validation
    cv = StratifiedKFold(
        n_splits=5,
        shuffle=True,
        random_state=seed,
    )

    # Store models for comparison
    models = {
        "Dummy Classifier": dummy_model,
        "Logistic Regression": logistic_model,
    }

    # Evaluate models using cross-validation
    results = []

    for name, model in models.items():
        scores = cross_validate(
            model,
            X_train,
            y_train,
            cv=cv,
            scoring=["accuracy", "precision", "recall", "f1", "roc_auc"],
        )

        results.append(
            {
                "Model": name,
                "Accuracy": scores["test_accuracy"].mean(),
                "Precision": scores["test_precision"].mean(),
                "Recall": scores["test_recall"].mean(),
                "F1-score": scores["test_f1"].mean(),
                "ROC-AUC": scores["test_roc_auc"].mean(),
            }
        )

    results_df = pd.DataFrame(results)

    click.echo("\nCross-validation results:")
    click.echo(results_df.round(3).to_string(index=False))

    # Save cross-validation results
    results_df.to_csv(
        output_dir / "cross_validation_results.csv",
        index=False,
    )

    click.echo("Cross-validation results saved successfully.")

    # Evaluate logistic regression on the test dataset
    test_pred = logistic_model.predict(X_test)
    test_prob = logistic_model.predict_proba(X_test)[:, 1]

    # Calculate test evaluation metrics
    test_metrics = {
        "Model": "Logistic Regression",
        "Accuracy": accuracy_score(y_test, test_pred),
        "Precision": precision_score(y_test, test_pred, zero_division=0),
        "Recall": recall_score(y_test, test_pred, zero_division=0),
        "F1-score": f1_score(y_test, test_pred, zero_division=0),
        "ROC-AUC": roc_auc_score(y_test, test_prob),
    }

    # Convert metrics into a DataFrame
    test_results_df = pd.DataFrame([test_metrics])

    click.echo("\nFinal test-set results:")
    click.echo(test_results_df.round(3).to_string(index=False))

    # Save test evaluation results
    test_results_df.to_csv(
        output_dir / "test_evaluation_results.csv",
        index=False,
    )

    # Generate confusion matrix
    cm = confusion_matrix(y_test, test_pred)

    # Create a DataFrame for the confusion matrix
    cm_df = pd.DataFrame(
        cm,
        index=["Actual Survived", "Actual Died"],
        columns=["Predicted Survived", "Predicted Died"],
    )

    # Save confusion matrix as CSV
    cm_df.to_csv(output_dir / "confusion_matrix.csv")

    # Plot and save confusion matrix
    plot_confusion_matrix(cm_df, output_dir / "confusion_matrix.png")

    click.echo("Confusion matrix saved successfully.")


if __name__ == "__main__":
    main()
