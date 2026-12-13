
import pandas as pd
from pathlib import Path
from ai_insights import generate_business_insight

# Project paths
BASE_DIR = Path(__file__).resolve().parent.parent

INPUT_FILE = BASE_DIR / "reports" / "day2_anomaly_report.xlsx"
OUTPUT_FILE = BASE_DIR / "reports" / "day3_insights_report.xlsx"

# Load anomaly results
df = pd.read_excel(INPUT_FILE, sheet_name="All Results")

print("Anomaly data loaded:", df.shape)

# Convert anomaly flags into proper Boolean values
flag_columns = [
    "revenue_anomaly",
    "orders_anomaly",
    "traffic_anomaly",
    "marketing_cost_anomaly",
    "refunds_anomaly",
    "ml_anomaly",
    "statistical_anomaly",
    "final_anomaly"
]

for col in flag_columns:
    df[col] = (
        df[col].astype(str).str.lower()
        .isin(["true", "1", "yes"])
    )

# Generate business explanations
df["business_insight"] = df.apply(
    generate_business_insight, axis=1
)

# Keep only detected anomalies
anomaly_insights = df[df["final_anomaly"]].copy()

# Export results
with pd.ExcelWriter(OUTPUT_FILE, engine="openpyxl") as writer:
    df.to_excel(writer, sheet_name="All Results", index=False)
    anomaly_insights.to_excel(
        writer, sheet_name="Anomaly Insights", index=False
    )

print("\n========== NEXUS INSIGHT SUMMARY ==========")
print("Total records:", len(df))
print("Detected anomalies:", len(anomaly_insights))
print("Business insights generated:", len(anomaly_insights))
print("\n========== SAMPLE BUSINESS INSIGHTS ==========")

for _, row in anomaly_insights.head(5).iterrows():
    print("\nDate:", row["date"])
    print("Reason:", row["anomaly_reason"])
    print("Business Insight:", row["business_insight"])

print("\nReport saved:", OUTPUT_FILE)
