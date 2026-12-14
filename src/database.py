
import sqlite3
from pathlib import Path
import pandas as pd

BASE_DIR = Path(__file__).resolve().parent.parent
DB_PATH = BASE_DIR / "reports" / "nexus_history.db"


def create_database():

    conn = sqlite3.connect(DB_PATH)

    conn.execute("""
        CREATE TABLE IF NOT EXISTS anomaly_history (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            date TEXT,
            revenue REAL,
            orders INTEGER,
            traffic INTEGER,
            marketing_cost REAL,
            refunds INTEGER,
            anomaly_score REAL,
            anomaly_reason TEXT,
            business_insight TEXT
        )
    """)

    conn.commit()
    conn.close()

    print("NEXUS database created successfully!")


def save_anomalies():

    file_path = BASE_DIR / "reports" / "day3_insights_report.xlsx"

    df = pd.read_excel(
        file_path,
        sheet_name="Anomaly Insights"
    )

    conn = sqlite3.connect(DB_PATH)

    for _, row in df.iterrows():

        conn.execute("""
            INSERT INTO anomaly_history (
                date, revenue, orders, traffic,
                marketing_cost, refunds, anomaly_score,
                anomaly_reason, business_insight
            )
            SELECT ?, ?, ?, ?, ?, ?, ?, ?, ?
            WHERE NOT EXISTS (
                SELECT 1 FROM anomaly_history
                WHERE date = ? AND anomaly_reason = ?
            )
        """, (
            str(row["date"]),
            row["revenue"],
            row["orders"],
            row["traffic"],
            row["marketing_cost"],
            row["refunds"],
            row["anomaly_score"],
            row["anomaly_reason"],
            row["business_insight"],
            str(row["date"]),
            row["anomaly_reason"]
        ))

    conn.commit()

    count = conn.execute(
        "SELECT COUNT(*) FROM anomaly_history"
    ).fetchone()[0]

    conn.close()

    print("Anomalies saved successfully!")
    print("Total anomaly records in database:", count)


def view_anomaly_history():

    conn = sqlite3.connect(DB_PATH)

    history = pd.read_sql_query(
        "SELECT * FROM anomaly_history ORDER BY date DESC",
        conn
    )

    conn.close()

    print("\n========== NEXUS ANOMALY HISTORY ==========")
    print(history.to_string(index=False))


if __name__ == "__main__":

    create_database()
    save_anomalies()
    view_anomaly_history()
