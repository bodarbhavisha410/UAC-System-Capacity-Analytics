# UAC System Capacity Analytics
## A Data-Driven Approach to Monitoring Capacity, Operational Pressure, and Forecasting in the CBP–HHS Care System

**Project:** UAC System Capacity Analytics  
**Study Period:** 2023–2025  
**Domain:** Data Analytics, Time-Series Analysis and Forecasting

---

## Abstract

The care system for Unaccompanied Alien Children (UAC) involves multiple operational stages, including apprehension, placement in U.S. Customs and Border Protection (CBP) custody, transfer to the Department of Health and Human Services (HHS), and eventual discharge from HHS care.

Monitoring the number of children moving through these stages is important for understanding operational pressure and changes in care workload. This project develops a data-driven analytics system to examine historical CBP and HHS care activity from 2023 to 2025.

The study uses data cleaning, exploratory data analysis, operational KPI development, time-series forecasting, model evaluation, and anomaly detection. Five analytical indicators are developed: Total Children Under Care, Net Intake Pressure, Care Load Volatility Index, Backlog Accumulation Rate, and Discharge Offset Ratio.

A Python-based analytical pipeline and interactive Streamlit dashboard are developed to support historical monitoring, trend exploration, forecasting, and statistical anomaly screening. The resulting system is designed as a decision-support tool rather than an automated capacity or policy determination system.

**Keywords:** UAC, CBP, HHS, Capacity Analytics, Time Series, Forecasting, KPI, Anomaly Detection, Streamlit.

---

## 1. Introduction

Operational monitoring is important in systems that manage the movement and care of unaccompanied children. The UAC care process involves different stages and agencies, making it useful to analyze changes in intake, custody, transfers, and discharges together.

CBP manages the initial custody stage, while HHS provides care after children are transferred from CBP custody. Changes in apprehensions, transfers, and discharges can influence the overall number of children under care.

Without structured analysis, it can be difficult to identify changes in operational workload, periods of increasing care levels, and unusual patterns in historical records.

This project applies data analytics and time-series techniques to develop an integrated monitoring system for the available UAC dataset.

### 1.1 Problem Statement

The main problem addressed by this project is the need for a structured analytical approach to monitor historical UAC care activity and identify changes in operational workload.

The project focuses on:

- Monitoring children in CBP custody and HHS care.
- Understanding intake and discharge patterns.
- Measuring changes in combined care load.
- Identifying periods of unusual operational activity.
- Exploring historical trends and generating forecasts.
- Presenting analytical findings through an interactive dashboard.

### 1.2 Project Objectives

1. Clean and prepare the company-provided dataset.
2. Perform exploratory data analysis.
3. Develop five operational KPIs.
4. Analyze historical and rolling trends.
5. Build and evaluate time-series forecasting models.
6. Identify statistical anomalies and potential stress periods.
7. Develop an interactive Streamlit dashboard.
8. Provide analytical insights to support operational monitoring.

---

## 2. Dataset Description

The project uses a company-provided CSV dataset containing six operational fields.

| Field | Description |
|---|---|
| Date | Reporting date |
| Children Apprehended | Children apprehended and placed in CBP custody |
| Children in CBP Custody | Children remaining in CBP custody |
| Children Transferred | Children transferred out of CBP custody |
| Children in HHS Care | Children receiving care through HHS |
| Children Discharged | Children discharged from HHS care |

### 2.1 Dataset Overview

The initial CSV contained 1,170 rows and six columns.

Initial inspection identified 720 populated records and 450 completely empty rows. After removing fully empty rows, the analytical dataset contained 720 records.

Additional observations:

- Reporting period: January 2023 to December 2025.
- Dates were initially arranged in descending order.
- No duplicate dates were identified among populated records.
- HHS care values required conversion from comma-formatted text to numeric values.
- Reporting dates were sorted chronologically during preprocessing.

The dataset contains reporting observations rather than a guaranteed complete daily series. Missing reporting dates were not automatically filled with zero because an absent record does not necessarily indicate zero operational activity.

---

## 3. Data Preparation and Cleaning

Data preprocessing was performed using Python and Pandas.

The following operations were applied:

