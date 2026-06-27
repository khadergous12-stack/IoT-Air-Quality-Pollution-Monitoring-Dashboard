"""
sensor_simulator.py

Generates virtual sensor readings for the IoT Air Quality & Pollution
Monitoring Dashboard project. This module replaces physical hardware
(MQ135, DHT11/DHT22) when real sensors are not available.

Simulation scenarios supported:
  - normal       : clean air, typical indoor/outdoor conditions
  - moderate      : mildly elevated pollution
  - smoke_leak    : sudden gas/smoke spike (simulates a leak event)
  - hazardous     : sustained high pollution

Each call to generate_reading() returns one sample. Random noise is
added so consecutive readings look realistic rather than static.
"""

import random
import time


class SensorSimulator:
    """Generates virtual MQ135 (air quality) and DHT (temp/humidity) readings."""

    # Base MQ135 ranges per scenario (raw ADC-like value, matches arduino_code thresholds)
    SCENARIO_RANGES = {
        "normal":      (300, 1100),
        "moderate":    (1200, 1900),
        "smoke_leak":  (2800, 3500),
        "hazardous":   (3100, 4095),
    }

    def __init__(self, scenario="normal", seed=None):
        self.set_scenario(scenario)
        if seed is not None:
            random.seed(seed)
        # Base ambient values that drift slightly over time for realism
        self._base_temp = 27.0
        self._base_humidity = 55.0

    def set_scenario(self, scenario):
        if scenario not in self.SCENARIO_RANGES:
            raise ValueError(
                f"Unknown scenario '{scenario}'. Choose from {list(self.SCENARIO_RANGES)}"
            )
        self.scenario = scenario

    def _drift_ambient(self):
        # Small random walk so temp/humidity feel continuous, not jumpy
        self._base_temp += random.uniform(-0.2, 0.2)
        self._base_humidity += random.uniform(-0.5, 0.5)
        self._base_temp = max(18.0, min(40.0, self._base_temp))
        self._base_humidity = max(20.0, min(90.0, self._base_humidity))

    def generate_reading(self):
        """Return one simulated sensor sample as a dict."""
        low, high = self.SCENARIO_RANGES[self.scenario]
        mq135_value = random.randint(low, high)

        self._drift_ambient()
        temperature = round(self._base_temp + random.uniform(-0.5, 0.5), 1)
        humidity = round(self._base_humidity + random.uniform(-1.0, 1.0), 1)

        return {
            "timestamp": time.strftime("%Y-%m-%d %H:%M:%S"),
            "mq135_value": mq135_value,
            "temperature": temperature,
            "humidity": humidity,
            "scenario": self.scenario,
        }


if __name__ == "__main__":
    # Quick manual test
    sim = SensorSimulator(scenario="normal")
    for _ in range(5):
        print(sim.generate_reading())
