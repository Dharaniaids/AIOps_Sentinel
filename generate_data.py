import pandas as pd
import numpy as np
from datetime import datetime, timedelta
import os

# -----------------------------
# Configuration
# -----------------------------
np.random.seed(42)

TOTAL_RECORDS = 5000

# -----------------------------
# Generate timestamps
# -----------------------------
start_time = datetime.now() - timedelta(hours=TOTAL_RECORDS)

timestamps = [
    start_time + timedelta(hours=i)
    for i in range(TOTAL_RECORDS)
]

# -----------------------------
# Generate normal system metrics
# -----------------------------
cpu_usage = np.random.normal(55, 12, TOTAL_RECORDS)
memory_usage = np.random.normal(60, 10, TOTAL_RECORDS)
disk_usage = np.random.normal(55, 12, TOTAL_RECORDS)
network_usage = np.random.normal(45, 15, TOTAL_RECORDS)

response_time = np.random.normal(250, 70, TOTAL_RECORDS)
request_count = np.random.normal(500, 120, TOTAL_RECORDS)
error_rate = np.random.normal(1.5, 0.8, TOTAL_RECORDS)
db_connections = np.random.normal(35, 10, TOTAL_RECORDS)

# -----------------------------
# Create incident scenarios
# -----------------------------
incident = np.zeros(TOTAL_RECORDS, dtype=int)

# Random incident locations
incident_indices = np.random.choice(
    TOTAL_RECORDS,
    size=int(TOTAL_RECORDS * 0.15),
    replace=False
)

incident[incident_indices] = 1

# Increase metrics during incidents
cpu_usage[incident_indices] += np.random.uniform(20, 40, len(incident_indices))
memory_usage[incident_indices] += np.random.uniform(15, 30, len(incident_indices))
disk_usage[incident_indices] += np.random.uniform(10, 25, len(incident_indices))
network_usage[incident_indices] += np.random.uniform(15, 35, len(incident_indices))

response_time[incident_indices] += np.random.uniform(
    400, 1200, len(incident_indices)
)

request_count[incident_indices] += np.random.uniform(
    200, 600, len(incident_indices)
)

error_rate[incident_indices] += np.random.uniform(
    3, 10, len(incident_indices)
)

db_connections[incident_indices] += np.random.uniform(
    20, 70, len(incident_indices)
)

# -----------------------------
# Keep values within realistic ranges
# -----------------------------
cpu_usage = np.clip(cpu_usage, 5, 100)
memory_usage = np.clip(memory_usage, 5, 100)
disk_usage = np.clip(disk_usage, 5, 100)
network_usage = np.clip(network_usage, 1, 100)

response_time = np.clip(response_time, 50, 3000)
request_count = np.clip(request_count, 50, 2000)
error_rate = np.clip(error_rate, 0, 20)
db_connections = np.clip(db_connections, 5, 150)

# -----------------------------
# Create DataFrame
# -----------------------------
df = pd.DataFrame({
    "timestamp": timestamps,
    "cpu_usage": np.round(cpu_usage, 2),
    "memory_usage": np.round(memory_usage, 2),
    "disk_usage": np.round(disk_usage, 2),
    "network_usage": np.round(network_usage, 2),
    "response_time": np.round(response_time, 2),
    "request_count": np.round(request_count, 2),
    "error_rate": np.round(error_rate, 2),
    "db_connections": np.round(db_connections, 2),
    "incident": incident
})

# -----------------------------
# Save dataset
# -----------------------------
project_root = os.path.dirname(
    os.path.dirname(os.path.abspath(__file__))
)

data_folder = os.path.join(project_root, "data")

os.makedirs(data_folder, exist_ok=True)

file_path = os.path.join(data_folder, "monitoring_data.csv")

df.to_csv(file_path, index=False)

# -----------------------------
# Display results
# -----------------------------
print("=" * 60)
print("AIOps Sentinel - Monitoring Dataset Generator")
print("=" * 60)

print(f"\nTotal records : {len(df)}")
print(f"Normal records: {(df['incident'] == 0).sum()}")
print(f"Incident records: {(df['incident'] == 1).sum()}")

print("\nDataset columns:")
print(list(df.columns))

print("\nFirst 5 records:")
print(df.head())

print("\nDataset saved successfully!")
print(f"Location: {file_path}")