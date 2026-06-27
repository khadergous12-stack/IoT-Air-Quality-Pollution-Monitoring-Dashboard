"""
report_generator.py

Generates a human-readable Air Quality Report (text format) and a
structured CSV report from logged sensor data, as required by the
project spec. Saved into the reports/ folder.
"""

import os
import csv
from datetime import datetime


def generate_text_report(rows, output_path):
    if not rows:
        content = "No sensor data available. Run the simulation first.\n"
        with open(output_path, "w") as f:
            f.write(content)
        return

    good = sum(1 for r in rows if r["category"] == "Good")
    moderate = sum(1 for r in rows if r["category"] == "Moderate")
    poor = sum(1 for r in rows if r["category"] == "Poor")
    hazardous = sum(1 for r in rows if r["category"] == "Hazardous")
    alerts = sum(1 for r in rows if r["alert_triggered"] == "YES")

    avg_temp = sum(float(r["temperature"]) for r in rows) / len(rows)
    avg_humidity = sum(float(r["humidity"]) for r in rows) / len(rows)
    avg_mq135 = sum(int(r["mq135_value"]) for r in rows) / len(rows)

    lines = []
    lines.append("=" * 55)
    lines.append("AIR QUALITY & POLLUTION MONITORING REPORT")
    lines.append("=" * 55)
    lines.append(f"Generated on : {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
    lines.append(f"Total readings logged : {len(rows)}")
    lines.append("")
    lines.append("-- Summary --")
    lines.append(f"Average MQ135 value : {avg_mq135:.1f}")
    lines.append(f"Average Temperature : {avg_temp:.1f} C")
    lines.append(f"Average Humidity    : {avg_humidity:.1f} %")
    lines.append("")
    lines.append("-- Category Breakdown --")
    lines.append(f"Good      : {good}")
    lines.append(f"Moderate  : {moderate}")
    lines.append(f"Poor      : {poor}")
    lines.append(f"Hazardous : {hazardous}")
    lines.append(f"Total alerts triggered : {alerts}")
    lines.append("")
    lines.append("-- Latest Reading --")
    last = rows[-1]
    lines.append(f"Timestamp   : {last['timestamp']}")
    lines.append(f"MQ135 Value : {last['mq135_value']}")
    lines.append(f"Temperature : {last['temperature']} C")
    lines.append(f"Humidity    : {last['humidity']} %")
    lines.append(f"Category    : {last['category']}")
    lines.append(f"Alert       : {last['alert_triggered']}")
    lines.append("=" * 55)

    with open(output_path, "w") as f:
        f.write("\n".join(lines) + "\n")
    print(f"Saved text report: {output_path}")


def generate_csv_report(rows, output_path):
    if not rows:
        print("No data available for CSV report.")
        return
    with open(output_path, "w", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=rows[0].keys())
        writer.writeheader()
        writer.writerows(rows)
    print(f"Saved CSV report: {output_path}")


def generate_all_reports(rows, output_dir):
    os.makedirs(output_dir, exist_ok=True)
    generate_text_report(rows, os.path.join(output_dir, "air_quality_report.txt"))
    generate_csv_report(rows, os.path.join(output_dir, "air_quality_report.csv"))
