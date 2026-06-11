/**
 * @file firmware.ino
 * @brief IoT Air Quality & Pollution Monitoring System - ESP32 Firmware
 * @note Target Hardware: ESP32 DevKit v1, DHT22, MQ135 Sim, Active Buzzer
 */

#include "DHT.h"

// Hardware Pin Configuration
#define DHTPIN 4          // DHT22 Data Pin connected to GPIO 4
#define DHTTYPE DHT22     // Sensor type DHT 22
#define MQ135_PIN 34      // MQ135 Analog Pin connected to GPIO 34 (ADC)
#define BUZZER_PIN 12     // Active Buzzer connected to GPIO 12
#define LED_GREEN 14      // Green LED connected to GPIO 14
#define LED_RED 27        // Red LED connected to GPIO 27

// Environmental Safety Thresholds
const int AQI_POOR = 1500;       // Threshold for Warning state
const int AQI_HAZARDOUS = 2500;  // Threshold for Critical state

DHT dht(DHTPIN, DHTTYPE);

void setup() {
    // Initialize Serial Telemetry
    Serial.begin(115200);
    Serial.println(F("\n[SYSTEM] Initializing IoT Firmware Components..."));

    // Configure Pin Modes
    pinMode(MQ135_PIN, INPUT);
    pinMode(BUZZER_PIN, OUTPUT);
    pinMode(LED_GREEN, OUTPUT);
    pinMode(LED_RED, OUTPUT);

    // Set Initial Hardware Status (Safe Mode Default)
    digitalWrite(LED_GREEN, HIGH);
    digitalWrite(LED_RED, LOW);
    digitalWrite(BUZZER_PIN, LOW);

    dht.begin();
    Serial.println(F("[SYSTEM] Hardware Layer Online. Microcontroller Monitoring Active."));
}

void loop() {
    // Collect Telemetry Metrics from Hardware Layers
    float humidity = dht.readHumidity();
    float temperature = dht.readTemperature();
    int rawGasValue = analogRead(MQ135_PIN);

    // Validate Sensor Integrity
    if (isnan(humidity) || isnan(temperature)) {
        Serial.println(F("[ERROR] Failed to stream data from DHT22 Sensor!"));
        delay(2000);
        return;
    }

    String systemStatus = "";
    
    // Core Decision Logic Framework
    if (rawGasValue < AQI_POOR) {
        systemStatus = "Good Baseline";
        digitalWrite(LED_GREEN, HIGH);
        digitalWrite(LED_RED, LOW);
        digitalWrite(BUZZER_PIN, LOW);
    } 
    else if (rawGasValue >= AQI_POOR && rawGasValue < AQI_HAZARDOUS) {
        systemStatus = "Poor [WARNING]";
        digitalWrite(LED_GREEN, LOW);
        digitalWrite(LED_RED, HIGH);
        
        // Trigger Intermittent Beep Alarm
        digitalWrite(BUZZER_PIN, HIGH);
        delay(100);
        digitalWrite(BUZZER_PIN, LOW);
    } 
    else {
        systemStatus = "Hazardous [CRITICAL SYSTEM FAILURE]";
        digitalWrite(LED_GREEN, LOW);
        digitalWrite(LED_RED, HIGH);
        
        // Trigger Continuous Siren Alarm
        digitalWrite(BUZZER_PIN, HIGH);
    }

    // Stream Analytics to Serial Monitor Terminal
    Serial.print("Telemetry Trace: ");
    Serial.print("Temp: " + String(temperature, 1) + "°C | ");
    Serial.print("Hum: " + String(humidity, 1) + "% | ");
    Serial.print("Gas Raw: " + String(rawGasValue) + " | ");
    Serial.println("System Status: " + systemStatus);

    // Execution Delay for Stability (1.5 seconds)
    delay(1500); 
}