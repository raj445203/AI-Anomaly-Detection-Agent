
import pandas as pd
import numpy as np
from pathlib import Path

# --------------------------------
# 1. PROJECT PATHS
# --------------------------------

BASE_DIR = Path(__file__).resolve().parent.parent

DATA_DIR = BASE_DIR / "data"
REPORT_DIR = BASE_DIR / "reports"

DATA_DIR.mkdir(exist_ok=True)
REPORT_DIR.mkdir(exist_ok=True)

INPUT_FILE = DATA_DIR / "sales_data.xlsx"
OUTPUT_FILE = REPORT_DIR / "day1_sales_report.xlsx"


# --------------------------------
# 2. GENERATE SAMPLE SALES DATA
# --------------------------------

def generate_sales_data():

    np.random.seed(42)

    dates = pd.date_range(
        start="2026-01-01",
        periods=90,
        freq="D"
    )

    traffic = np.random.randint(800, 2000, 90)

    conversion = np.random.uniform(0.025, 0.055, 90)

    orders = (traffic * conversion).astype(int)

    average_order_value = np.random.uniform(800, 1500, 90)

    revenue = orders * average_order_value

    marketing_cost = traffic * np.random.uniform(2, 5, 90)

    refunds = np.random.binomial(orders, 0.04)

    df = pd.DataFrame({
        "date": dates,
        "traffic": traffic,
        "orders": orders,
        "revenue": revenue.round(2),
        "marketing_cost": marketing_cost.round(2),
        "refunds": refunds
    })

    # Introduce data quality issues for testing
    df.loc[5, "marketing_cost"] = np.nan

    df = pd.concat(
        [df, df.iloc[[10]]],
        ignore_index=True
    )

    df.to_excel(INPUT_FILE, index=False)

    print("Sample sales dataset created!")


# --------------------------------
# 3. LOAD DATA
# --------------------------------

def load_data():

    df = pd.read_excel(INPUT_FILE)

    print("\nOriginal dataset shape:", df.shape)

    print("\nDataset preview:")
    print(df.head())

    return df


# --------------------------------
# 4. DATA CLEANING
# --------------------------------

def clean_data(df):

    print("\nCleaning started...")

    # Standardize column names
    df.columns = df.columns.str.strip().str.lower()

    # Validate required columns
    required_columns = [
        "date", "traffic", "orders",
        "revenue", "marketing_cost", "refunds"
    ]

    missing_columns = set(required_columns) - set(df.columns)

    if missing_columns:
        raise ValueError(f"Missing columns: {missing_columns}")

    # Convert date
    df["date"] = pd.to_datetime(
        df["date"], errors="coerce"
    )

    # Convert numeric columns
    numeric_columns = [
        "traffic", "orders", "revenue",
        "marketing_cost", "refunds"
    ]

    for col in numeric_columns:
        df[col] = pd.to_numeric(
            df[col], errors="coerce"
        )

    # Remove rows with invalid dates
    df = df.dropna(subset=["date"])

    # Remove duplicate dates
    df = df.drop_duplicates(
        subset=["date"], keep="first"
    )

    # Replace negative values with missing values
    for col in numeric_columns:
        df.loc[df[col] < 0, col] = np.nan

    # Remove rows missing critical metrics
    critical_columns = [
        "traffic", "orders", "revenue", "refunds"
    ]

    df = df.dropna(subset=critical_columns)

    # Impute missing marketing cost
    df["marketing_cost"] = df["marketing_cost"].fillna(
        df["marketing_cost"].median()
    )

    # Sort by date
    df = df.sort_values("date").reset_index(drop=True)

    # Validate logical relationships
    if (df["orders"] > df["traffic"]).any():
        raise ValueError("Orders cannot exceed traffic.")

    if (df["refunds"] > df["orders"]).any():
        raise ValueError("Refunds cannot exceed orders.")

    print("\nCleaning completed!")
    print("Cleaned dataset shape:", df.shape)

    return df


# --------------------------------
# 5. KPI CALCULATION
# --------------------------------

