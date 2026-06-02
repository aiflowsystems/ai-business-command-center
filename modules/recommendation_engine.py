def generate_recommendations(categories):
    recommendations = []

    for category in categories:
        name = category["category"]
        score = int(category["score"])

        if score >= 85:
            recommendations.append(
                f"Maintain strong performance in {name}."
            )

        elif score < 75:
            recommendations.append(
                f"Create an improvement plan for {name}."
            )

    return recommendations