"""
Exploratory data analysis for the heart failure training data.

Reads the processed training set, then saves the EDA figures (.png)
and summary tables (.csv) used in the report.

Example:
    python scripts/03_eda.py \
        --training-data data/processed/train.csv \
        --plot-to results/figures \
        --table-to results/tables
"""

from pathlib import Path

import click
import matplotlib

matplotlib.use("Agg")  # save figures without a screen (needed in Docker)
import matplotlib.pyplot as plt
import pandas as pd
import seaborn as sns

PLOT_COLOR = "teal"


def save_figure(path):
    """Tidy the layout, save the current figure as .png, and close it."""
    plt.tight_layout()
    plt.savefig(path, dpi=150)
    plt.close()


@click.command()
@click.option(
    "--training-data",
    type=click.Path(exists=True, dir_okay=False, path_type=Path),
    required=True,
    help="Path to the processed training data CSV (e.g. data/processed/train.csv).",
)
@click.option(
    "--plot-to",
    type=click.Path(file_okay=False, path_type=Path),
    required=True,
    help="Folder where the EDA figures (.png) are saved (e.g. results/figures).",
)
@click.option(
    "--table-to",
    type=click.Path(file_okay=False, path_type=Path),
    required=True,
    help="Folder where the EDA tables (.csv) are saved (e.g. results/tables).",
)
def main(training_data, plot_to, table_to):
    """Create EDA figures and tables from the training data."""
    plot_to.mkdir(parents=True, exist_ok=True)
    table_to.mkdir(parents=True, exist_ok=True)

    train_df = pd.read_csv(training_data)

    # ---------- Tables ----------
    train_df.describe().round(2).to_csv(table_to / "summary_statistics.csv")

    target_counts = (
        train_df["DEATH_EVENT"]
        .value_counts()
        .rename_axis("DEATH_EVENT")
        .reset_index(name="count")
    )
    target_counts["percent"] = (
        target_counts["count"] / target_counts["count"].sum() * 100
    ).round(1)
    target_counts.to_csv(table_to / "target_distribution.csv", index=False)

    mortality_by_sex = (
        train_df.groupby("sex")["DEATH_EVENT"]
        .mean()
        .round(3)
        .reset_index(name="mortality_proportion")
    )
    mortality_by_sex.to_csv(table_to / "mortality_by_sex.csv", index=False)

    mortality_by_bp = (
        train_df.groupby("high_blood_pressure")["DEATH_EVENT"]
        .mean()
        .round(3)
        .reset_index(name="mortality_proportion")
    )
    mortality_by_bp.to_csv(table_to / "mortality_by_bp.csv", index=False)

    # ---------- Figures ----------
    # Target distribution
    plt.figure(figsize=(7, 4))
    sns.countplot(data=train_df, x="DEATH_EVENT", color=PLOT_COLOR)
    plt.title("Distribution of Mortality Outcomes")
    plt.xlabel("Death Event (0 = Survived, 1 = Died)")
    plt.ylabel("Number of Patients")
    plt.xticks([0, 1], ["Survived", "Died"])
    save_figure(plot_to / "target_distribution.png")

    # Outliers: CPK and platelets
    plt.figure(figsize=(7, 4))
    sns.boxplot(data=train_df, x="creatinine_phosphokinase", color=PLOT_COLOR)
    plt.title("Distribution of Creatinine Phosphokinase (CPK)")
    plt.xlabel("Creatinine Phosphokinase")
    save_figure(plot_to / "cpk_boxplot.png")

    plt.figure(figsize=(7, 4))
    sns.boxplot(data=train_df, x="platelets", color=PLOT_COLOR)
    plt.title("Distribution of Platelet Counts")
    plt.xlabel("Platelets")
    save_figure(plot_to / "platelets_boxplot.png")

    # Age distribution
    plt.figure(figsize=(7, 4))
    sns.histplot(data=train_df, x="age", bins=15, color=PLOT_COLOR)
    plt.title("Age Distribution of Heart Failure Patients")
    plt.xlabel("Age (years)")
    plt.ylabel("Number of Patients")
    save_figure(plot_to / "age_distribution.png")

    # Sex distribution
    plt.figure(figsize=(7, 4))
    sns.countplot(data=train_df, x="sex", color=PLOT_COLOR)
    plt.title("Distribution of Patients by Sex")
    plt.xlabel("Sex (0 = Female, 1 = Male)")
    plt.ylabel("Number of Patients")
    plt.xticks([0, 1], ["Female", "Male"])
    save_figure(plot_to / "sex_distribution.png")

    # Age by mortality outcome
    plt.figure(figsize=(7, 4))
    sns.boxplot(data=train_df, x="DEATH_EVENT", y="age", color=PLOT_COLOR)
    plt.title("Age Distribution by Mortality Outcome")
    plt.xlabel("Mortality Outcome")
    plt.ylabel("Age (years)")
    plt.xticks([0, 1], ["Survived", "Died"])
    save_figure(plot_to / "age_by_mortality.png")

    # Mortality proportion by sex
    plt.figure(figsize=(7, 4))
    sns.barplot(
        data=mortality_by_sex, x="sex", y="mortality_proportion", color=PLOT_COLOR
    )
    plt.title("Mortality Proportion by Sex")
    plt.xlabel("Sex (0 = Female, 1 = Male)")
    plt.ylabel("Proportion Who Died")
    plt.xticks([0, 1], ["Female", "Male"])
    save_figure(plot_to / "mortality_by_sex.png")

    # Mortality proportion by high blood pressure
    plt.figure(figsize=(7, 4))
    sns.barplot(
        data=mortality_by_bp,
        x="high_blood_pressure",
        y="mortality_proportion",
        color=PLOT_COLOR,
    )
    plt.title("Mortality Proportion by High Blood Pressure Status")
    plt.xlabel("High Blood Pressure (0 = No, 1 = Yes)")
    plt.ylabel("Proportion Who Died")
    plt.xticks([0, 1], ["No", "Yes"])
    save_figure(plot_to / "mortality_by_bp.png")

    click.echo(f"Figures saved to {plot_to}, tables saved to {table_to}")


if __name__ == "__main__":
    main()
