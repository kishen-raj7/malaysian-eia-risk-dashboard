# Malaysian EIA Risk Intelligence Dashboard 🌱

An open-data environmental risk dashboard built using Malaysian air pollution and river basin pollution datasets.

This dashboard analyses Malaysia-level open environmental monitoring data, including monthly air pollutant concentrations and annual river basin pollution classifications.

This project transforms raw environmental monitoring data into a simple risk intelligence dashboard with data ingestion, cleaning, risk scoring, governance reporting, and interactive visualisation.

## Project Objective

The goal of this project is to demonstrate how environmental monitoring data can be converted into a structured dashboard for environmental impact assessment, compliance review, and risk intelligence.

## Data Sources

| Dataset | Source | Direct Data File | Description | License |
|---|---|---|---|---|
| Monthly Air Pollution | [data.gov.my](https://data.gov.my/data-catalogue/air_pollution) | [Parquet](https://storage.data.gov.my/environment/air_pollution.parquet) / [CSV](https://storage.data.gov.my/environment/air_pollution.csv) | Monthly concentration of CO, NO2, O3, PM10, PM2.5 and SO2 from Malaysian air pollution monitoring data. | CC BY 4.0 |
| River Basin Pollution Monitoring | [data.gov.my](https://data.gov.my/data-catalogue/water_pollution_basin) | [Parquet](https://storage.data.gov.my/environment/water_pollution_basin.parquet) / [CSV](https://storage.data.gov.my/environment/water_pollution_basin.csv) | Annual river basin pollution status based on BOD5, NH3N and suspended solids. | CC BY 4.0 |

## Tools Used

- Python
- Pandas
- Streamlit
- Plotly
- PyArrow
- JSON
- VS Code
- GitHub

## Dashboard Pages

### 1. Raw Data Explorer
Allows users to explore air pollution and water pollution datasets with filters and trend charts.

### 2. Risk Intelligence
Creates simple risk scores for air pollutants and water pollution indicators.

### 3. Governance Scorecard
Displays data quality checks, completeness percentage, freshness status, and data lineage logs.

## Project Structure

```text
malaysian-eia-risk-dashboard/
├── app/
│   └── Home.py
├── data/
│   ├── raw/
│   └── processed/
├── outputs/
│   ├── maps/
│   └── reports/
├── src/
│   ├── ingestion.py
│   ├── cleaning.py
│   ├── features.py
│   └── governance.py
├── README.md
├── requirements.txt
└── .gitignore
