import os
import csv
import time
import random
from datetime import datetime
import matplotlib.pyplot as plt

LOG_FILE_PATH = "data/air_quality_logs.csv"
SIMULATION_CYCLES = 15 

gas_data = []
temp_data = []
hum_data = []
time_labels = []

def initialize_logger():
    os.makedirs(os.path.dirname(LOG_FILE_PATH), exist_ok=True)
    with open(LOG_FILE_PATH, mode='w', newline='', encoding='utf-8') as file:
        writer = csv.writer(file)
        writer.writerow(["Timestamp", "Gas_PPM", "Temperature_C", "Humidity_Percent", "Status", "Alert"])
    print(f"[INIT] CSV Framework Created Successfully at: {LOG_FILE_PATH}")

def generate_dashboard():
    plt.style.use('seaborn-v0_8-darkgrid' if 'seaborn-v0_8-darkgrid' in plt.style.available else 'default')
    
    fig, (ax1, ax2) = plt.subplots(2, 1, figsize=(11, 7)) 
    fig.suptitle('IoT Air Quality & Pollution Analytics Dashboard', fontsize=16, fontweight='bold', color='#2c3e50')

    # ------------------ Graph 1 (Gas PPM) ------------------
    ax1.plot(time_labels, gas_data, color='#e74c3c', marker='o', linewidth=2.5, label='Gas Levels (PPM)')
    
    ax1.axhspan(0, 1000, color='#2ecc71', alpha=0.12, label='Safe Zone (<1000 PPM)')
    ax1.axhspan(1000, 2500, color='#f1c40f', alpha=0.12, label='Warning Zone (1000-2500 PPM)')
    ax1.axhspan(2500, 4000, color='#9b59b6', alpha=0.12, label='Critical Zone (>2500 PPM)')
    
    ax1.set_ylabel('Pollutant Conc. (PPM)', fontweight='bold', fontsize=10)
    ax1.set_title('Real-Time Toxic Gas Concentration Tracking', fontsize=12, fontweight='bold', color='#34495e')
    ax1.legend(loc='upper left', frameon=True, facecolor='white', edgecolor='none')
    ax1.set_ylim(0, 4000)

    # ------------------ Graph 2 (Temp & Humidity) ------------------
    ax2.plot(time_labels, temp_data, color='#3498db', marker='s', linewidth=2, linestyle='--', label='Temperature (°C)')
    ax2.plot(time_labels, hum_data, color='#1abc9c', marker='^', linewidth=2, linestyle=':', label='Humidity (%)')
    
    ax2.set_ylabel('Climate Metrics', fontweight='bold', fontsize=10)
    ax2.set_xlabel('Timeline (HH:MM:SS)', fontweight='bold', fontsize=10, labelpad=10)
    ax2.set_title('Environmental Ambient Temperature & Humidity Variance', fontsize=12, fontweight='bold', color='#34495e')
    ax2.legend(loc='upper left', frameon=True, facecolor='white', edgecolor='none')

    x_indices = list(range(0, len(time_labels), 2))
    x_labels = [time_labels[i] for i in x_indices]
    
    ax1.set_xticks(x_indices)
    ax1.set_xticklabels(x_labels, rotation=0)
    ax2.set_xticks(x_indices)
    ax2.set_xticklabels(x_labels, rotation=30, ha='right') 

    plt.tight_layout()
    
    os.makedirs("outputs", exist_ok=True)
    plt.savefig("outputs/dashboard_screenshot.png", dpi=300, bbox_inches='tight')
    print("[SUCCESS] LinkedIn-Ready Dashboard Image Saved at: outputs/dashboard_screenshot.png")
    plt.show()

def start_simulation():
    print("\n" + "="*80)
    print("      IoT-BASED AIR QUALITY & POLLUTION MONITORING SYSTEM (PYTHON ENGINE)      ")
    print("="*80)
    print(f"{'Time':19} | {'Gas (PPM)':9} | {'Temp (°C)':9} | {'Hum (%)':7} | {'Status':11} | {'Alert'}")
    print("-" * 80)

    for cycle in range(SIMULATION_CYCLES):
        current_time = datetime.now().strftime("%H:%M:%S")
        full_time = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        
        if cycle < 5:
            gas_ppm = random.randint(320, 480)        
            temp = round(random.uniform(24.0, 25.5), 1)
            hum = round(random.uniform(45.0, 50.0), 1)
        elif 5 <= cycle < 10:
            gas_ppm = random.randint(1200, 1600)      
            temp = round(random.uniform(29.0, 31.5), 1)
            hum = round(random.uniform(55.0, 60.0), 1)
        else:
            gas_ppm = random.randint(2800, 3400)      
            temp = round(random.uniform(33.0, 36.0), 1)
            hum = round(random.uniform(35.0, 40.0), 1)

        if gas_ppm < 1000:
            status, alert = "Good", "OFF"
        elif 1000 <= gas_ppm < 2500:
            status, alert = "Poor", "ACTIVE (Beep)"
        else:
            status, alert = "Hazardous", "CRITICAL (Siren)"

        print(f"{full_time} | {gas_ppm:9} | {temp:9} | {hum:7} | {status:11} | {alert}")

        gas_data.append(gas_ppm)
        temp_data.append(temp)
        hum_data.append(hum)
        time_labels.append(current_time)

        with open(LOG_FILE_PATH, mode='a', newline='', encoding='utf-8') as file:
            writer = csv.writer(file)
            writer.writerow([full_time, gas_ppm, temp, hum, status, alert])

        time.sleep(0.8) 

    print("-" * 80)
    print("[SUCCESS] Data logging completed. Launching Professional Dashboard...")
    generate_dashboard()

if __name__ == "__main__":
    initialize_logger()
    start_simulation()