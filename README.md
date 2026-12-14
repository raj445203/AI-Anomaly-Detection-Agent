# NEXUS – AI-Powered Business Monitoring & Anomaly Detection Agent

## Project Overview

NEXUS is a Python-based business monitoring system that analyzes sales data, detects unusual business patterns using statistical analysis and machine learning, generates business explanations, stores anomaly history, and sends automated email alerts.

The project demonstrates how data analytics and machine learning can help businesses monitor performance and identify potential operational issues.

## Key Features

- **Data Processing:** Data cleaning, duplicate removal, missing-value handling, and validation.
- **KPI Analysis:** Revenue, orders, traffic, conversion rate, average order value, and refund rate.
- **Statistical Anomaly Detection:** Rolling statistical baselines and Z-score analysis.
- **Machine Learning:** Isolation Forest for detecting unusual combinations of business metrics.
- **Business Insights:** Rule-based explanations of detected anomalies.
- **Database Integration:** SQLite database for storing historical anomaly records.
- **Email Notifications:** Automated Gmail alerts for newly detected anomalies.
- **Interactive Dashboard:** Streamlit dashboard for business performance monitoring and anomaly analysis.
- **Excel Reporting:** Exportable reports for analysis and investigation.

## Technology Stack

| Category | Tools |
|---|---|
| Programming | Python |
| Data Analysis | Pandas, NumPy |
| Visualization | Matplotlib, Plotly |
| Machine Learning | Scikit-learn |
| Dashboard | Streamlit |
| Database | SQLite |
| Reporting | Excel, OpenPyXL |
| Notifications | SMTP, Gmail |
| Version Control | Git, GitHub |

## Project Workflow

1. Load and clean sales data.
2. Calculate business KPIs and compare recent performance.
3. Detect anomalies using statistical methods.
4. Apply Isolation Forest to identify unusual metric combinations.
5. Generate rule-based business explanations.
6. Store detected anomalies in SQLite.
7. Send email notifications for new anomalies.
8. Display results through an interactive Streamlit dashboard.

## Project Structure

```text
AI-Anomaly-Detection-Agent/
│
├── data/
│
├── reports/
│   ├── day1_sales_report.xlsx
│   ├── day2_anomaly_report.xlsx
│   ├── day3_insights_report.xlsx
│   └── nexus_history.db
│
├── src/
│   ├── day1.py
│   ├── day2.py
│   ├── ai_insights.py
│   ├── generate_insights.py
│   ├── database.py
│   ├── email_alerts.py
│   └── app.py
│
├── requirements.txt
├── .gitignore
└── README.md
```

## Installation and Setup

Clone the repository:

```bash
git clone https://github.com/raj445203/AI-Anomaly-Detection-Agent.git
cd AI-Anomaly-Detection-Agent
```

Install dependencies:

```bash
pip install -r requirements.txt
```

Run the data processing and analysis scripts:

```bash
python src/day1.py
python src/day2.py
python src/generate_insights.py
python src/database.py
```

Run the Streamlit dashboard:

```bash
python -m streamlit run src/app.py
```

## Email Configuration

Create a `.env` file in the project root:

```env
EMAIL_ADDRESS=your_email@gmail.com
EMAIL_PASSWORD=your_google_app_password
ALERT_RECEIVER=receiver@gmail.com
```

Use a Google App Password for SMTP authentication. Never upload `.env` or email credentials to GitHub.

Run email notifications:

```bash
python src/email_alerts.py
```

## Anomaly Detection Methods

**1. Statistical Detection**

Uses rolling averages, rolling standard deviations, and Z-scores to identify unusual changes in business metrics.

**2. Isolation Forest**

A machine learning algorithm that identifies unusual combinations of business metrics.

**3. Combined Detection**

Combines statistical and machine learning flags to identify records requiring investigation.

## Important Project Notes

- The project uses synthetic sales data for development and controlled anomaly testing.
- Business explanations are generated using Python-based rules, not a generative AI model.
- Isolation Forest is an exploratory model trained on the available dataset.
- Detected anomalies are potential unusual patterns and should be investigated before being treated as actual business problems.

## Learning Outcomes

- Practical data cleaning and exploratory data analysis.
- KPI development and business performance monitoring.
- Statistical anomaly detection.
- Unsupervised machine learning with Isolation Forest.
- Python and SQLite database integration.
- Automated email notifications.
- Interactive dashboard development using Streamlit.

## Future Enhancements

- Integrate a large language model for richer business explanations.
- Add real-time data ingestion.
- Improve anomaly prioritization and severity scoring.
- Introduce user authentication and dashboard access control.
- Deploy the application online.

## Author

**Bhojraj Salunke**

GitHub: https://github.com/raj445203

Project: NEXUS – AI-Powered Business Monitoring & Anomaly Detection Agent
