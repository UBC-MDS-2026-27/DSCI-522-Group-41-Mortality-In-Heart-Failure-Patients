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

The container also reads your Git settings from `~/.gitconfig`. Check that the
file exists by running `ls ~/.gitconfig`. If it is not found, create it with:

```bash
git config --global user.name "Your Name"
git config --global user.email "you@example.com"
```

### 3. Download the container image

From the project folder, download the image listed in `docker-compose.yml`:

```bash
docker compose pull
```

The image is about 1.5 GB, so the first download can take a few minutes.

Run all commands in Sections 4–8 from the root directory of the cloned project (the directory containing Makefile and docker-compose.yml), unless otherwise stated.

### 4. Run the analysis scripts

The project includes a Makefile that automates the complete analysis workflow. It handles:

- Downloading the raw dataset.
- Validating, cleaning and splitting the data.
- Generating exploratory data analysis figures and tables.
- Training and evaluating the classification models.
- Rendering the Quarto report.
- Publishing the rendered report to docs/index.html.

To execute the complete pipeline, run:

```bash
docker compose run --rm analysis-env make all
```

The Makefile tracks file dependencies and only reruns steps when their required inputs have changed or outputs are missing. This avoids unnecessary execution when the existing outputs are up to date.


### 5. Publish the report

The publish target renders and copies the report to docs/index.html when its dependencies need updating.

From the project folder, run:

```bash
docker compose run --rm analysis-env make publish
```

The published report is saved at docs/index.html.

#### Open the rendered report

The pipeline saves a copy of the rendered report to `docs/index.html`.
To open it in your default browser, run one of these commands from the project
root, in a terminal on your computer (not inside the Docker container):

macOS:

```bash
open docs/index.html
```

Windows (PowerShell or Command Prompt):

```powershell
start docs\index.html
```

Linux:

```bash
xdg-open docs/index.html
```

### 6. Clean generated outputs

To remove the downloaded data, the processed data, the analysis results and the rendered report while keeping docs/, run:

```bash
docker compose run --rm analysis-env make clean
```

To regenerate the complete pipeline after cleaning, run:

```bash
docker compose run --rm analysis-env make all
```


### 7. Running the tests

The `tests/` folder contains unit tests for data validation, data splitting, model evaluation, and confusion matrix plotting.

Some tests read the raw data, so run `make all` first. Then run the tests inside the Docker environment:

```bash
docker compose run --rm analysis-env uv run python -m pytest
```

### 8. Stopping the container

The --rm flag removes the container after each command finishes, so there is nothing left to stop.

If you instead started the container in the background using docker compose up -d, stop it with:

```bash 
docker compose down
```

For information about contributing to the project or modifying the analysis, see CONTRIBUTING.md.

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

All team members remain responsible for the accuracy and final content of this README.