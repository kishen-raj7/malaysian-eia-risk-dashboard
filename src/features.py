import pandas as pd
from pathlib import Path

PROCESSED_DIR = Path("data/processed")

def score_air_pollution():
    air = pd.read_csv(PROCESSED_DIR / "air_pollution_clean.csv")

    air["date"] = pd.to_datetime(air["date"])

    latest_year = air["year"].max()
    latest_air = air[air["year"] == latest_year].copy()

    air_scores = (
        latest_air
        .groupby("pollutant", as_index=False)
        .agg(
            avg_concentration=("concentration", "mean"),
            max_concentration=("concentration", "max"),
            records=("concentration", "count")
        )
    )

    air_scores["risk_score"] = air_scores["avg_concentration"].rank(pct=True) * 100

    air_scores["risk_tier"] = pd.cut(
        air_scores["risk_score"],
        bins=[0, 33, 66, 100],
        labels=["Low", "Medium", "High"],
        include_lowest=True
    )

    air_scores.to_csv(PROCESSED_DIR / "air_risk_scores.csv", index=False)

    print("Air risk scores created")
    print(air_scores)

    return air_scores

def score_water_pollution():
    water = pd.read_csv(PROCESSED_DIR / "water_pollution_clean.csv")

    water["date"] = pd.to_datetime(water["date"])

    latest_year = water["year"].max()
    latest_water = water[water["year"] == latest_year].copy()

    status_weight = {
        "clean": 0,
        "slightly_polluted": 50,
        "polluted": 100
    }

    latest_water["status_score"] = latest_water["status"].map(status_weight)

    water_scores = (
        latest_water
        .groupby("measure", as_index=False)
        .agg(
            avg_risk_score=("status_score", "mean"),
            total_basins=("n_basins", "sum"),
            avg_proportion=("proportion", "mean")
        )
    )

    water_scores["risk_tier"] = pd.cut(
        water_scores["avg_risk_score"],
        bins=[-1, 33, 66, 100],
        labels=["Low", "Medium", "High"]
    )

    water_scores.to_csv(PROCESSED_DIR / "water_risk_scores.csv", index=False)

    print("Water risk scores created")
    print(water_scores)

    return water_scores

def main():
    score_air_pollution()
    score_water_pollution()

    print("Risk scoring complete.")
    print("Files saved in data/processed/")

if __name__ == "__main__":
    main()