/*
 * IoT-Based Air Quality & Pollution Monitoring Dashboard
 * ESP32 Firmware
 *
 * Hardware:
 *  - ESP32 Dev Board
 *  - MQ135 Air Quality Sensor (analog)
 *  - DHT11 / DHT22 Temperature & Humidity Sensor
 *  - Buzzer (digital output)
 *  - LED indicators (Green / Yellow / Red)
 *  - Optional: ThingSpeak cloud upload over Wi-Fi
 *
 * What this code does:
 *  1. Reads MQ135 gas/air-quality value and DHT temperature/humidity
 *  2. Classifies air quality as Good / Moderate / Poor / Hazardous
 *  3. Drives buzzer + LEDs based on classification
 *  4. Prints readable JSON-style logs to Serial Monitor
 *  5. Sends data to ThingSpeak (if Wi-Fi credentials are set)
 *
 * NOTE: Set WIFI_SSID, WIFI_PASSWORD, and THINGSPEAK_API_KEY before
 * uploading. If you don't have hardware, use the python_simulation/
 * folder instead — it mirrors this exact logic in software.
 */

#include <WiFi.h>
#include <HTTPClient.h>
#include "DHT.h"

// ---------------- USER CONFIG ----------------
const char* WIFI_SSID         = "YOUR_WIFI_SSID";
const char* WIFI_PASSWORD     = "YOUR_WIFI_PASSWORD";
const char* THINGSPEAK_API_KEY = "YOUR_THINGSPEAK_WRITE_API_KEY";
const bool  ENABLE_CLOUD_UPLOAD = false; // set true once Wi-Fi + API key are configured

// ---------------- PIN CONFIG ----------------
#define MQ135_PIN   34   // ADC pin
#define DHTPIN      4
#define DHTTYPE     DHT11   // change to DHT22 if using that sensor
#define BUZZER_PIN  25
#define LED_GREEN   26
#define LED_YELLOW  27
#define LED_RED     14

// ---------------- THRESHOLDS ----------------
// MQ135 raw ADC thresholds (tune after calibration with a reference monitor)
#define THRESHOLD_MODERATE   1200
#define THRESHOLD_POOR       2000
#define THRESHOLD_HAZARDOUS  3000

DHT dht(DHTPIN, DHTTYPE);

unsigned long lastReadMillis = 0;
const unsigned long READ_INTERVAL_MS = 5000;

void setup() {
  Serial.begin(115200);
  pinMode(MQ135_PIN, INPUT);
  pinMode(BUZZER_PIN, OUTPUT);
  pinMode(LED_GREEN, OUTPUT);
  pinMode(LED_YELLOW, OUTPUT);
  pinMode(LED_RED, OUTPUT);

  digitalWrite(BUZZER_PIN, LOW);
  digitalWrite(LED_GREEN, LOW);
  digitalWrite(LED_YELLOW, LOW);
  digitalWrite(LED_RED, LOW);

  dht.begin();

  if (ENABLE_CLOUD_UPLOAD) {
    connectWiFi();
  }

  Serial.println("=== IoT Air Quality & Pollution Monitoring Dashboard ===");
  Serial.println("System initialized. Starting sensor readings...");
}

void loop() {
  if (millis() - lastReadMillis >= READ_INTERVAL_MS) {
    lastReadMillis = millis();
    readAndProcess();
  }
}

void connectWiFi() {
  Serial.print("Connecting to Wi-Fi");
  WiFi.begin(WIFI_SSID, WIFI_PASSWORD);
  int attempts = 0;
  while (WiFi.status() != WL_CONNECTED && attempts < 20) {
    delay(500);
    Serial.print(".");
    attempts++;
  }
  if (WiFi.status() == WL_CONNECTED) {
    Serial.println("\nWi-Fi connected. IP: " + WiFi.localIP().toString());
  } else {
    Serial.println("\nWi-Fi connection failed. Continuing offline.");
  }
}

String classifyAirQuality(int mq135Value) {
  if (mq135Value < THRESHOLD_MODERATE) {
    return "Good";
  } else if (mq135Value < THRESHOLD_POOR) {
    return "Moderate";
  } else if (mq135Value < THRESHOLD_HAZARDOUS) {
    return "Poor";
  } else {
    return "Hazardous";
  }
}

void setAlertOutputs(String category) {
  // Reset all
  digitalWrite(LED_GREEN, LOW);
  digitalWrite(LED_YELLOW, LOW);
  digitalWrite(LED_RED, LOW);
  digitalWrite(BUZZER_PIN, LOW);

  if (category == "Good") {
    digitalWrite(LED_GREEN, HIGH);
  } else if (category == "Moderate") {
    digitalWrite(LED_YELLOW, HIGH);
  } else if (category == "Poor") {
    digitalWrite(LED_RED, HIGH);
    digitalWrite(BUZZER_PIN, HIGH);
  } else { // Hazardous
    digitalWrite(LED_RED, HIGH);
    // Pulse buzzer for hazardous to make alert distinct from "Poor"
    for (int i = 0; i < 3; i++) {
      digitalWrite(BUZZER_PIN, HIGH);
      delay(150);
      digitalWrite(BUZZER_PIN, LOW);
      delay(150);
    }
  }
}

void uploadToThingSpeak(int mq135Value, float temperature, float humidity, String category) {
  if (WiFi.status() != WL_CONNECTED) return;

  HTTPClient http;
  String url = "http://api.thingspeak.com/update?api_key=" + String(THINGSPEAK_API_KEY) +
               "&field1=" + String(mq135Value) +
               "&field2=" + String(temperature) +
               "&field3=" + String(humidity) +
               "&field4=" + category;

  http.begin(url);
  int httpCode = http.GET();
  if (httpCode > 0) {
    Serial.println("ThingSpeak upload response: " + String(httpCode));
  } else {
    Serial.println("ThingSpeak upload failed.");
  }
  http.end();
}

void readAndProcess() {
  int mq135Value = analogRead(MQ135_PIN);
  float temperature = dht.readTemperature();
  float humidity = dht.readHumidity();

  if (isnan(temperature) || isnan(humidity)) {
    Serial.println("Warning: Failed to read from DHT sensor. Skipping this cycle.");
    return;
  }

  String category = classifyAirQuality(mq135Value);
  setAlertOutputs(category);

  // Serial Monitor output (also useful for screenshots / proof-of-work)
  Serial.println("---------------------------------------------");
  Serial.print("MQ135 Raw Value : "); Serial.println(mq135Value);
  Serial.print("Temperature (C) : "); Serial.println(temperature);
  Serial.print("Humidity (%)    : "); Serial.println(humidity);
  Serial.print("Air Quality     : "); Serial.println(category);
  Serial.print("Alert Triggered : "); Serial.println((category == "Poor" || category == "Hazardous") ? "YES" : "NO");
  Serial.println("---------------------------------------------");

  if (ENABLE_CLOUD_UPLOAD) {
    uploadToThingSpeak(mq135Value, temperature, humidity, category);
  }
}
