"""
chart_generator.py

Generates visualization charts from logged sensor data using matplotlib.
Produces:
  - air_quality_trend.png : MQ135 value over time with threshold lines
  - temp_humidity_trend.png : temperature & humidity over time

Charts are saved into the outputs/ folder.
"""

import os
import matplotlib
matplotlib.use("Agg")  # headless rendering, no display needed
import matplotlib.pyplot as plt

from aqi_classifier import THRESHOLD_MODERATE, THRESHOLD_POOR, THRESHOLD_HAZARDOUS


def generate_air_quality_chart(rows, output_path):
    """rows: list of dicts from DataLogger.read_all()"""
    if not rows:
        print("No data available to chart.")
        return

    indices = list(range(len(rows)))
    mq135_values = [int(r["mq135_value"]) for r in rows]

    plt.figure(figsize=(10, 5))
    plt.plot(indices, mq135_values, color="#2E75B6", marker="o", markersize=3, label="MQ135 Value")

    plt.axhline(THRESHOLD_MODERATE, color="gold", linestyle="--", linewidth=1, label="Moderate threshold")
    plt.axhline(THRESHOLD_POOR, color="orange", linestyle="--", linewidth=1, label="Poor threshold")
    plt.axhline(THRESHOLD_HAZARDOUS, color="red", linestyle="--", linewidth=1, label="Hazardous threshold")

    plt.title("Air Quality (MQ135) Trend")
    plt.xlabel("Reading #")
    plt.ylabel("MQ135 Raw Value")
    plt.legend(loc="upper left", fontsize=8)
    plt.tight_layout()
    plt.savefig(output_path, dpi=150)
    plt.close()
    print(f"Saved chart: {output_path}")


def generate_temp_humidity_chart(rows, output_path):
    if not rows:
        print("No data available to chart.")
        return

    indices = list(range(len(rows)))
    temps = [float(r["temperature"]) for r in rows]
    humidity = [float(r["humidity"]) for r in rows]

    fig, ax1 = plt.subplots(figsize=(10, 5))

    ax1.set_xlabel("Reading #")
    ax1.set_ylabel("Temperature (°C)", color="#D9534F")
    ax1.plot(indices, temps, color="#D9534F", marker="o", markersize=3, label="Temperature")
    ax1.tick_params(axis="y", labelcolor="#D9534F")

    ax2 = ax1.twinx()
    ax2.set_ylabel("Humidity (%)", color="#2E75B6")
    ax2.plot(indices, humidity, color="#2E75B6", marker="s", markersize=3, label="Humidity")
    ax2.tick_params(axis="y", labelcolor="#2E75B6")

    plt.title("Temperature & Humidity Trend")
    fig.tight_layout()
    plt.savefig(output_path, dpi=150)
    plt.close()
    print(f"Saved chart: {output_path}")


def generate_all_charts(csv_rows, output_dir):
    os.makedirs(output_dir, exist_ok=True)
    generate_air_quality_chart(csv_rows, os.path.join(output_dir, "air_quality_trend.png"))
    generate_temp_humidity_chart(csv_rows, os.path.join(output_dir, "temp_humidity_trend.png"))
