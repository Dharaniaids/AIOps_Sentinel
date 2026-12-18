import pandas as pd
import os

# Project root path
project_root = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

# Input dataset path
input_path = os.path.join(project_root, "data", "monitoring_data.csv")

# Output dataset path
output_path = os.path.join(project_root, "data", "processed_data.csv")

# Load dataset
df = pd.read_csv(input_path)

print("=" * 60)
print("AIOps Sentinel - Data Preprocessing")
print("=" * 60)

print("\nOriginal Shape:", df.shape)

# Convert timestamp into datetime
df["timestamp"] = pd.to_datetime(df["timestamp"])

# Check missing values
print("\nMissing Values:")
print(df.isnull().sum())

# Remove duplicates
before = len(df)
df = df.drop_duplicates()
after = len(df)

print(f"\nDuplicates Removed: {before - after}")

# Sort by timestamp
df = df.sort_values("timestamp")

# Create time-based features
df["hour"] = df["timestamp"].dt.hour
df["day"] = df["timestamp"].dt.day
df["month"] = df["timestamp"].dt.month

# Save processed dataset
df.to_csv(output_path, index=False)

print("\nProcessed Shape:", df.shape)

print("\nNew Columns Added:")
print(["hour", "day", "month"])

print("\nFirst 5 Records:")
print(df.head())

print("\nProcessed dataset saved successfully!")
print("Location:", output_path)