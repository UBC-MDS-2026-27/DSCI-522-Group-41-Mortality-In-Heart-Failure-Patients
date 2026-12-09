# Predicting Mortality in Heart Failure Patients from Clinical Records

**Authors:** Linda Arthur, Luis Mario, Yunpeng Xie

**Rendered report:** [View the report](https://ubc-mds-2026-27.github.io/DSCI-522-Group-41-Mortality-In-Heart-Failure-Patients/)

## Summary

In this project, we ask whether we can predict if a patient with heart failure
will die during the follow-up period from routinely collected clinical
measurements, such as age, ejection fraction, serum creatinine, serum sodium,
blood pressure and anaemia. We use the
[Heart Failure Clinical Records data set](https://archive.ics.uci.edu/dataset/519/heart+failure+clinical+records)
from the UCI Machine Learning Repository, which contains the medical records
of 299 patients with advanced heart failure (NYHA class III or IV) treated at a
hospital in Faisalabad, Pakistan, in 2015. Of these patients, 96 (about 32%)
died during follow-up. We exclude follow-up time as a predictor because it is
directly linked to the outcome and would leak information about the target.
A model like this could help clinicians identify the patients at greatest risk
so they can be prioritized for closer follow-up and treatment.

We trained a logistic regression model and compared it with a baseline model
that always predicts survival. On the held-out test set, our model achieved an
accuracy of 73.3% and a recall of 42.1%, correctly identifying 8 of the 19
patients who died. Although it performs better than the baseline, it misses
most patients who died, so it is not reliable enough to guide clinical
decisions on its own. Because the data come from 299 patients with advanced
disease at a single hospital, our results may not generalize to patients with
milder heart failure or to other populations.

## How to run the analysis

The analysis runs inside a Docker container, so you do not need to install
Python, uv or Quarto yourself. These steps work on both macOS and Windows.

### 1. Install Docker and clone the repository

Install [Docker Desktop](https://www.docker.com/products/docker-desktop/) and
make sure it is running. Then clone this repository and move into its folder:

```bash
git clone https://github.com/UBC-MDS-2026-27/DSCI-522-Group-41-Mortality-In-Heart-Failure-Patients.git
cd DSCI-522-Group-41-Mortality-In-Heart-Failure-Patients
```

### 2. Create an ssh key

The container expects an ssh public key at `~/.ssh/id_ed25519.pub`. Check
whether you already have one by running `ls ~/.ssh/id_ed25519.pub`. If the file
is not found, create a key with the command below and press Enter at every
prompt to accept the defaults:

```bash
ssh-keygen -t ed25519
```

If you skip this step, Docker creates a folder named `id_ed25519.pub` in
place of the file and the container will not start correctly.

### 3. Download the container image

From the project folder, download the image listed in `docker-compose.yml`:

```bash
docker compose pull
```

The image is about 1.5 GB, so the first download can take a few minutes.

### 4. Run the analysis scripts

The analysis is divided into Python scripts that run in order inside the Docker container. Each script reads the files written by the previous step and saves the files needed by the next one. Run every command from the project folder. Each command is written on a single line so that it works in the macOS Terminal, Git Bash and Windows PowerShell.

#### 4a. Download the dataset

The `01_download_data.py` script downloads the Heart Failure Clinical Records data set from the UCI Machine Learning Repository and saves it in `data/raw/`.

```bash
docker compose run --rm analysis-env uv run python scripts/01_download_data.py --url https://archive.ics.uci.edu/ml/machine-learning-databases/00519/heart_failure_clinical_records_dataset.csv --write-to data/raw/heart_failure_clinical_records_dataset.csv
```

#### 4b. Validate, clean and split the data

The `02_clean_split_data.py` script reads the raw data and validates it with pandera before using it. It stops with an error if the file format, column names, data types, value ranges, categories, missing values, duplicate rows or share of deaths are not as expected. It then removes follow-up time from the predictors and splits the data into stratified training and test sets, which it saves in `data/processed/`. After the split, it prints a warning if any features are unusually correlated with the target or with each other in the training data. The `--seed` argument makes the split reproducible.

```bash
docker compose run --rm analysis-env uv run python scripts/02_clean_split_data.py --input data/raw/heart_failure_clinical_records_dataset.csv --train-output data/processed/train.csv --test-output data/processed/test.csv --seed 522
```

#### 4c. Explore the training data

The `03_eda.py` script reads the training data and creates the exploratory figures and summary tables used in the report. It saves the figures as `.png` files in `results/figures/` and the tables as `.csv` files in `results/tables/`.

```bash
docker compose run --rm analysis-env uv run python scripts/03_eda.py --training-data data/processed/train.csv --plot-to results/figures --table-to results/tables
```

#### 4d. Train and evaluate the models

The `04_fit_evaluate_model.py` script reads the processed training and test datasets, trains a logistic regression model and a dummy classifier, and evaluates their performance. It uses stratified five-fold cross-validation on the training data and evaluates the logistic regression model on the held-out test set. The script saves the cross-validation results, the training and validation scores, test evaluation metrics, and confusion matrix in the `results/` directory.

```bash
docker compose run --rm analysis-env uv run python scripts/04_fit_evaluate_model.py --train-input data/processed/train.csv --test-input data/processed/test.csv --output-dir results --seed 522
```

The script generates `results/cross_validation_results.csv`, `results/train_validation_results.csv`, `results/test_evaluation_results.csv`, `results/confusion_matrix.csv`, and `results/confusion_matrix.png`.

### 5. Render the report

From the project folder, run:

```bash
docker compose run --rm analysis-env uv run quarto render analysis/mortality_in_heart_failure_patients.qmd
```

This command starts the container, renders the report inside it and saves the
result to `analysis/mortality_in_heart_failure_patients.html` in your project
folder.

### 6. Stopping the container

The `--rm` flag in the commands above removes the container as soon as each
step finishes, so there is nothing left to stop. If you instead
started the container in the background with `docker compose up -d`, stop it
with `docker compose down` when you are done.

If you want to change the analysis or work inside the container, see
[CONTRIBUTING.md](CONTRIBUTING.md).

## Running the tests

The `tests/` folder contains unit tests for the data validation checks and the
model functions. From the project folder, run:

```bash
docker compose run --rm analysis-env uv run pytest
```

## Dependencies

The analysis runs in a Docker image published on
[Docker Hub](https://hub.docker.com/r/itsluismario/dsci-522-group-41-mortality-in-heart-failure-patients),
which contains Python, uv, Quarto and every package the project uses. The
Python packages and their versions are pinned in [`pyproject.toml`](pyproject.toml)
and [`uv.lock`](uv.lock).

## Licenses

The code in this repository is licensed under the MIT License, and the report
is licensed under the Creative Commons Attribution-NonCommercial-NoDerivatives
4.0 International License (CC BY-NC-ND 4.0). See [`LICENSE.md`](LICENSE.md)
for the full text.

## Use of generative AI

We used Claude (Anthropic) to assist with drafting and organizing the initial structure of this README. Specifically, we used it to:

- Suggest an initial README outline and section organization.
- Improve the clarity and wording of selected descriptions.
- Suggest ways to organize the project setup instructions and explain the workflow.

The team reviewed the suggestions, made edits, and verified the final content against the actual project structure and implementation. Claude was used as a writing assistant; decisions about the project, its methodology, and its implementation were made by team members.

All team members remain responsible for the accuracy and final content of this README