1. Removed completely empty rows.
2. Standardized the six column names.
3. Converted date values into datetime format.
4. Converted comma-formatted numeric values into numeric data types.
5. Removed records with invalid dates.
6. Sorted records in ascending chronological order.
7. Examined duplicate dates and missing reporting periods.
8. Prepared cleaned datasets for subsequent analysis.

The original company-provided CSV was preserved separately in the raw data directory.

### 3.1 Data Quality Considerations

Missing reporting dates were treated as unknown observations rather than zero values.

This distinction is important because replacing unreported observations with zero could create misleading trends and incorrect operational conclusions.

---

## 4. Exploratory Data Analysis

Exploratory Data Analysis (EDA) was performed to understand the distribution, variation, and historical behavior of the operational variables.

The analysis included:

- Dataset structure and data types.
- Descriptive statistics.
- Missing-value inspection.
- Duplicate-date inspection.
- Daily historical trends.
- Rolling averages.
- Correlation analysis.
- Distribution and time-series visualizations.

Seven-observation and fourteen-observation rolling averages were used to examine short-term and medium-term changes in reporting observations.

These averages are observation-based, not necessarily calendar-day averages.

---

## 5. Methodology and Feature Engineering

The project uses operational calculations and statistical techniques to transform the original data into analytical indicators.

### 5.1 Derived Operational Metrics

**CBP Net Intake Pressure**

\[
\text{CBP Net Intake Pressure}
=
\text{Apprehensions}
-
\text{Transfers}
\]

This metric measures the difference between incoming apprehensions and outgoing transfers during the same reporting record.

**HHS Net Care Pressure**

\[
\text{HHS Net Care Pressure}
=
\text{Transfers}
-
\text{Discharges}
\]

This metric measures the difference between transfers into HHS care and discharges recorded in the same reporting record.

**Total Children Under Care**

\[
\text{Total Care Load}
=
\text{CBP Custody}
+
\text{HHS Care}
\]

This indicator represents the combined reported care load across the two stages.

### 5.2 Five Key Performance Indicators

#### KPI 1: Total Children Under Care

\[
KPI_1 = CBP\ Custody + HHS\ Care
\]

Measures the combined number of children reported in CBP custody and HHS care.

#### KPI 2: Net Intake Pressure

\[
KPI_2 = Apprehensions - Transfers
\]

Positive values indicate that apprehensions exceeded transfers in the reporting record. Negative values indicate that transfers exceeded apprehensions.

#### KPI 3: Care Load Volatility Index

\[
KPI_3 =
\frac{\text{Rolling Standard Deviation}}
{\text{Rolling Mean}}
\times 100
\]

The project calculates this indicator over a seven-observation rolling window, with at least three observations required.

A higher value indicates greater relative variation in the recent care-load observations.

#### KPI 4: Backlog Accumulation Rate

\[
KPI_4 =
\frac{\text{Change in Total Care Load}}
{\text{Elapsed Days}}
\]

This measures the average change in combined care load per elapsed calendar day between consecutive reporting observations.

Positive values indicate an increase in reported care load, while negative values indicate a decrease.

#### KPI 5: Discharge Offset Ratio

\[
KPI_5 =
\frac{\text{HHS Discharges}}
{\text{CBP Transfers}}
\]

This is an aggregate operational ratio comparing discharges and transfers in the same reporting record.

A zero transfer denominator is treated as undefined rather than assigning an artificial ratio.

**Important:** These KPIs are analytical indicators. They do not represent individual-child tracking or verified facility capacity.

---

## 6. Time-Series Forecasting

Time-series forecasting was implemented to estimate future values of Total Children Under Care using historical observations.

### 6.1 Forecasting Target

The target variable is:

\[
Y_t = \text{Total Children Under Care}_t
\]

### 6.2 Model Development

Two forecasting approaches were implemented:

1. Naive Forecasting Baseline.
2. ARIMA (1,1,1).

The available historical series was divided chronologically into training and testing subsets using an 80:20 split.

The chronological split preserves the time order of observations and avoids randomly mixing future observations into the training dataset.

### 6.3 Forecast Evaluation Metrics

The following metrics were implemented:

**Mean Absolute Error (MAE)**

\[
MAE =
\frac{1}{n}
\sum_{i=1}^{n}|y_i-\hat{y}_i|
\]

**Root Mean Squared Error (RMSE)**

\[
RMSE =
\sqrt{
\frac{1}{n}
\sum_{i=1}^{n}(y_i-\hat{y}_i)^2
}
\]