def calculate_kpis(df):

    total_revenue = df["revenue"].sum()
    total_orders = df["orders"].sum()
    total_traffic = df["traffic"].sum()

    total_marketing_cost = df["marketing_cost"].sum()
    total_refunds = df["refunds"].sum()

    conversion_rate = (
        total_orders / total_traffic
    ) * 100

    refund_rate = (
        total_refunds / total_orders
    ) * 100

    average_order_value = (
        total_revenue / total_orders
    )

    kpis = pd.DataFrame({
        "Metric": [
            "Total Revenue",
            "Total Orders",
            "Total Traffic",
            "Marketing Cost",
            "Total Refunds",
            "Conversion Rate (%)",
            "Refund Rate (%)",
            "Average Order Value"
        ],
        "Value": [
            round(total_revenue, 2),
            total_orders,
            total_traffic,
            round(total_marketing_cost, 2),
            total_refunds,
            round(conversion_rate, 2),
            round(refund_rate, 2),
            round(average_order_value, 2)
        ]
    })

    return kpis


# --------------------------------
# 6. LAST 7 DAYS COMPARISON
# --------------------------------

def compare_periods(df):

    latest_date = df["date"].max()

    current_start = latest_date - pd.Timedelta(days=6)
    previous_start = latest_date - pd.Timedelta(days=13)

    current = df[
        df["date"] >= current_start
    ]

    previous = df[
        (df["date"] >= previous_start) &
        (df["date"] < current_start)
    ]

    if len(current) != 7 or len(previous) != 7:
        raise ValueError("Expected 7 complete days in both periods.")

    metrics = [
        "revenue",
        "orders",
        "traffic",
        "marketing_cost",
        "refunds"
    ]

    results = []

    for metric in metrics:

        current_value = current[metric].sum()
        previous_value = previous[metric].sum()

        if previous_value == 0:
            change = np.nan
        else:
            change = (
                (current_value - previous_value)
                / previous_value
            ) * 100

        results.append({
            "Metric": metric,
            "Previous 7 Days": round(previous_value, 2),
            "Latest 7 Days": round(current_value, 2),
            "Change (%)": round(change, 2)
        })

    # Compare conversion rate as a rate, not a sum
    previous_conversion = (
        previous["orders"].sum()
        / previous["traffic"].sum()
    ) * 100

    current_conversion = (
        current["orders"].sum()
        / current["traffic"].sum()
    ) * 100

    conversion_change = (
        (current_conversion - previous_conversion)
        / previous_conversion
    ) * 100 if previous_conversion else np.nan

    results.append({
        "Metric": "conversion_rate",
        "Previous 7 Days": round(previous_conversion, 2),
        "Latest 7 Days": round(current_conversion, 2),
        "Change (%)": round(conversion_change, 2)
    })

    return pd.DataFrame(results)


# --------------------------------
# 7. DATA QUALITY SUMMARY
# --------------------------------

def data_quality_summary(original, cleaned):

    summary = pd.DataFrame({
        "Check": [
            "Original Records",
            "Cleaned Records",
            "Duplicate Records Removed",
            "Remaining Missing Values"
        ],
        "Result": [
            len(original),
            len(cleaned),
            len(original) - len(cleaned),
            int(cleaned.isnull().sum().sum())
        ]
    })

    return summary


# --------------------------------
# 8. SAVE EXCEL REPORT
# --------------------------------

def save_report(df, kpis, comparison, quality):

    with pd.ExcelWriter(OUTPUT_FILE) as writer:

        df.to_excel(
            writer, sheet_name="Cleaned Data", index=False
        )

        kpis.to_excel(
            writer, sheet_name="KPI Summary", index=False
        )

        comparison.to_excel(
            writer, sheet_name="7 Day Comparison", index=False
        )

        quality.to_excel(
            writer, sheet_name="Data Quality", index=False
        )

    print("\nExcel report generated successfully!")


# --------------------------------
# 9. MAIN EXECUTION
# --------------------------------

def main():

    generate_sales_data()

    original_df = load_data()

    clean_df = clean_data(original_df)

    kpis = calculate_kpis(clean_df)

    comparison = compare_periods(clean_df)

    quality = data_quality_summary(
        original_df, clean_df
    )

    print("\n========== KPI SUMMARY ==========")
    print(kpis.to_string(index=False))

    print("\n========== 7 DAY COMPARISON ==========")
    print(comparison.to_string(index=False))

    print("\n========== DATA QUALITY ==========")
    print(quality.to_string(index=False))

    save_report(
        clean_df, kpis, comparison, quality
    )


if __name__ == "__main__":
    main()
