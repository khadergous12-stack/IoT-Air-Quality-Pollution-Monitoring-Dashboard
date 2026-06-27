# Interview Preparation

10 interview questions and answers for the IoT-Based Air Quality & Pollution Monitoring Dashboard project.

### 1. Explain your project.
In this project, I built an IoT-based air quality monitoring system that measures pollution-related values using a gas sensor (MQ135) and environmental values like temperature and humidity (DHT11/DHT22). The system processes sensor readings, classifies air quality as Good, Moderate, Poor, or Hazardous, generates alerts when pollution crosses a threshold, and displays the data on a live dashboard. The project also includes a full Python simulation so it runs end-to-end without requiring physical hardware.

### 2. What problem does this project solve?
It solves the problem of monitoring air pollution manually. It helps track air quality in real time and generates alerts the moment pollution levels become unsafe, instead of relying on periodic manual checks.

### 3. Which sensors are used in this project?
An MQ135 sensor for general air quality/gas detection, and a DHT11 or DHT22 sensor for temperature and humidity. The architecture is extendable to add an MQ2 smoke sensor or PM2.5/PM10 particulate sensors.

### 4. Which microcontroller is used, and why?
ESP32, because it has built-in Wi-Fi, making it straightforward to send sensor data to a cloud dashboard like ThingSpeak. Arduino UNO could be used for a simpler offline version, but would need an external Wi-Fi module for connectivity.

### 5. How does the air quality alert system work?
The system reads the MQ135 value and compares it against fixed thresholds. Below 1200 is Good, up to 2000 is Moderate, up to 3000 is Poor (triggers buzzer + alert), and 3000+ is Hazardous (triggers a more urgent pulsing buzzer alert). The same thresholds are used in both the ESP32 firmware and the Python simulation, so behavior is consistent.

### 6. How is IoT used in this project?
Sensor data is collected by the microcontroller and made available through a dashboard, so air quality can be monitored remotely in real time rather than requiring someone to be physically present at the sensor location.

### 7. What output does the project generate?
Live air quality classification, temperature and humidity values, alert status, a real-time dashboard chart, and CSV logs plus a text summary report for historical analysis.

### 8. Why is data logging important in this project?
Logging every reading to CSV makes it possible to analyze pollution trends over time, compare conditions across different periods, and identify when and how often unsafe air quality occurred — rather than only seeing the current instantaneous reading.

### 9. What challenges did you face in this project?
The main challenges were setting realistic threshold values, generating sensor data that behaves believably across different pollution scenarios in the simulation, keeping the simulation logic consistent with the ESP32 firmware logic, and avoiding false alerts from noisy readings.

### 10. How can this project be improved further?
By adding multiple gas sensors (MQ2, PM2.5/PM10), GPS-based pollution mapping across locations, mobile app push notifications, the standard EPA AQI calculation instead of raw threshold bands, AI-based pollution forecasting, solar-powered deployment, and a multi-node city-level dashboard.
