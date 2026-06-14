import pandas as pd
from pathlib import Path

RAW_DIR = Path("data/raw")
PROCESSED_DIR = Path("data/processed")

PROCESSED_DIR.mkdir(parents=True, exist_ok=True)

def clean_air_pollution():
    air = pd.read_parquet(RAW_DIR / "air_pollution.parquet")

    air.columns = air.columns.str.lower().str.strip()

    air["date"] = pd.to_datetime(air["date"])
    air["year"] = air["date"].dt.year
    air["month"] = air["date"].dt.month

    air["pollutant"] = air["pollutant"].astype(str).str.upper().str.strip()

    air["concentration"] = pd.to_numeric(air["concentration"], errors="coerce")

    air["missing_concentration_flag"] = air["concentration"].isna()

    air.to_csv(PROCESSED_DIR / "air_pollution_clean.csv", index=False)

    print("Cleaned air pollution data")
    print(air.head())
    print(air.shape)

    return air

def clean_water_pollution():
    water = pd.read_parquet(RAW_DIR / "water_pollution_basin.parquet")

    water.columns = water.columns.str.lower().str.strip()

    water["date"] = pd.to_datetime(water["date"])
    water["year"] = water["date"].dt.year

    water["measure"] = water["measure"].astype(str).str.lower().str.strip()
    water["status"] = water["status"].astype(str).str.lower().str.strip()

    water["basins_monitored"] = pd.to_numeric(water["basins_monitored"], errors="coerce")
    water["n_basins"] = pd.to_numeric(water["n_basins"], errors="coerce")
    water["proportion"] = pd.to_numeric(water["proportion"], errors="coerce")

    water["missing_value_flag"] = water.isna().any(axis=1)

    water.to_csv(PROCESSED_DIR / "water_pollution_clean.csv", index=False)

    print("Cleaned water pollution data")
    print(water.head())
    print(water.shape)

    return water

def main():
    clean_air_pollution()
    clean_water_pollution()

    print("Cleaning complete.")
    print("Files saved in data/processed/")

if __name__ == "__main__":
    main()