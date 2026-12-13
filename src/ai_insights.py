
import pandas as pd


def generate_business_insight(row):

    insights = []

    # Revenue analysis
    if row["revenue_anomaly"]:
        if row["revenue_zscore"] > 0:
            insights.append(
                "Revenue increased unusually. Investigate successful "
                "campaigns, promotions or unusual sales activity."
            )
        else:
            insights.append(
                "Revenue dropped unusually. Investigate sales performance "
                "and changes in customer demand."
            )

    # Orders analysis
    if row["orders_anomaly"]:
        if row["orders_zscore"] > 0:
            insights.append(
                "Order volume increased unusually. Check traffic and "
                "promotional activities."
            )
        else:
            insights.append(
                "Order volume decreased unusually. Check website traffic "
                "and customer activity."
            )

    # Traffic analysis
    if row["traffic_anomaly"]:
        insights.append(
            "Website traffic changed unusually. Review traffic sources "
            "and marketing campaigns."
        )

    # Marketing cost analysis
    if row["marketing_cost_anomaly"]:
        insights.append(
            "Marketing expenditure changed unusually. Review campaign "
            "spending and its impact on revenue."
        )

    # Refund analysis
    if row["refunds_anomaly"]:
        insights.append(
            "Refund activity changed unusually. Investigate product "
            "quality, delivery issues and customer complaints."
        )

    # Machine learning analysis
    if row["ml_anomaly"]:
        insights.append(
            "Isolation Forest detected an unusual combination of business metrics."
        )

    if not insights:
        return "No significant unusual business pattern detected."

    return " ".join(insights)


if __name__ == "__main__":
    print("NEXUS business insight module created successfully!")
