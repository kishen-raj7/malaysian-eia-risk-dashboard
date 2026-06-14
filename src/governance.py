import pandas as pd
import json
from pathlib import Path
from datetime import datetime

PROCESSED_DIR = Path("data/processed")
REPORT_DIR = Path("outputs/reports")

REPORT_DIR.mkdir(parents=True, exist_ok=True)

def completeness_report(df):
    total_cells = df.shape[0] * df.shape[1]
    missing_cells = df.isna().sum().sum()

    completeness_percent = round((1 - missing_cells / total_cells) * 100, 2)

    return {
        "total_rows": int(df.shape[0]),
        "total_columns": int(df.shape[1]),
        "missing_cells": int(missing_cells),
        "completeness_percent": completeness_percent,
        "missing_values_by_column": df.isna().sum().to_dict()
    }

def freshness_report(df):
    if "date" not in df.columns:
        return {
            "latest_date": None,
            "freshness_status": "No date column found"
        }

    df["date"] = pd.to_datetime(df["date"], errors="coerce")
    latest_date = df["date"].max()

    return {
        "latest_date": str(latest_date.date()),
        "freshness_status": "Dataset loaded successfully"
    }

def generate_report():
    air = pd.read_csv(PROCESSED_DIR / "air_pollution_clean.csv")
    water = pd.read_csv(PROCESSED_DIR / "water_pollution_clean.csv")

    report = {
        "generated_at": datetime.now().isoformat(),
        "project": "Malaysian EIA Risk Intelligence Dashboard",
        "datasets": {
            "air_pollution": {
                "completeness": completeness_report(air),
                "freshness": freshness_report(air)
            },
            "water_pollution_basin": {
                "completeness": completeness_report(water),
                "freshness": freshness_report(water)
            }
        }
    }

    with open(REPORT_DIR / "dq_report.json", "w") as f:
        json.dump(report, f, indent=4)

    print("Governance report created.")
    print("Saved to outputs/reports/dq_report.json")

def main():
    generate_report()

if __name__ == "__main__":
    main()