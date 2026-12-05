"""
03_data_export.py
Collect the cleaned survey files and previously prepared dashboard CSVs.

Run:
    python scripts/03_data_export.py

This script does not recalculate the analytical summaries. It packages the
dashboard-ready CSVs already created during the notebook analysis into a
consistent Power BI export folder.
"""

from pathlib import Path
import shutil
import pandas as pd

PROJECT_ROOT = Path(__file__).resolve().parents[1]
PROCESSED_DIR = PROJECT_ROOT / "data" / "processed"
EXPORT_DIR = PROJECT_ROOT / "data" / "power_bi_exports"
EXPORT_DIR.mkdir(parents=True, exist_ok=True)

# Page 1 files were exported directly into data/processed.
PAGE1_FILES = [
    "page1_kpis.csv",
    "page1_respondents_by_year.csv",
    "page1_future_preferences.csv",
    "page1_gender_distribution.csv",
    "page1_industry_distribution.csv",
]

# These files were exported into page-specific folders.
PAGE_FILES = {
    "page2": [
        "actual_remote_working.csv",
        "remote_working_preferences.csv",
        "future_preferences_by_industry.csv",
        "future_preferences_by_location.csv",
        "future_preferences_by_organisation_size.csv",
    ],
    "page3": [
        "productivity.csv",
        "organisational_support.csv",
        "remote_work_recommendation.csv",
        "best_worst_experiences.csv",
    ],
    "page4": [
        "barrier_changes_2021.csv",
        "biggest_collaboration_barriers_2021.csv",
        "smallest_collaboration_barriers_2021.csv",
        "least_significant_barriers_2020.csv",
    ],
    "page5": [
        "policy_changes.csv",
        "hybrid_work.csv",
        "attendance_policy.csv",
        "required_workplace_time.csv",
        "policy_satisfaction.csv",
        "employer_benefit.csv",
        "policy_control.csv",
        "future_employer_support.csv",
    ],
}

def copy_csv(source, destination_folder):
    if not source.exists():
        print(f"NOT FOUND: {source}")
        return False
    destination_folder.mkdir(parents=True, exist_ok=True)
    target = destination_folder / source.name
    shutil.copy2(source, target)

    # Read back to confirm the copied CSV is readable.
    check = pd.read_csv(target)
    print(f"Exported {target.relative_to(PROJECT_ROOT)} | shape={check.shape}")
    return True

def main():
    copied = 0
    for filename in PAGE1_FILES:
        copied += copy_csv(PROCESSED_DIR / filename, EXPORT_DIR / "page1")

    for page, filenames in PAGE_FILES.items():
        for filename in filenames:
            copied += copy_csv(PROCESSED_DIR / page / filename, EXPORT_DIR / page)

    print(f"\nExport packaging complete: {copied} dashboard CSV file(s) copied.")
    print("Export folder:", EXPORT_DIR)
    print("Files not found above may need their original notebook export cell rerun.")

if __name__ == "__main__":
    main()
