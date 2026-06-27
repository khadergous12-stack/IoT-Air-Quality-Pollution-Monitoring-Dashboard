"""
main.py

Entry point for the IoT-Based Air Quality & Pollution Monitoring
Dashboard project (virtual simulation mode).

This script:
  1. Simulates sensor readings across multiple pollution scenarios
     (normal -> moderate -> smoke leak -> hazardous)
  2. Classifies each reading and triggers alert messages
  3. Logs every reading to data/sensor_log.csv
  4. Generates trend charts into outputs/
  5. Generates a final report into reports/

Run with:
    python main.py
"""

import os
import sys
import time

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "python_simulation"))

from sensor_simulator import SensorSimulator
from aqi_classifier import classify, is_alert, alert_message
from data_logger import DataLogger
from chart_generator import generate_all_charts
from report_generator import generate_all_reports

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
CSV_LOG_PATH = os.path.join(BASE_DIR, "data", "sensor_log.csv")
OUTPUTS_DIR = os.path.join(BASE_DIR, "outputs")
REPORTS_DIR = os.path.join(BASE_DIR, "reports")

# Scenario sequence to simulate, with reading count per scenario
SCENARIO_PLAN = [
    ("normal", 6),
    ("moderate", 6),
    ("smoke_leak", 5),
    ("hazardous", 5),
    ("normal", 4),  # recovery back to clean air
]

READ_DELAY_SECONDS = 0.3  # kept short for demo speed; raise for a slower live feel


def run_simulation():
    logger = DataLogger(CSV_LOG_PATH)
    print("=" * 55)
    print("IoT Air Quality & Pollution Monitoring Dashboard")
    print("Virtual Simulation Mode")
    print("=" * 55)

    for scenario, count in SCENARIO_PLAN:
        sim = SensorSimulator(scenario=scenario)
        print(f"\n--- Simulating scenario: {scenario.upper()} ---")
        for _ in range(count):
            reading = sim.generate_reading()
            category = classify(reading["mq135_value"])
            triggered = is_alert(category)

            print(f"[{reading['timestamp']}] MQ135={reading['mq135_value']:>4} "
                  f"Temp={reading['temperature']}C Hum={reading['humidity']}% "
                  f"-> {category}")
            if triggered:
                print(f"   >> {alert_message(category)}")

            logger.log(reading, category, triggered)
            time.sleep(READ_DELAY_SECONDS)

    print("\nSimulation complete. Generating charts and reports...")
    rows = logger.read_all()
    generate_all_charts(rows, OUTPUTS_DIR)
    generate_all_reports(rows, REPORTS_DIR)
    print("\nDone. Check data/sensor_log.csv, outputs/, and reports/ for results.")


if __name__ == "__main__":
    run_simulation()
