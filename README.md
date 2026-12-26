# UAC System Capacity Analytics

An end-to-end data analytics project designed to monitor, analyze, and forecast the care capacity and operational pressure associated with Unaccompanied Alien Children (UAC) across CBP custody and HHS care.

## Project Overview

This project analyzes historical UAC operational data from 2023 to 2025 to understand system workload, intake pressure, care capacity trends, discharge patterns, and potential stress periods.

It combines data cleaning, exploratory data analysis, feature engineering, KPI development, time-series forecasting, anomaly detection, automated testing, and an interactive Streamlit dashboard.

## Key Features

- Data cleaning and validation
- Exploratory Data Analysis (EDA)
- Daily, weekly, and monthly trend analysis
- Five operational KPIs
- Rolling averages and pressure monitoring
- ARIMA-based forecasting
- Anomaly and potential stress-period detection
- Interactive Streamlit dashboard
- Automated unit testing

## Key Performance Indicators

1. **Total Children Under Care:** Combined CBP custody and HHS care workload.
2. **Net Intake Pressure:** Children apprehended minus children transferred from CBP custody.
3. **Care Load Volatility Index:** Rolling coefficient of variation of total care load.
4. **Backlog Accumulation Rate:** Change in total care load divided by elapsed days between observations.
5. **Discharge Offset Ratio:** HHS discharges divided by CBP transfers for the same reporting record.

These are analytical indicators based on aggregate reporting records, not individual child-level tracking.

## Forecasting

The project uses an ARIMA time-series model to forecast total children under care.

- Chronological 80:20 train-test split
- Naive baseline comparison
- MAE, RMSE, MAPE, and sMAPE evaluation
- Forecast confidence intervals
- 30-observation future forecast

Forecast dates are estimated using the historical median reporting interval. They should not be interpreted as guaranteed daily predictions.

## Anomaly Detection

The project applies:
- Z-score anomaly detection
- Rolling IQR anomaly detection
- Combined anomaly flags
- Potential operational stress-period identification

An anomaly is a statistical signal for further review, not proof of an operational failure.

## Interactive Dashboard

The Streamlit dashboard includes:

- System Overview
- Capacity Analytics
- Trend Analysis
- Forecasting
- Stress Monitoring

It provides date filtering, KPI cards, interactive charts, forecasting outputs, and anomaly summaries.

## Technology Stack

- Python
- Pandas and NumPy
- Matplotlib and Seaborn
- Plotly
- Streamlit
- Statsmodels
- Scikit-learn
- SciPy
- Joblib
- Pytest
- Jupyter Notebook

## Project Structure

```text
UAC-System-Capacity-Analytics/
├── data/
│   ├── raw/
│   ├── interim/
│   └── processed/
├── notebooks/
├── src/
├── dashboard/
│   └── components/
├── models/
├── reports/
│   ├── figures/
│   ├── research_paper/
│   └── executive_summary/
├── tests/
├── requirements.txt
├── README.md
└── .gitignore
```

## Installation and Setup

Clone the repository:

```bash
git clone <YOUR_GITHUB_REPOSITORY_URL>
cd UAC-System-Capacity-Analytics
```

Create and activate a virtual environment:

```bash
python -m venv .venv
```

Windows PowerShell:

```powershell
.\.venv\Scripts\Activate.ps1
```

Install dependencies:

```bash
pip install -r requirements.txt
```

## Run the Dashboard

From the project root:

```bash
streamlit run dashboard/app.py
```

## Run Tests

```bash
python -m pytest tests -v
```

## Reports

The project includes:

- Research Paper: `reports/research_paper/`
- Executive Summary: `reports/executive_summary/`

## Data Privacy and Limitations

This project uses aggregate operational reporting data. No identifiable information about individual children should be published.

Raw and processed company data must only be shared when explicitly authorized by the data owner. Forecasts and anomaly flags are analytical outputs and should support, not replace, operational judgment.

The dataset may contain irregular reporting intervals. Missing dates are not automatically treated as zero observations.

## Project Objective

To develop a structured analytics solution that helps understand historical system workload, identify operational pressure patterns, and support evidence-based capacity planning.

---

**Project:** UAC System Capacity Analytics  
**Domain:** Data Analytics and Time-Series Forecasting  
**Dashboard:** Streamlit  
**Language:** Python
