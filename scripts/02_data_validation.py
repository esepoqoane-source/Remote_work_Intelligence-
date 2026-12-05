"""
02_data_validation.py
Validation checks for the cleaned Remote Work Survey datasets.

Run:
    python scripts/02_data_validation.py

The script checks structural integrity and reports missingness without
imputing or deleting records.
"""

from pathlib import Path
import pandas as pd

PROJECT_ROOT = Path(__file__).resolve().parents[1]
PROCESSED_DIR = PROJECT_ROOT / "data" / "processed"

FILES = {
    2020: PROCESSED_DIR / "2020_rws_cleaned.csv",
    2021: PROCESSED_DIR / "2021_rws_cleaned.csv",
}

def validate_year(year, path):
    if not path.exists():
        raise FileNotFoundError(f"Missing cleaned file: {path}")

    df = pd.read_csv(path)
    print(f"\n--- {year} validation ---")
    print("Rows:", len(df))
    print("Columns:", len(df.columns))
    print("Missing cells:", int(df.isna().sum().sum()))
    print("Missing-cell percentage:",
          round(df.isna().sum().sum() / (df.shape[0] * df.shape[1]) * 100, 2)
          if df.size else 0)

    if "Response ID" in df.columns:
        print("Missing Response IDs:", int(df["Response ID"].isna().sum()))
        print("Duplicate Response IDs:", int(df["Response ID"].duplicated().sum()))
    else:
        print("WARNING: Response ID column not found.")

    if "survey_year" in df.columns:
        print("Survey-year values:", sorted(df["survey_year"].dropna().unique().tolist()))
        print("Rows tagged with expected year:",
              int((df["survey_year"] == year).sum()))
    else:
        print("WARNING: survey_year column not found.")

    return df

def main():
    frames = {year: validate_year(year, path) for year, path in FILES.items()}

    combined = pd.concat(frames.values(), ignore_index=True, sort=False)
    print("\n--- Combined validation ---")
    print("Combined rows:", len(combined))
    print("Expected rows (2020 + 2021):", len(frames[2020]) + len(frames[2021]))

    if "survey_year" in combined.columns:
        print("Rows by survey year:")
        print(combined["survey_year"].value_counts(dropna=False).sort_index())

    if "Response ID" in combined.columns and "survey_year" in combined.columns:
        duplicates_within_year = combined.duplicated(
            subset=["survey_year", "Response ID"]
        ).sum()
        print("Duplicate Response IDs within survey year:", int(duplicates_within_year))

    print("\nValidation report complete. Review warnings and investigate before publishing.")

if __name__ == "__main__":
    main()
