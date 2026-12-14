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

# Files made by the EDA script
EDA_OUTPUTS = \
	results/figures/age_by_mortality.png \
	results/figures/age_distribution.png \
	results/figures/cpk_boxplot.png \
	results/figures/mortality_by_bp.png \
	results/figures/mortality_by_sex.png \
	results/figures/platelets_boxplot.png \
	results/figures/sex_distribution.png \
	results/figures/target_distribution.png \
	results/tables/mortality_by_bp.csv \
	results/tables/mortality_by_sex.csv \
	results/tables/summary_statistics.csv \
	results/tables/target_distribution.csv

# Files made by the model script
MODEL_OUTPUTS = \
	results/confusion_matrix.csv \
	results/confusion_matrix.png \
	results/cross_validation_results.csv \
	results/test_evaluation_results.csv \
	results/train_validation_results.csv

# Clean and split the raw dataset into training and test sets
# (&: means one run of the command makes all the files on the left)
$(TRAIN_DATA) $(TEST_DATA) &: $(RAW_DATA) scripts/02_clean_split_data.py src/split_data.py $(VALIDATION_CODE) Makefile
	uv run python scripts/02_clean_split_data.py

# Generate EDA figures and tables
$(EDA_OUTPUTS) &: $(TRAIN_DATA) scripts/03_eda.py Makefile
	uv run python scripts/03_eda.py \
		--training-data $(TRAIN_DATA) \
		--plot-to results/figures \
		--table-to results/tables

# Train and evaluate the classification models
$(MODEL_OUTPUTS) &: $(TRAIN_DATA) $(TEST_DATA) scripts/04_fit_evaluate_model.py $(MODEL_CODE) Makefile
	uv run python scripts/04_fit_evaluate_model.py \
		--train-input $(TRAIN_DATA) \
		--test-input $(TEST_DATA) \
		--output-dir results

# Render the report: it depends on every file it reads or shows
$(REPORT_HTML): $(REPORT_QMD) analysis/references.bib $(RAW_DATA) $(TRAIN_DATA) $(EDA_OUTPUTS) $(MODEL_OUTPUTS) Makefile
	QUARTO_PYTHON=$$(uv run which python) quarto render $(REPORT_QMD)

# Copy the rendered report into docs for GitHub Pages
$(PUBLISHED_REPORT): $(REPORT_HTML)
	mkdir -p docs
	cp $(REPORT_HTML) $(PUBLISHED_REPORT)

# Publish the report
.PHONY: publish
publish: $(PUBLISHED_REPORT)

# Remove everything the pipeline made; docs/ is kept for GitHub Pages
.PHONY: clean
clean:
	rm -rf data/raw data/processed results
	rm -f $(REPORT_HTML)
