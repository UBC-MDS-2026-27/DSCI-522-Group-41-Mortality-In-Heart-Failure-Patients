"""Expected values and thresholds used by the validation checks."""

TARGET = "DEATH_EVENT"

# Check 5 (data type) and check 7 (clinically plausible range) per column
NUMERIC_COLUMNS = {
    "age": (float, 18, 110),
    "creatinine_phosphokinase": (int, 1, 10_000),
    "ejection_fraction": (int, 5, 90),
    "platelets": (float, 10_000, 1_000_000),
    "serum_creatinine": (float, 0.1, 15),
    "serum_sodium": (int, 100, 160),
    "time": (int, 0, 365),
}

# Check 8: columns that only take the values 0 and 1
BINARY_COLUMNS = ["anaemia", "diabetes", "high_blood_pressure", "sex", "smoking"]

# Check 4: maximum share of missing values allowed in any column
MAX_MISSING_PROPORTION = 0.05

# Check 9: expected share of patients who died
MIN_DEATH_PROPORTION = 0.20
MAX_DEATH_PROPORTION = 0.45

# Checks 10-11: largest absolute correlation that is not considered anomalous
MAX_TARGET_FEATURE_CORRELATION = 0.9
MAX_FEATURE_FEATURE_CORRELATION = 0.8
