import streamlit as st
import pandas as pd
import json
from pathlib import Path
import plotly.express as px

st.set_page_config(
    page_title="Malaysian EIA Risk Intelligence Dashboard",
    layout="wide"
)

DATA_DIR = Path("data/processed")
REPORT_DIR = Path("outputs/reports")

@st.cache_data
def load_data():
    air = pd.read_csv(DATA_DIR / "air_pollution_clean.csv")
    water = pd.read_csv(DATA_DIR / "water_pollution_clean.csv")
    air_scores = pd.read_csv(DATA_DIR / "air_risk_scores.csv")
    water_scores = pd.read_csv(DATA_DIR / "water_risk_scores.csv")

    air["date"] = pd.to_datetime(air["date"])
    water["date"] = pd.to_datetime(water["date"])

    return air, water, air_scores, water_scores

air, water, air_scores, water_scores = load_data()

st.title("🌱 Malaysian EIA Risk Intelligence Dashboard")
st.caption("Open-data environmental risk dashboard using Malaysian air pollution and river basin pollution datasets.")

kpi1, kpi2, kpi3, kpi4 = st.columns(4)

kpi1.metric("Air Records", f"{len(air):,}")
kpi2.metric("Water Records", f"{len(water):,}")
kpi3.metric("Air Pollutants", air["pollutant"].nunique())
kpi4.metric("Water Indicators", water["measure"].nunique())

tabs = st.tabs([
    "Raw Data Explorer",
    "Risk Intelligence",
    "Governance Scorecard"
])

with tabs[0]:
    st.header("Raw Data Explorer")

    dataset_choice = st.radio(
        "Choose dataset",
        ["Air Pollution", "Water Pollution Basin"],
        horizontal=True
    )

    if dataset_choice == "Air Pollution":
        selected_pollutants = st.multiselect(
            "Select pollutant",
            sorted(air["pollutant"].dropna().unique()),
            default=sorted(air["pollutant"].dropna().unique())
        )

        filtered_air = air[air["pollutant"].isin(selected_pollutants)]

        st.dataframe(filtered_air, use_container_width=True)

        fig = px.line(
            filtered_air,
            x="date",
            y="concentration",
            color="pollutant",
            title="Monthly Air Pollutant Concentration"
        )

        st.plotly_chart(fig, use_container_width=True)

    else:
        selected_measures = st.multiselect(
            "Select water pollution indicator",
            sorted(water["measure"].dropna().unique()),
            default=sorted(water["measure"].dropna().unique())
        )

        filtered_water = water[water["measure"].isin(selected_measures)]

        st.dataframe(filtered_water, use_container_width=True)

        fig = px.bar(
            filtered_water,
            x="year",
            y="proportion",
            color="status",
            barmode="group",
            facet_col="measure",
            title="River Basin Pollution Status Over Time"
        )

        st.plotly_chart(fig, use_container_width=True)

with tabs[1]:
    st.header("Risk Intelligence")

    col1, col2 = st.columns(2)

    with col1:
        st.subheader("Air Pollution Risk Scores")
        st.dataframe(air_scores, use_container_width=True)

        fig_air = px.bar(
            air_scores,
            x="pollutant",
            y="risk_score",
            color="risk_tier",
            title="Air Pollution Risk Tier by Pollutant"
        )

        st.plotly_chart(fig_air, use_container_width=True)

    with col2:
        st.subheader("Water Pollution Risk Scores")
        st.dataframe(water_scores, use_container_width=True)

        fig_water = px.bar(
            water_scores,
            x="measure",
            y="avg_risk_score",
            color="risk_tier",
            title="Water Pollution Risk Tier by Indicator"
        )

        st.plotly_chart(fig_water, use_container_width=True)

with tabs[2]:
    st.header("Governance Scorecard")

    dq_path = REPORT_DIR / "dq_report.json"
    lineage_path = REPORT_DIR / "data_lineage.json"

    col1, col2 = st.columns(2)

    with col1:
        st.subheader("Data Quality Report")

        if dq_path.exists():
            with open(dq_path) as f:
                dq_report = json.load(f)

            st.json(dq_report)
        else:
            st.warning("Data quality report not found. Run src/governance.py first.")

    with col2:
        st.subheader("Data Lineage Log")

        if lineage_path.exists():
            with open(lineage_path) as f:
                lineage = json.load(f)

            st.json(lineage)
        else:
            st.warning("Data lineage file not found. Run src/ingestion.py first.")