import csv
import json
from pathlib import Path
from modules.health_analyzer import analyze_business_health
from modules.alert_engine import generate_alerts
from modules.recommendation_engine import generate_recommendations
from modules.report_generator import generate_command_center_report

with open("config.json", "r", encoding="utf-8") as file:
    config = json.load(file)

output_folder = config["output_folder"]

Path(output_folder).mkdir(exist_ok=True)

categories = []

with open(
    "business_overview.csv",
    "r",
    encoding="utf-8"
) as file:
    reader = csv.DictReader(file)

    for row in reader:
        categories.append(row)

health_summary = analyze_business_health(categories)
alerts = generate_alerts(categories)
recommendations = generate_recommendations(categories)
command_center_report = generate_command_center_report(
    health_summary,
    alerts,
    recommendations
)

print("AI Business Command Center")
print("==========================")
print()

print(
    f"Business categories loaded: "
    f"{len(categories)}"
)

for category in categories:
    print(
        f"{category['category']} - "
        f"{category['score']}"
    )

print()
print("BUSINESS HEALTH")
print("---------------")
print(f"Health Score: {health_summary['health_score']}")
print(f"Status: {health_summary['business_status']}")
print(f"Strong Categories: {health_summary['strong_categories']}")
print(f"Weak Categories: {health_summary['weak_categories']}")

print()
print("BUSINESS ALERTS")
print("---------------")

for alert in alerts:
    print(alert)

print()
print("RECOMMENDATIONS")
print("---------------")

for recommendation in recommendations:
    print(recommendation)

report_file = (
    Path(output_folder)
    / config["report_file"]
)

with open(report_file, "w", encoding="utf-8") as file:
    file.write(command_center_report)

print()
print(f"Business command center report generated: {report_file}")
