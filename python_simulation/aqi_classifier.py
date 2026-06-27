"""
aqi_classifier.py

Classifies a raw MQ135 air-quality value into a pollution category and
determines whether an alert should be triggered. Thresholds mirror the
ESP32 firmware in arduino_code/air_quality_monitor.ino so simulated and
real hardware behavior stay consistent.
"""

THRESHOLD_MODERATE = 1200
THRESHOLD_POOR = 2000
THRESHOLD_HAZARDOUS = 3000

CATEGORIES = ["Good", "Moderate", "Poor", "Hazardous"]


def classify(mq135_value: int) -> str:
    """Classify a raw MQ135 reading into Good / Moderate / Poor / Hazardous."""
    if mq135_value < THRESHOLD_MODERATE:
        return "Good"
    elif mq135_value < THRESHOLD_POOR:
        return "Moderate"
    elif mq135_value < THRESHOLD_HAZARDOUS:
        return "Poor"
    else:
        return "Hazardous"


def is_alert(category: str) -> bool:
    """Return True if the category should trigger a buzzer/LED/dashboard alert."""
    return category in ("Poor", "Hazardous")


def alert_message(category: str) -> str:
    """Human-readable alert text for the given category."""
    messages = {
        "Good": "Air quality is Good. No action needed.",
        "Moderate": "Air quality is Moderate. Sensitive individuals should be cautious.",
        "Poor": "ALERT: Air quality is Poor. Consider ventilating the area.",
        "Hazardous": "CRITICAL ALERT: Hazardous air quality detected! Evacuate or ventilate immediately.",
    }
    return messages.get(category, "Unknown category.")
