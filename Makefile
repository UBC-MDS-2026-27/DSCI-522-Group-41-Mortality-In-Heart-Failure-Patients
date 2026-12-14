.DEFAULT_GOAL := all
# Project data and report paths
RAW_DATA = data/raw/heart_failure_clinical_records_dataset.csv
TRAIN_DATA = data/processed/train.csv
TEST_DATA = data/processed/test.csv

REPORT_QMD = analysis/mortality_in_heart_failure_patients.qmd
REPORT_HTML = analysis/mortality_in_heart_failure_patients.html
PUBLISHED_REPORT = docs/index.html

# Python modules that the scripts import
VALIDATION_CODE = $(wildcard scripts/validation/*.py)
MODEL_CODE = src/evaluate_model.py src/plot_confusion_matrix.py

# Run the complete pipeline and publish the report
.PHONY: all
all: publish

# Download the raw dataset only when needed
$(RAW_DATA): scripts/01_download_data.py
	mkdir -p data/raw
	uv run python scripts/01_download_data.py \
		--url https://archive.ics.uci.edu/ml/machine-learning-databases/00519/heart_failure_clinical_records_dataset.csv \
		--write-to $(RAW_DATA)

# Clean and split the raw dataset into training and test sets
data/processed/.split.stamp: $(RAW_DATA) scripts/02_clean_split_data.py src/split_data.py $(VALIDATION_CODE) Makefile
	mkdir -p data/processed
	uv run python scripts/02_clean_split_data.py
	touch $@

# Generate EDA figures and tables
results/.eda.stamp: data/processed/.split.stamp scripts/03_eda.py Makefile
	uv run python scripts/03_eda.py \
		--training-data $(TRAIN_DATA) \
		--plot-to results/figures \
		--table-to results/tables
	touch $@

# Train and evaluate the classification models
results/.model.stamp: data/processed/.split.stamp scripts/04_fit_evaluate_model.py $(MODEL_CODE) Makefile
	uv run python scripts/04_fit_evaluate_model.py \
		--train-input $(TRAIN_DATA) \
		--test-input $(TEST_DATA) \
		--output-dir results
	touch $@

# Render the Quarto report after EDA and model results are ready
$(REPORT_HTML): $(REPORT_QMD) analysis/references.bib results/.eda.stamp results/.model.stamp Makefile
	QUARTO_PYTHON=$$(uv run which python) quarto render $(REPORT_QMD)

# Copy the rendered report into docs for GitHub Pages
$(PUBLISHED_REPORT): $(REPORT_HTML)
	mkdir -p docs
	cp $(REPORT_HTML) $(PUBLISHED_REPORT)

# Publish the report
.PHONY: publish
publish: $(PUBLISHED_REPORT)

# Remove generated pipeline outputs while preserving docs and raw data
.PHONY: clean
clean:
	rm -rf data/processed results
	rm -f $(REPORT_HTML)
