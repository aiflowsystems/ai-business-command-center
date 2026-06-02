def analyze_business_health(categories):
    total_score = 0
    strong_categories = 0
    weak_categories = 0

    for category in categories:
        score = int(category["score"])
        total_score += score

        if score >= 80:
            strong_categories += 1

        if score < 75:
            weak_categories += 1

    total_categories = len(categories)

    health_score = round(
        total_score / total_categories,
        1
    )

    if health_score >= 85:
        business_status = "Excellent"

    elif health_score >= 75:
        business_status = "Healthy"

    else:
        business_status = "Needs Attention"

    return {
        "health_score": health_score,
        "business_status": business_status,
        "strong_categories": strong_categories,
        "weak_categories": weak_categories
    }