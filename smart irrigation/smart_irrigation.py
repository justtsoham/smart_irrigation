import pandas as pd

# Load the sensor data
data = pd.read_csv("sensor_data.csv")

# Define soil moisture threshold for irrigation
MOISTURE_THRESHOLD = 30  # below this, pump turns ON

# Simulate irrigation system
actions = []

for index, row in data.iterrows():
    moisture = row["soil_moisture"]
    timestamp = row["timestamp"]
    
    if moisture < MOISTURE_THRESHOLD:
        action = "Pump ON"
    else:
        action = "Pump OFF"
    
    actions.append(action)
    print(f"{timestamp} | Soil Moisture: {moisture}% | Action: {action}")

# Add actions to DataFrame and save new CSV
data["irrigation_action"] = actions
data.to_csv("sensor_data_with_actions.csv", index=False)
print("\nSimulation complete! Updated CSV saved as 'sensor_data_with_actions.csv'.")
import matplotlib.pyplot as plt

plt.figure(figsize=(10,5))
plt.plot(data["timestamp"], data["soil_moisture"], marker='o', label="Soil Moisture")
plt.axhline(y=MOISTURE_THRESHOLD, color='r', linestyle='--', label="Threshold")
plt.xticks(rotation=45)
plt.ylabel("Soil Moisture (%)")
plt.title("Soil Moisture and Irrigation Actions")
plt.legend()
plt.tight_layout()
plt.show()
