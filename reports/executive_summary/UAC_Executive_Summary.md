# EXECUTIVE SUMMARY
## UAC System Capacity Analytics

**Project Number:** 05  
**Study Period:** 2023–2025  
**Technology:** Python, Pandas, NumPy, ARIMA, Streamlit and Plotly

---

## 1. Project Overview

The UAC System Capacity Analytics project develops a data-driven analytical framework to monitor historical operational activity across the Unaccompanied Alien Children (UAC) care system.

The project analyzes reported activity across two major stages:

- U.S. Customs and Border Protection (CBP) custody.
- Department of Health and Human Services (HHS) care.

The system examines apprehensions, transfers, custody levels, HHS care, and discharges to understand changes in the combined reported care load.

The primary objective is to provide an interactive analytical solution for historical monitoring, operational trend analysis, forecasting, and statistical anomaly identification.

## 2. Dataset Overview

The project uses a company-provided CSV dataset with six operational fields.

| Dataset Information | Value |
|---|---:|
| Original rows | 1,170 |
| Original columns | 6 |
| Completely empty rows | 450 |
| Populated observations | 720 |
| Duplicate populated dates | 0 |
| Study period | 2023–2025 |

Data preparation included empty-row removal, date conversion, numeric conversion, chronological sorting, and data validation.

Missing reporting dates were not automatically replaced with zero because unreported observations cannot be assumed to represent zero operational activity.

## 3. Key Performance Indicators

Five analytical KPIs were developed.

1. **Total Children Under Care:** Combined CBP custody and HHS care.
2. **Net Intake Pressure:** Apprehensions minus transfers.
3. **Care Load Volatility Index:** Seven-observation rolling coefficient of variation.
4. **Backlog Accumulation Rate:** Change in total care load divided by elapsed calendar days.
5. **Discharge Offset Ratio:** HHS discharges divided by CBP transfers.

### KPI Results

| KPI | Average | Latest |
|---|---:|---:|
| Total Children Under Care | 6,232.77 | 2,502 |
| Net Intake Pressure | -35.14 | -5 |
| Care Load Volatility Index | 2.05% | 0.55% |
| Backlog Accumulation Rate | 14.21 | -6.67 |
| Discharge Offset Ratio | 2.01 | 1.27 |

The latest reported combined care load was 2,502.

These indicators describe aggregate reporting patterns. They do not establish actual facility capacity or individual-child outcomes.

## 4. Forecasting and Model Evaluation

The project implemented two forecasting approaches:

- Naive forecasting baseline.
- ARIMA (1,1,1).

An 80:20 chronological training and testing split was used.

Model evaluation includes:

- Mean Absolute Error (MAE).
- Root Mean Squared Error (RMSE).
- Mean Absolute Percentage Error (MAPE).
- Symmetric Mean Absolute Percentage Error (sMAPE).

The final forecasting pipeline generates 30 future reporting-observation estimates with lower and upper confidence bounds.

Forecasts are statistical estimates and should not be interpreted as guaranteed future outcomes.

## 5. Anomaly Detection Findings

Two statistical techniques were combined:

- Z-score anomaly detection.
- Rolling Interquartile Range (IQR) detection.

### Results

| Operational Metric | Anomalies | Percentage |
|---|---:|---:|
| Care Load | 47 | 6.53% |
| Apprehensions | 31 | 4.31% |
| Transfers | 24 | 3.33% |
| Discharges | 23 | 3.19% |
| Net Intake Pressure | 41 | 5.69% |

The combined screening identified 86 potential stress-period records.

These records should be reviewed with additional operational context. Statistical anomalies do not automatically indicate actual capacity shortages or emergencies.

## 6. Interactive Dashboard

A Streamlit dashboard was developed with five analytical sections.

| Dashboard Section | Main Function |
|---|---|
| System Overview | Latest KPIs and care-load overview |
| Capacity Analytics | Care-load and operational indicators |
| Trend Analysis | Historical and monthly trends |
| Forecasting | Future care-load estimates |
| Stress Monitoring | Anomaly and potential stress screening |

The dashboard also includes date-range filtering and interactive Plotly visualizations.

## 7. Technical Implementation

The project uses a modular Python architecture with separate modules for:

- Data loading.
- Data cleaning.
- Data validation.
- Feature engineering.
- KPI calculation.
- Forecasting.
- Anomaly detection.
- Model evaluation.

Six analytical notebooks document the development process.

Automated testing was performed using Pytest.

**Testing result: 14 tests passed, 0 failed.**

## 8. Key Recommendations

Based on the analytical framework, the following recommendations are proposed:

1. Monitor combined CBP and HHS care-load trends regularly.
2. Review sustained increases in net intake pressure.
3. Investigate unusual care-load and transfer patterns.
4. Use forecasts as supplementary planning information.
5. Combine analytical indicators with verified staffing and facility-capacity information.
6. Continue improving data completeness and reporting consistency.
7. Re-evaluate forecasting performance as new observations become available.

These recommendations support analytical monitoring and should not replace operational assessments.

## 9. Project Limitations

- The dataset contains 720 populated observations, not a guaranteed complete daily series.
- Facility-level capacity and staffing limits are not available in the analyzed fields.
- Aggregate records do not support individual-child tracking.
- Forecasts depend on historical reporting patterns.
- Anomaly flags require contextual review before operational interpretation.

## 10. Conclusion

The UAC System Capacity Analytics project successfully integrates data preparation, exploratory analysis, KPI development, forecasting, anomaly detection, automated testing, and interactive dashboard development.

The completed system provides a structured way to examine historical care activity and identify patterns that may deserve further investigation.

It serves as a reusable analytical decision-support framework for monitoring reported operational workload and supporting evidence-based planning.

---

**Project:** UAC System Capacity Analytics  
**Deliverables:** Research Paper | Executive Summary | Streamlit Dashboard | Python Analytics Pipeline

**Data note:** This report uses aggregated company-provided operational records. It does not contain individual-child analysis.