**Mean Absolute Percentage Error (MAPE)**

\[
MAPE =
\frac{100}{n}
\sum_{i=1}^{n}
\left|
\frac{y_i-\hat{y}_i}{y_i}
\right|
\]

Zero actual values are excluded from the MAPE calculation.

**Symmetric Mean Absolute Percentage Error (sMAPE)**

\[
sMAPE =
\frac{100}{n}
\sum_{i=1}^{n}
\frac{2|y_i-\hat{y}_i|}
{|y_i|+|\hat{y}_i|}
\]

Zero denominators are handled safely.

### 6.4 Forecast Generation

The final ARIMA model was fitted using the full available historical series and used to generate a 30-observation forecast.

Forecast outputs include:

- Forecast date.
- Forecasted total children under care.
- Lower confidence bound.
- Upper confidence bound.

Because the reporting dates are not guaranteed to be continuous daily observations, future dates are estimated using the median historical reporting interval.

The forecast represents a statistical projection, not a guaranteed future care load.

---

## 7. Anomaly Detection

Anomaly detection was implemented to identify observations that differ significantly from historical patterns.

Five operational metrics were examined:

1. Total care load.
2. Apprehensions.
3. Transfers.
4. Discharges.
5. CBP net intake pressure.

### 7.1 Z-Score Method

The Z-score measures how far an observation is from the overall mean in standard deviation units.

\[
Z = \frac{X-\mu}{\sigma}
\]

Observations with an absolute Z-score greater than 3 are flagged as statistical anomalies.

### 7.2 Rolling IQR Method

The Interquartile Range method uses:

\[
IQR = Q_3-Q_1
\]

Lower and upper thresholds are calculated as:

\[
Lower = Q_1-1.5(IQR)
\]

\[
Upper = Q_3+1.5(IQR)
\]

The rolling implementation uses a fourteen-observation window with a minimum of seven observations.

### 7.3 Combined Anomaly Detection

An observation is flagged when either the Z-score method or rolling IQR method identifies it as unusual.

Potential stress periods are identified using care-load anomalies or net-intake-pressure anomalies.

These flags indicate unusual statistical behavior. They do not establish actual shelter shortages, staffing shortages, or humanitarian emergencies.

---

## 8. Results and Analytical Findings

### 8.1 Overall KPI Results

The feature-engineered dataset contains 720 reporting observations.

The following summary statistics were obtained:

| KPI | Average | Minimum | Maximum | Latest |
|---|---:|---:|---:|---:|
| Total Children Under Care | 6,232.77 | 2,002 | 11,762 | 2,502 |
| Net Intake Pressure | -35.14 | -227 | 84 | -5 |
| Care Load Volatility Index | 2.05% | 0.24% | 9.56% | 0.55% |
| Backlog Accumulation Rate | 14.21 | -339 | 360 | -6.67 |
| Discharge Offset Ratio | 2.01 | 0 | 43.27 | 1.27 |

The average and maximum care-load values indicate considerable variation across the study period.

The latest reported care load was 2,502, while the latest net intake pressure was -5.

The latest backlog accumulation rate was -6.67 children per elapsed day between the relevant reporting observations.

These statistics describe the available records and should not be interpreted as measures of individual outcomes or verified capacity utilization.

### 8.2 Anomaly Detection Results

The anomaly detection module processed all 720 observations.

| Metric | Anomaly Count | Percentage |
|---|---:|---:|
| Care Load | 47 | 6.53% |
| Apprehensions | 31 | 4.31% |
| Transfers | 24 | 3.33% |
| Discharges | 23 | 3.19% |
| Net Intake Pressure | 41 | 5.69% |

The combined potential-stress screening identified 86 records.

These records require contextual investigation before any operational interpretation.

### 8.3 Forecasting Results

The forecasting pipeline successfully generated a 30-observation forecast.

The forecast output contains four fields: forecast date, forecasted care load, lower confidence bound, and upper confidence bound.

Model evaluation results are generated and stored separately in the project evaluation output files. Numerical model-performance claims should be based on those recorded results rather than assumed values.

---

## 9. Interactive Dashboard Development

An interactive dashboard was developed using Streamlit and Plotly.

The dashboard provides five main sections.

### 9.1 System Overview

