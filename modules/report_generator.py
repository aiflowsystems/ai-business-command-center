def generate_command_center_report(
    health_summary,
    alerts,
    recommendations
):
    alerts_text = "\n".join(alerts)
    recommendations_text = "\n".join(recommendations)

    report = f"""AI Business Command Center Report

Business Health
===============

Health Score: {health_summary['health_score']}
Status: {health_summary['business_status']}
Strong Categories: {health_summary['strong_categories']}
Weak Categories: {health_summary['weak_categories']}

Business Alerts
===============

{alerts_text}

Recommendations
===============

{recommendations_text}
"""

    return report