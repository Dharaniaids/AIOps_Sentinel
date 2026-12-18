import pandas as pd
import numpy as np
import os
import joblib
from sklearn.ensemble import IsolationForest

# Project root
project_root = os.path.dirname(
    os.path.dirname(os.path.abspath(__file__))
)

# Load processed data
data_path = os.path.join(
    project_root,
    "data",
    "processed_data.csv"
)

df = pd.read_csv(data_path)

# Features used for anomaly detection
features = [
    "cpu_usage",
    "memory_usage",
    "disk_usage",
    "network_usage",
    "response_time",
    "request_count",
    "error_rate",
    "db_connections"
]

X = df[features]

# Create Isolation Forest model
model = IsolationForest(
    n_estimators=200,
    contamination=0.15,
    random_state=42
)

# Train model
model.fit(X)

# Predict anomalies
predictions = model.predict(X)

# Convert:
# 1  = Normal
# -1 = Anomaly
df["anomaly"] = np.where(predictions == -1, 1, 0)

# Anomaly score
df["anomaly_score"] = model.decision_function(X)

# Save model
models_folder = os.path.join(project_root, "models")
os.makedirs(models_folder, exist_ok=True)

model_path = os.path.join(
    models_folder,
    "anomaly_model.pkl"
)

joblib.dump(model, model_path)

# Save updated dataset
output_path = os.path.join(
    project_root,
    "data",
    "anomaly_data.csv"
)

df.to_csv(output_path, index=False)

# Results
print("=" * 60)
print("AIOps Sentinel - Anomaly Detection")
print("=" * 60)

print(f"\nTotal records      : {len(df)}")
print(f"Normal records     : {(df['anomaly'] == 0).sum()}")
print(f"Anomaly records    : {(df['anomaly'] == 1).sum()}")

print("\nModel saved to:")
print(model_path)

print("\nAnomaly dataset saved to:")
print(output_path)

print("\nAnomaly detection completed successfully!")