Displays the latest operational KPI values and historical CBP and HHS care-load charts.

### 9.2 Capacity Analytics

Provides care-load trends, rolling averages, operational intake and discharge comparisons, and KPI records.

### 9.3 Trend Analysis

Allows users to select operational metrics and examine historical and monthly trends.

### 9.4 Forecasting

Allows users to generate forecasts for a selected number of future observations and examine confidence bounds.

### 9.5 Stress Monitoring

Displays anomaly summaries, potential stress flags, and related historical observations.

The dashboard includes date-range filtering and is designed to support exploratory monitoring.

---

## 10. Technology Stack

| Technology | Purpose |
|---|---|
| Python | Core programming |
| Pandas | Data manipulation |
| NumPy | Numerical calculations |
| Matplotlib | Statistical visualization |
| Seaborn | Exploratory visualization |
| Plotly | Interactive charts |
| Streamlit | Dashboard development |
| Statsmodels | ARIMA forecasting |
| Scikit-learn | Supporting analytical and evaluation tools |
| SciPy | Statistical analysis |
| Joblib | Model persistence |
| Pytest | Automated testing |
| Jupyter Notebook | Exploratory and analytical workflows |

---

## 11. Testing and Validation

Automated testing was implemented using Pytest.

The test suite covers:

- Empty-row removal.
- Required-column validation.
- Missing-column detection.
- Duplicate-date detection.
- Validation-report generation.
- Forecast generation.
- Numeric forecast outputs.
- Confidence-bound consistency.
- Evaluation metric calculations.
- Confidence interval coverage.
- Feature engineering.
- KPI summary calculations.
- Latest KPI calculations.
- Total care-load calculations.

The completed automated test run produced:

**14 tests passed, 0 failed.**

This confirms that the tested functionality worked successfully for the available project environment and test cases.

---

## 12. Limitations

The project has several important limitations.

1. The dataset contains 720 populated reporting observations, not a complete guaranteed daily series.
2. Missing reporting dates cannot automatically be interpreted as zero activity.
3. Aggregate data does not support individual-child tracking.
4. Total care load is not the same as verified facility capacity utilization.
5. The project does not contain confirmed shelter capacity or staffing limits.
6. Statistical anomalies do not automatically indicate operational emergencies.
7. Forecast accuracy depends on historical patterns and may change when conditions change.
8. Forecast dates are estimated from historical reporting intervals.
9. The Discharge Offset Ratio compares aggregate counts from the same reporting record and does not track the movement of individual children.

The dashboard should therefore be treated as an analytical decision-support system rather than an authoritative operational control system.

---

## 13. Future Scope

The system can be extended through:

- More detailed facility-level capacity data.
- Verified staffing and resource information.
- Additional reporting variables.
- Improved forecasting methods and model comparisons.
- More advanced anomaly detection.
- Forecast monitoring and periodic model retraining.
- Automated data ingestion and validation.
- Role-based dashboard access.
- Additional historical and operational context.

Such extensions would require appropriate authorized and de-identified data.

---

## 14. Conclusion

The UAC System Capacity Analytics project demonstrates how data analytics, operational KPIs, time-series forecasting, and anomaly detection can be combined into an integrated monitoring solution.

The project successfully transforms a raw company-provided dataset into cleaned, analyzed, and feature-engineered data. Five operational KPIs provide a structured view of reported care load, intake pressure, volatility, backlog accumulation, and discharge activity.

The forecasting module generates future care-load estimates, while anomaly detection identifies unusual historical observations for further examination.

An interactive Streamlit dashboard brings these analytical capabilities together in a single interface.

Overall, the project provides a reusable analytical framework for historical monitoring and exploratory planning. Its results should be interpreted within the limitations of the available aggregate dataset and should complement, rather than replace, verified operational information and professional judgment.

---

## References

1. Company-provided UAC operational dataset, reporting period 2023–2025.
2. Python Documentation — https://docs.python.org/3/
3. Pandas Documentation — https://pandas.pydata.org/docs/
4. NumPy Documentation — https://numpy.org/doc/
5. Statsmodels Documentation — https://www.statsmodels.org/
6. Streamlit Documentation — https://docs.streamlit.io/
7. Plotly Documentation — https://plotly.com/python/
8. Scikit-learn Documentation — https://scikit-learn.org/stable/
