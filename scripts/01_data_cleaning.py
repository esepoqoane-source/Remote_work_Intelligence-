"""
01_data_cleaning.py
Remote Work Trends, Employee Experience and Productivity project.

Run from the project root or execute this file directly:
    python scripts/01_data_cleaning.py

Expected project structure:
    data/raw/2020_rws.csv
    data/raw/2021_rws.csv
    data/processed/

Important:
- This script reproduces transformations that are recoverable from the project work.
- Exact industry and occupation mapping dictionaries were not available in the
  conversation history. This script therefore does NOT invent mappings.
- If you have the original mapping dictionaries, add them to INDUSTRY_MAP_2021_TO_2020
  and OCCUPATION_MAP_2020_TO_2021 below before treating those fields as harmonised.
"""

from pathlib import Path
import re
import pandas as pd

PROJECT_ROOT = Path(__file__).resolve().parents[1]
RAW_DIR = PROJECT_ROOT / "data" / "raw"
PROCESSED_DIR = PROJECT_ROOT / "data" / "processed"
PROCESSED_DIR.mkdir(parents=True, exist_ok=True)

FILE_2020 = RAW_DIR / "2020_rws.csv"
FILE_2021 = RAW_DIR / "2021_rws.csv"

# Deliberately empty rather than guessing the original category mappings.
INDUSTRY_MAP_2021_TO_2020 = {}
OCCUPATION_MAP_2020_TO_2021 = {}

def clean_text_columns(df):
    """Trim text and collapse repeated whitespace without changing missing values."""
    text_cols = df.select_dtypes(include=["object", "string"]).columns
    for col in text_cols:
        df[col] = df[col].map(
            lambda value: re.sub(r"\s+", " ", value).strip()
            if isinstance(value, str) else value
        )
    return df

def find_column(df, exact_candidates=(), contains_all=()):
    """Find a source column using known names first, then conservative keywords."""
    for candidate in exact_candidates:
        if candidate in df.columns:
            return candidate
    if contains_all:
        matches = [
            col for col in df.columns
            if all(term.casefold() in col.casefold() for term in contains_all)
        ]
        if len(matches) == 1:
            return matches[0]
    return None

def add_standardised_field(df, target, source_candidates=(), contains_all=()):
    source = find_column(df, source_candidates, contains_all)
    if source:
        df[target] = df[source]
        return source
    print(f"WARNING: Could not identify source column for {target!r}; field not created.")
    return None

def clean_survey(df, year):
    df = df.copy()
    df.columns = (
        df.columns.astype(str)
        .str.strip()
        .str.replace(r"\s+", " ", regex=True)
    )
    df = clean_text_columns(df)

    # Gender response harmonisation.
    gender_source = find_column(
        df,
        exact_candidates=("What is your gender?", "Gender"),
        contains_all=("gender",),
    )
    if gender_source:
        df["gender_standardized"] = df[gender_source].replace({
            "I would rather not say": "Rather not say",
            "Rather not say ": "Rather not say",
        })

    # Household category: whitespace has already been normalised above.
    household_source = find_column(
        df,
        exact_candidates=("What is your household situation?",),
        contains_all=("household",),
    )
    if household_source:
        df["household_standardized"] = df[household_source]

    # Industry: preserve source values unless the verified mapping is supplied.
    industry_source = find_column(df, contains_all=("industry",))
    if industry_source:
        values = df[industry_source]
        if year == 2021 and INDUSTRY_MAP_2021_TO_2020:
            values = values.replace(INDUSTRY_MAP_2021_TO_2020)
        df["industry_standardized"] = values

    # Occupation: 2021 values contained broad and detailed labels separated by " - ".
    occupation_source = find_column(df, contains_all=("occupation",))
    if occupation_source:
        values = df[occupation_source].copy()
        if year == 2021:
            values = values.map(
                lambda value: value.split(" - ", 1)[0]
                if isinstance(value, str) else value
            )
        elif OCCUPATION_MAP_2020_TO_2021:
            values = values.replace(OCCUPATION_MAP_2020_TO_2021)
        df["occupation_standardized"] = values

    # Management status was created from differently worded year-specific questions.
    management_source = find_column(
        df,
        exact_candidates=(
            "Do you manage people as part of your current occupation?",
            "Do you manage people as part of your current job?",
        ),
        contains_all=("manage people",),
    )
    if management_source:
        df["management_status"] = df[management_source]

    # Productivity: harmonise the known wording difference.
    productivity_source = find_column(df, contains_all=("productive",))
    if productivity_source:
        df["productivity_standardized"] = df[productivity_source].replace({
            "I’m 50% less productive when working remotely (or worse)":
                "I’m 50% less productive when working remotely (or less)",
            "I'm 50% less productive when working remotely (or worse)":
                "I’m 50% less productive when working remotely (or less)",
        })

    df["survey_year"] = year
    return df

def main():
    if not FILE_2020.exists() or not FILE_2021.exists():
        raise FileNotFoundError(
            f"Could not find both raw files in {RAW_DIR}. "
            "Check the project folder structure."
        )

    raw_2020 = pd.read_csv(FILE_2020)
    raw_2021 = pd.read_csv(FILE_2021)

    clean_2020 = clean_survey(raw_2020, 2020)
    clean_2021 = clean_survey(raw_2021, 2021)
    combined = pd.concat([clean_2020, clean_2021], ignore_index=True, sort=False)

    clean_2020.to_csv(PROCESSED_DIR / "2020_rws_cleaned.csv", index=False)
    clean_2021.to_csv(PROCESSED_DIR / "2021_rws_cleaned.csv", index=False)
    combined.to_csv(PROCESSED_DIR / "combined_remote_work_survey_v2.csv", index=False)

    print("Cleaning complete.")
    print("2020 cleaned shape:", clean_2020.shape)
    print("2021 cleaned shape:", clean_2021.shape)
    print("Combined shape:", combined.shape)
    if not INDUSTRY_MAP_2021_TO_2020:
        print("NOTE: Industry categories are preserved, not mapped across years.")
    if not OCCUPATION_MAP_2020_TO_2021:
        print("NOTE: Occupation labels are whitespace-cleaned and 2021 broad labels extracted;")
        print("      the original 2020-to-2021 category mapping is not applied.")

if __name__ == "__main__":
    main()
