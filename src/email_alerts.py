
import os
import sqlite3
import smtplib

from pathlib import Path
from email.message import EmailMessage
from dotenv import load_dotenv

BASE_DIR = Path(__file__).resolve().parent.parent

load_dotenv(BASE_DIR / ".env")

DB_PATH = BASE_DIR / "reports" / "nexus_history.db"

EMAIL_ADDRESS = os.getenv("EMAIL_ADDRESS")
EMAIL_PASSWORD = os.getenv("EMAIL_PASSWORD")
ALERT_RECEIVER = os.getenv("ALERT_RECEIVER")


def send_email_alerts():

    if not all([EMAIL_ADDRESS, EMAIL_PASSWORD, ALERT_RECEIVER]):
        print("Email configuration missing. Check your .env file.")
        return

    conn = sqlite3.connect(DB_PATH)

    # Track which anomalies have already generated emails
    conn.execute("""
        CREATE TABLE IF NOT EXISTS notification_log (
            anomaly_id INTEGER PRIMARY KEY,
            sent_at TEXT DEFAULT CURRENT_TIMESTAMP
        )
    """)
    conn.commit()

    # Fetch anomalies that have not been emailed
    anomalies = conn.execute("""
        SELECT
            a.id,
            a.date,
            a.revenue,
            a.orders,
            a.anomaly_reason,
            a.business_insight
        FROM anomaly_history a
        LEFT JOIN notification_log n
            ON a.id = n.anomaly_id
        WHERE n.anomaly_id IS NULL
        ORDER BY a.date DESC
    """).fetchall()

    if not anomalies:
        print("No new anomalies to notify.")
        conn.close()
        return

    try:
        with smtplib.SMTP_SSL("smtp.gmail.com", 465) as server:

            server.login(EMAIL_ADDRESS, EMAIL_PASSWORD)

            for anomaly in anomalies:

                anomaly_id, date, revenue, orders, reason, insight = anomaly

                message = EmailMessage()
                message["Subject"] = f"NEXUS Alert: Business Anomaly - {date}"
                message["From"] = EMAIL_ADDRESS
                message["To"] = ALERT_RECEIVER

                message.set_content(f"""
NEXUS AI BUSINESS MONITOR
-------------------------

A new business anomaly has been detected.

Date: {date}
Revenue: {revenue}
Orders: {orders}

Detection Reason:
{reason}

Business Insight:
{insight}

Please investigate this unusual business activity.

-- NEXUS Monitoring System
                """)

                server.send_message(message)

                conn.execute(
                    "INSERT INTO notification_log (anomaly_id) VALUES (?)",
                    (anomaly_id,)
                )
                conn.commit()

                print(f"Email alert sent for anomaly ID: {anomaly_id}")

        print("\nAll new email alerts processed successfully!")

    except Exception as error:
        print("Email sending failed:", error)

    finally:
        conn.close()


if __name__ == "__main__":
    send_email_alerts()
