
import pandas as pd
import numpy as np

from pathlib import Path
from sklearn.ensemble import IsolationForest
from sklearn.preprocessing import StandardScaler


# ---------------------------------------
# 1. PROJECT PATHS
# ---------------------------------------

BASE_DIR = Path(__file__).resolve().parent.parent

INPUT_FILE = BASE_DIR / "reports" / "day1_sales_report.xlsx"
OUTPUT_FILE = BASE_DIR / "reports" / "day2_anomaly_report.xlsx"


# ---------------------------------------
# 2. LOAD CLEANED DATA
# ---------------------------------------

def load_data():

    df = pd.read_excel(
        INPUT_FILE,
        sheet_name="Cleaned Data"
    )

    df["date"] = pd.to_datetime(df["date"])

    df = df.sort_values("date").reset_index(drop=True)

    print("Data loaded successfully:", df.shape)

    return df


# ---------------------------------------
# 3. INJECT SYNTHETIC ANOMALIES
# ---------------------------------------

def inject_anomalies(df):

    df = df.copy()

    df["test_event"] = "Normal"

    # Event 1: Sudden revenue increase
    df.loc[70, "revenue"] *= 3
    df.loc[70, "test_event"] = "Revenue spike"

    # Event 2: Sudden orders and revenue decrease
    df.loc[78, "orders"] = max(
        1, int(df.loc[78, "orders"] * 0.25)
    )

    df.loc[78, "revenue"] *= 0.25
    df.loc[78, "refunds"] = min(
        df.loc[78, "refunds"], df.loc[78, "orders"]
    )
    df.loc[78, "test_event"] = "Sales drop"

    # Event 3: Sudden increase in refunds
    df.loc[84, "refunds"] = min(
        df.loc[84, "orders"],
        max(1, int(df.loc[84, "refunds"] * 5 + 10))
    )

    df.loc[84, "test_event"] = "Refund spike"

    print("\nSynthetic anomalies introduced.")

    return df


# ---------------------------------------
# 4. STATISTICAL ANOMALY DETECTION
# ---------------------------------------

def detect_statistical_anomalies(df):

    df = df.copy()

    metrics = [
        "revenue",
        "orders",
        "traffic",
        "marketing_cost",
        "refunds"
    ]

    for metric in metrics:

        # Use only previous 7 days as baseline
        rolling_mean = (
            df[metric]
            .shift(1)
            .rolling(window=7, min_periods=7)
            .mean()
        )

        rolling_std = (
            df[metric]
            .shift(1)
            .rolling(window=7, min_periods=7)
            .std()
        )

        # Avoid division by zero
        rolling_std = rolling_std.replace(0, np.nan)

        z_score = (
            df[metric] - rolling_mean
        ) / rolling_std

        df[f"{metric}_zscore"] = z_score

        df[f"{metric}_anomaly"] = (
            z_score.abs() >= 3
        )

    return df


# ---------------------------------------
# 5. ISOLATION FOREST
# ---------------------------------------

def detect_ml_anomalies(df):

    df = df.copy()

    features = [
        "revenue",
        "orders",
        "traffic",
        "marketing_cost",
        "refunds"
    ]

    X = df[features].copy()

    # Standardize different metric scales
    scaler = StandardScaler()

    X_scaled = scaler.fit_transform(X)

    # Train Isolation Forest
    model = IsolationForest(
        n_estimators=100,
        contamination=0.05,
        random_state=42
    )

    predictions = model.fit_predict(X_scaled)

    # -1 means anomaly, 1 means normal
    df["ml_anomaly"] = predictions == -1

    df["anomaly_score"] = model.decision_function(
        X_scaled
    )

    return df


# ---------------------------------------
# 6. COMBINE DETECTION RESULTS
# ---------------------------------------

def create_anomaly_report(df):

    df = df.copy()

    anomaly_columns = [
        "revenue_anomaly",
        "orders_anomaly",
        "traffic_anomaly",
        "marketing_cost_anomaly",
        "refunds_anomaly"
    ]

    df["statistical_anomaly"] = df[
        anomaly_columns
    ].any(axis=1)

    df["final_anomaly"] = (
        df["statistical_anomaly"] |
        df["ml_anomaly"]
    )

    def explain_anomaly(row):

        reasons = []

        for metric in [
            "revenue",
            "orders",
            "traffic",
            "marketing_cost",
            "refunds"
        ]:

            if row[f"{metric}_anomaly"]:

                direction = (
                    "increased"
                    if row[f"{metric}_zscore"] > 0
                    else "decreased"
                )

                reasons.append(
                    f"{metric} {direction} unusually"
                )

        if row["ml_anomaly"]:
            reasons.append("Isolation Forest detected an unusual pattern")

        return "; ".join(reasons) if reasons else "No unusual pattern"

    df["anomaly_reason"] = df.apply(
        explain_anomaly, axis=1
    )

    return df


# ---------------------------------------
# 7. DISPLAY RESULTS
# ---------------------------------------

def display_results(df):

    anomalies = df[df["final_anomaly"]].copy()

    print("\n========== ANOMALY SUMMARY ==========")

    print("Total records:", len(df))

    print("Detected anomalies:", len(anomalies))

    print("\n========== DETECTED EVENTS ==========")

    columns = [
        "date",
        "revenue",
        "orders",
        "refunds",
        "test_event",
        "statistical_anomaly",
        "ml_anomaly",
        "anomaly_reason"
    ]

    print(
        anomalies[columns].to_string(index=False)
    )

    return anomalies


# ---------------------------------------
# 8. EXPORT REPORT
# ---------------------------------------

def save_report(df, anomalies):

    with pd.ExcelWriter(OUTPUT_FILE) as writer:

        df.to_excel(
            writer,
            sheet_name="All Results",
            index=False
        )

        anomalies.to_excel(
            writer,
            sheet_name="Anomaly Report",
            index=False
        )

    print("\nReport saved:", OUTPUT_FILE)


# ---------------------------------------
# 9. MAIN FUNCTION
# ---------------------------------------

def main():

    df = load_data()

    df = inject_anomalies(df)

    df = detect_statistical_anomalies(df)

    df = detect_ml_anomalies(df)

    df = create_anomaly_report(df)

    anomalies = display_results(df)

    save_report(df, anomalies)


if __name__ == "__main__":
    main()
