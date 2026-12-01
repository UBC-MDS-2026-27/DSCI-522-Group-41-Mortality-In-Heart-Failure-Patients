
"""
Download the Heart Failure Clinical Records dataset
from the UCI Machine Learning Repository.

Arguments:
    --url: URL of the dataset to download.
    --write-to: File path where the downloaded dataset will be saved.
"""

import click
import pandas as pd
from pathlib import Path


@click.command()
@click.option(
    "--url",
    required=True,
    help="URL of the dataset to download."
)
@click.option(
    "--write-to",
    required=True,
    type=click.Path(path_type=Path),
    help="Output path for the downloaded CSV file."
)
def main(url, write_to):
    """Download the dataset and save it as a CSV file."""

    # Create the output directory if it does not exist
    write_to.parent.mkdir(parents=True, exist_ok=True)

    # Download the dataset
    df = pd.read_csv(url)

    # Save the dataset
    df.to_csv(write_to, index=False)

    click.echo(f"Dataset successfully downloaded to: {write_to}")


if __name__ == "__main__":
    main()
