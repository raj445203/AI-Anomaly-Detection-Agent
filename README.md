# AI-Powered Data Anomaly Detection Agent

## Project Overview
An automated business monitoring system that analyzes sales data, calculates key performance indicators (KPIs), identifies unusual business patterns, generates business insights, and sends automated alerts.

## Business Problem
Businesses often rely on manually checking Excel reports to monitor their performance. This project aims to automate that process and help businesses identify unusual changes in important metrics.

## Technology Stack
- Python
- Pandas
- NumPy
- Excel
- OpenPyXL
- SQL (planned)
- Streamlit (planned)
- Scikit-learn (planned)

## Day 1 – Data Processing and KPI Monitoring
- Generated a sample sales dataset containing 90 days of records.
- Loaded Excel data using Pandas.
- Handled missing values and duplicate records.
- Validated data types and business rules.
- Calculated revenue, orders, traffic, conversion rate, refund rate, and average order value.
- Compared the latest seven days against the previous seven days.
- Exported results into a multi-sheet Excel report.


## Day 2 – Statistical and Machine Learning Anomaly Detection

- Implemented rolling Z-score statistical anomaly detection.
- Used the previous seven days as a rolling baseline.
- Applied a Z-score threshold of 3 to identify unusual changes.
- Used StandardScaler to normalize numerical features.
- Implemented the Isolation Forest machine learning algorithm.
- Combined statistical and ML detection results.
- Generated explanations for detected anomalies.
- Exported results into an Excel report.

### Day 2 Results
- Records analyzed: 90
- Anomalies detected: 12
- Anomaly detection methods: Rolling Z-score and Isolation Forest
- Generated report: `reports/day2_anomaly_report.xlsx`


## How to Run
```bash
pip install -r requirements.txt
python src/day1.py
```

## Future Enhancements
- Statistical anomaly detection
- Isolation Forest machine learning model
- AI-generated business explanations
- Interactive Streamlit dashboard
- Automated email notifications
- SQL-based alert history
