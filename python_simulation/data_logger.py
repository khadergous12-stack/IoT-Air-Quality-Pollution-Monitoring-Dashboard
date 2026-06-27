"""
data_logger.py

Handles writing sensor readings + classification results to a CSV log
file. Used by both the simulation runner and the dashboard to persist
historical data for charts and reports.
"""

import csv
import os

CSV_HEADERS = [
    "timestamp",
    "mq135_value",
    "temperature",
    "humidity",
    "category",
    "alert_triggered",
    "scenario",
]


class DataLogger:
    def __init__(self, filepath):
        self.filepath = filepath
        self._ensure_file_exists()

    def _ensure_file_exists(self):
        os.makedirs(os.path.dirname(self.filepath), exist_ok=True)
        if not os.path.exists(self.filepath):
            with open(self.filepath, mode="w", newline="") as f:
                writer = csv.writer(f)
                writer.writerow(CSV_HEADERS)

    def log(self, reading: dict, category: str, alert_triggered: bool):
        with open(self.filepath, mode="a", newline="") as f:
            writer = csv.writer(f)
            writer.writerow([
                reading["timestamp"],
                reading["mq135_value"],
                reading["temperature"],
                reading["humidity"],
                category,
                "YES" if alert_triggered else "NO",
                reading.get("scenario", ""),
            ])

    def read_all(self):
        """Return all logged rows as a list of dicts."""
        if not os.path.exists(self.filepath):
            return []
        with open(self.filepath, mode="r", newline="") as f:
            reader = csv.DictReader(f)
            return list(reader)
