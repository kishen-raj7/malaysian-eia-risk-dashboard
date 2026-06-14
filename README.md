# Malaysian EIA Risk Intelligence Dashboard 🌱

An open-data dashboard that turns Malaysia's public environmental monitoring data — air pollution and river pollution readings. Into a simple, visual way to spot environmental risk.

## Why this project exists

In Malaysia, any major construction or industrial project (factories, highways, mining, plantations) is required to go through an **Environmental Impact Assessment (EIA)** before it can proceed. The idea is to check whether a project will harm the air, water, or surrounding communities, and to put safeguards in place if it does.

The problem is that the raw data behind these checks — monthly air quality readings, yearly river pollution reports — is published openly by the government, but it's scattered across files and not easy for most people to read or compare.

This project takes that raw data and turns it into something a regular person, a regulator, or a company's compliance team can actually look at and understand: "Is this area's air or water getting better or worse? Is it currently within safe limits? Is the data we're using even trustworthy?"

In short: **it's a tool for making environmental risk visible, before it becomes an environmental problem.**

## What the dashboard does

The project takes raw government data and runs it through four stages:

1. **Ingestion** — pulls in the official datasets from data.gov.my
2. **Cleaning** — fixes inconsistencies, missing values, and formatting issues in the raw files
3. **Risk Scoring** — converts raw pollutant readings into simple risk scores, so you don't need to know what "PM2.5" or "BOD5" means to understand whether something is a problem
4. **Visualisation & Reporting** — presents everything as an interactive dashboard, plus a governance scorecard showing how complete and up-to-date the underlying data is

## Data Sources

| Dataset | Source | Direct Data File | Description | License |
|---|---|---|---|---|
| Monthly Air Pollution | [data.gov.my](https://data.gov.my/data-catalogue/air_pollution) | [Parquet](https://storage.data.gov.my/environment/air_pollution.parquet) / [CSV](https://storage.data.gov.my/environment/air_pollution.csv) | Monthly concentration of CO, NO2, O3, PM10, PM2.5 and SO2 from Malaysian air pollution monitoring stations | CC BY 4.0 |
| River Basin Pollution Monitoring | [data.gov.my](https://data.gov.my/data-catalogue/water_pollution_basin) | [Parquet](https://storage.data.gov.my/environment/water_pollution_basin.parquet) / [CSV](https://storage.data.gov.my/environment/water_pollution_basin.csv) | Annual river basin pollution status based on BOD5, NH3N and suspended solids | CC BY 4.0 |

**What these pollutants actually mean** (for readers unfamiliar with the terms):
- **PM2.5 / PM10** — fine particles in the air, mainly from vehicle exhaust, industry, and haze. Linked to respiratory health issues.
- **CO, NO2, O3, SO2** — gases mostly from traffic and industrial combustion.
- **BOD5** — Biochemical Oxygen Demand, a measure of how much organic pollution is in river water (high BOD5 = low oxygen for aquatic life).
- **NH3N** — Ammoniacal Nitrogen, often linked to sewage or agricultural runoff.
- **Suspended solids** — particles floating in water, often from erosion, construction runoff, or untreated discharge.

## Who this is for

- **Regulators / DOE officers** reviewing EIA submissions or monitoring compliance trends
- **Companies and consultants** preparing or reviewing EIA reports who want a quick check on baseline environmental conditions
- **Researchers and students** studying environmental data trends in Malaysia
- **Communities and NGOs** who want to understand pollution trends in their area without needing a data science background

## Dashboard Pages

### 1. Raw Data Explorer
Browse the air pollution and water pollution datasets directly — filter by location, date, and pollutant type, and view trend charts over time.

### 2. Risk Intelligence
Converts raw pollutant readings into simple risk scores, so you can quickly see which areas or time periods show elevated environmental risk — without needing to interpret raw chemistry data yourself.

### 3. Governance Scorecard
Shows how reliable the underlying data is: completeness percentage, how recently it was updated, and a data lineage log (i.e. where the numbers came from and how they were processed). This matters because **a risk score is only as trustworthy as the data behind it** — this page makes that transparency visible rather than hidden.

## Tools Used

- Python
- Pandas
- Streamlit
- Plotly
- PyArrow
- JSON
- VS Code
- GitHub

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
│   ├── governance.py
│   └── ml_model.py
├── README.md
├── requirements.txt
└── .gitignore

## Getting Started

```bash
git clone https://github.com/kishen-raj7/malaysian-eia-risk-dashboard.git
cd malaysian-eia-risk-dashboard
pip install -r requirements.txt
streamlit run app/Home.py
```

## Limitations & Notes

- This dashboard reflects **publicly reported monitoring station data only** — it does not capture localized or unreported pollution events.
- Risk scores are simplified indicators meant for quick screening, **not a substitute for a formal EIA or regulatory assessment**.
- Data refresh frequency depends on data.gov.my's update schedule; check the Governance Scorecard for the latest data timestamp.

## License

Data used in this project is licensed under **CC BY 4.0** by the Malaysian government via data.gov.my. Please check the source links above for the most current licensing terms.
