# IoT-Based Air Quality & Pollution Monitoring Dashboard

An IoT system that measures air quality parameters (gas/CO2 index, temperature, humidity) in real time, classifies pollution levels, triggers alerts, and visualizes data on a live dashboard.

## Overview

This project monitors environmental air quality using an MQ135 gas sensor and a DHT11/DHT22 temperature-humidity sensor connected to an ESP32. Readings are classified into Good, Moderate, Poor, or Hazardous categories, and alerts are triggered via buzzer/LED when pollution crosses safe thresholds. Since hardware access is not guaranteed for all students, this project includes a full Python-based virtual simulation that mirrors the exact same logic, so the project is completely runnable without any physical components.

## Problem Statement

Manual air quality monitoring is slow, inconsistent, and unavailable in most homes, schools, and small workplaces. This project solves that by providing continuous, automated air quality tracking with real-time alerts, so pollution events (poor ventilation, smoke, gas leaks) can be detected and acted on immediately.

## Components Used

| Component | Role |
|---|---|
| ESP32 | Microcontroller, reads sensors and handles alert logic |
| MQ135 | Detects air quality / gas concentration (CO2, NH3, NOx, etc.) |
| DHT11 / DHT22 | Measures ambient temperature and humidity |
| Buzzer | Audible alert for Poor/Hazardous air quality |
| LEDs (Green/Yellow/Red) | Visual status indicator |
| Python simulation | Software substitute for hardware — same classification logic |

## Architecture

```
Air Quality Sensors (MQ135, DHT11/22)
        |
Microcontroller / Simulation
        |
Data Processing
        |
AQI / Threshold Classification
        |
Cloud Dashboard
        |
Alert Generation
        |
Report / Visualization
```

## Features

- Real-time air quality classification (Good / Moderate / Poor / Hazardous)
- Buzzer and LED alerts on the ESP32 when thresholds are crossed
- Full Python simulation with four pollution scenarios (normal, moderate, smoke leak, hazardous)
- CSV data logging for historical analysis
- Auto-generated trend charts (air quality + temperature/humidity)
- Auto-generated text and CSV reports
- Live HTML dashboard with simulated real-time feed and scenario switching

## Setup

### Hardware path (ESP32)
1. Wire the components as described in `circuit_diagram/`.
2. Open `arduino_code/air_quality_monitor.ino` in the Arduino IDE.
3. Install the `DHT sensor library` (by Adafruit) via Library Manager.
4. Set your Wi-Fi credentials and ThingSpeak API key in the config section if cloud upload is needed.
5. Upload to the ESP32 and open the Serial Monitor at 115200 baud.

### Software simulation path (no hardware required)
1. Install Python 3.9+.
2. From the project root, install dependencies:
   ```
   pip install -r requirements.txt
   ```

## Execution

Run the full simulation, logging, charting, and reporting pipeline with:

```
python main.py
```

This will:
1. Simulate sensor readings across normal, moderate, smoke-leak, and hazardous scenarios
2. Print live classification and alerts to the console
3. Log every reading to `data/sensor_log.csv`
4. Generate trend charts into `outputs/`
5. Generate a summary report into `reports/`

## Dashboard

`dashboard/index.html` is a standalone live dashboard (no backend required) that simulates a real-time sensor feed in the browser. It displays current MQ135/temperature/humidity readings, a live trend chart, an alert banner, and a scenario switcher. Open the file directly in a browser, or deploy the `dashboard/` folder to any static host (e.g. Netlify).

## Sample Output

```
[2026-06-27 08:51:22] MQ135=3185 Temp=27.0C Hum=56.2% -> Hazardous
   >> CRITICAL ALERT: Hazardous air quality detected! Evacuate or ventilate immediately.
```

See `reports/air_quality_report.txt` after running `main.py` for a full summary report.

## Screenshots

See `images/` for the project's screenshot checklist:
- Project folder structure
- Circuit diagram
- Terminal output of `main.py` (sensor readings)
- Air quality alert output
- Dashboard live view
- CSV log
- GitHub repository preview

## Future Improvements

- Add multiple gas sensors (MQ2, PM2.5/PM10 particulate sensors)
- GPS-based pollution mapping for multi-location tracking
- Mobile app push notifications for alerts
- Standard EPA AQI formula instead of raw threshold bands
- AI-based pollution trend prediction
- Solar-powered deployment for outdoor use
- Multi-node city-level dashboard

## Learning Outcomes

- Sensor data acquisition and classification logic
- Threshold-based alert systems
- Embedded firmware development (ESP32/Arduino)
- Building a hardware-free simulation that mirrors real device behavior
- Data logging, visualization, and report generation in Python
- Designing and deploying a live monitoring dashboard

---

Mentored by Umesh Yadav sir.
