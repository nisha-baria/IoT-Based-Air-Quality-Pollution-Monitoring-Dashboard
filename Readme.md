# IoT-Based Air Quality & Pollution Monitoring Dashboard 🌍

## 📌 Project Overview
This project is an advanced, software-driven Environmental Data Analytics Engine and Hardware Prototype framework designed to monitor air quality metrics. It simulates real-time toxic gas concentrations (PPM), ambient temperature, and relative humidity. The engine processes data dynamically, checks values against predefined safety thresholds, alerts users to hazardous states, and exports data into an analytical time-series dashboard graph.

The repository is structured professionally, supporting both a high-fidelity **Python Data Simulation Layer** and a deployment-ready **ESP32 Microcontroller Firmware Layer**.

## 📂 Repository Structure
```text
├── cloud_dashboard/
│   └── thingspeak_meta.txt       # IoT Cloud platform metadata & architecture notes
├── data/
│   └── air_quality_logs.csv      # Automatically generated time-series data logs
├── documentation/
│   ├── project_report.md         # Detailed technical system specifications
│   └── dashboard_screenshot.png  # Captured visual trend graph
├── firmware/
│   └── firmware.ino              # Production-ready ESP32 C++ firmware code
├── simulation/
│   └── python_simulation.py      # Core Python simulation engine with Matplotlib data plotting
├── .gitignore                    # Prevents unnecessary cache/environment files from being tracked
├── main.py                       # Project entry point to execute simulation pipeline
└── README.md                     # Main repository documentation

## 🛠️ Tech Stack & Architecture
Core Language: Python 3.x & C++ (Arduino Core for ESP32)
Data Processing & Pipelines: os, csv, time, datetime
Data Visualization & Analytics: matplotlib (Time-Series Plotting)
Target Hardware (Optional Deployment): ESP32 DevKit v1, DHT22 Sensor, MQ135 Gas Sensor, Active Buzzer, Dual LEDs

## 🚀 Features & Core Logic
Hybrid Execution Architecture: Supports simulated backend software analytics as well as standalone physical hardware firmware deployment.
Automated Time-Series Logging: Continually streams runtime data points into a structured local data/air_quality_logs.csv storage pipeline.
Environmental Variance Emulation: Models progressive environmental states (Safe Baseline ➔ Industrial Gas Leak Spike ➔ Critical Toxicity Level).
Multi-Tier Safety Alerts: Dynamically categorizes readings into three industrial safety zones:
                         Safe Zone: < 1000 PPM (Green Status Indicators / System Stable)
                         Warning Zone: 1000 - 2500 PPM (Poor Status / Intermittent Beep Alarms)
                         Critical Zone: > 2500 PPM (Hazardous Status / Continuous Emergency Siren)

## 📈 Sample Telemetry Log Records
Timestamp,Gas_PPM,Temperature_C,Humidity_Percent,Status,Alert
2026-06-11 09:41:48,384,24.7,48.9,Good,OFF
2026-06-11 09:41:51,1341,30.8,57.3,Poor,ACTIVE (Beep)
2026-06-11 09:41:54,3327,34.6,38.3,Hazardous,CRITICAL (Siren)

## 💻 How to Run the Project Local Simulation

Clone the Repository:
git clone [https://github.com/YOUR_USERNAME/IoT-Air-Quality-Pollution-Monitoring-Dashboard.git](https://github.com/YOUR_USERNAME/IoT-Air-Quality-Pollution-Monitoring-Dashboard.git)
 cd IoT-Air-Quality-Pollution-Monitoring-Dashboard

Install Dependencies:
pip install -r requirements.txt

Execute the System:
python main.py