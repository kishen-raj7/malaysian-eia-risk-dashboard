import pandas as pd
import json
from datetime import datetime
from pathlib import Path

RAW_DIR = Path("data/raw")
REPORT_DIR = Path("outputs/reports")

RAW_DIR.mkdir(parents=True, exist_ok=True)
REPORT_DIR.mkdir(parents=True, exist_ok=True)

DATASETS = {
    "air_pollution": {
        "url": "https://storage.data.gov.my/environment/air_pollution.parquet",
        "output": RAW_DIR / "air_pollution.parquet",
        "source": "data.gov.my",
        "description": "Monthly air pollution concentration by pollutant"
    },
    "water_pollution_basin": {
        "url": "https://storage.data.gov.my/environment/water_pollution_basin.parquet",
        "output": RAW_DIR / "water_pollution_basin.parquet",
        "source": "data.gov.my",
        "description": "River basin pollution monitoring by pollution indicator and status"
    }
}

def download_dataset(name, config):
    print(f"Downloading {name}...")

    df = pd.read_parquet(config["url"])
    df.to_parquet(config["output"], index=False)

    print(f"Saved {name}: {df.shape[0]} rows, {df.shape[1]} columns")
    print("Columns:", list(df.columns))

    return {
        "dataset": name,
        "source": config["source"],
        "description": config["description"],
        "url": config["url"],
        "rows": int(df.shape[0]),
        "columns": list(df.columns),
        "downloaded_at": datetime.now().isoformat()
    }

def main():
    lineage = []

    for name, config in DATASETS.items():
        try:
            metadata = download_dataset(name, config)
            lineage.append(metadata)
        except Exception as e:
            print(f"Failed to download {name}: {e}")

    with open(REPORT_DIR / "data_lineage.json", "w") as f:
        json.dump(lineage, f, indent=4)

    print("Data ingestion complete.")
    print("Lineage saved to outputs/reports/data_lineage.json")

if __name__ == "__main__":
    main()