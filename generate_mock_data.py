import pandas as pd
import random
from datetime import datetime, timedelta
import os

# Create directory for mock data if it doesn't exist
OUTPUT_DIR = "mock_data"
if not os.path.exists(OUTPUT_DIR):
    os.makedirs(OUTPUT_DIR)

# --- Configuration ---
MACHINES = ["Machine_A1", "Machine_A2", "Machine_B1", "CNC_01", "CNC_02", "Assembly_Line_1"]
SHIFTS = ["Morning", "Afternoon", "Night"]
STATUS_TYPES = ["Running", "Maintenance", "Idle", "Error"]

def generate_production_data(filename, days=7):
    data = []
    end_date = datetime.now()
    start_date = end_date - timedelta(days=days)
    
    current_date = start_date
    while current_date <= end_date:
        for shift in SHIFTS:
            for machine in MACHINES:
                # Simulate logic
                status = random.choices(STATUS_TYPES, weights=[70, 10, 15, 5])[0]
                
                if status == "Running":
                    output = random.randint(100, 500)
                    defects = int(output * random.uniform(0.0, 0.05)) # 0-5% defect rate
                    energy = random.randint(200, 400) # kWh
                else:
                    output = 0
                    defects = 0
                    energy = random.randint(10, 50) # Idle power

                data.append({
                    "Date": current_date.strftime("%Y-%m-%d"),
                    "Shift": shift,
                    "Machine_ID": machine,
                    "Status": status,
                    "Output_Units": output,
                    "Defect_Count": defects,
                    "Energy_kWh": energy
                })
        current_date += timedelta(days=1)

    df = pd.DataFrame(data)
    
    # Save as CSV or Excel based on extension
    path = os.path.join(OUTPUT_DIR, filename)
    if filename.endswith(".csv"):
        df.to_csv(path, index=False)
    else:
        df.to_excel(path, index=False)
    
    print(f"Generated {path} with {len(df)} rows.")

if __name__ == "__main__":
    print("Generating Mock Industrial Data...")
    
    # Generate a few files
    generate_production_data("production_week_1.csv", days=7)
    generate_production_data("production_week_2.xlsx", days=7)
    generate_production_data("shift_logs_current.csv", days=3)
    
    print("\nDone! Check the 'mock_data' folder.")
