def generate_alerts(categories):
    alerts = []

    for category in categories:
        score = int(category["score"])

        if score < 75:
            alerts.append(
                f"Alert: {category['category']} requires attention."
            )

    return alerts