# Technical Documentation - IoT Air Quality Engine

## 1. System Architecture
The system is designed as a modular software-driven emulation engine that captures data through a progressive variance pipeline. It splits operations into two distinct layers:
* **Data Simulation Layer (`simulation/`):** Generates time-series records of gas concentration (PPM), temperature, and humidity.
* **Firmware Layer (`firmware/`):** Contains production-ready C++ code designed to be deployed directly on an ESP32 microcontroller with physical DHT22 and MQ135 sensors.

## 2. Threshold Calibration
The decision-making system categorizes air quality indices based on industrial safety standards:
* **Safe Zone:** < 1000 PPM (Green Status)
* **Warning Zone:** 1000 - 2500 PPM (Poor Status - Intermittent Alerts)
* **Critical Zone:** > 2500 PPM (Hazardous Status - Continuous Siren)

## 3. Execution Graph
The data is successfully exported to local CSV logs and plotted visually using a dual-subplot analytical layout.