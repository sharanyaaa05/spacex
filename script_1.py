# Process and explore the collected data
import pandas as pd
import numpy as np
from datetime import datetime

# Convert launches data to DataFrame
launches_df = pd.json_normalize(launches_data)
print("Launches Dataset Shape:", launches_df.shape)
print("\nLaunches Columns:")
print(launches_df.columns.tolist())

# Display sample of key columns
key_columns = ['name', 'date_utc', 'success', 'upcoming', 'rocket', 'launchpad']
available_key_cols = [col for col in key_columns if col in launches_df.columns]
print(f"\nSample Launches Data (first 5 rows, key columns):")
print(launches_df[available_key_cols].head())

# Convert rockets data to DataFrame
rockets_df = pd.json_normalize(rockets_data)
print(f"\n\nRockets Dataset Shape: {rockets_df.shape}")
print("Rockets:", rockets_df['name'].tolist() if 'name' in rockets_df.columns else "No name column")

# Convert launchpads data to DataFrame
launchpads_df = pd.json_normalize(launchpads_data)
print(f"\nLaunchpads Dataset Shape: {launchpads_df.shape}")
print("Launchpads:", launchpads_df['name'].tolist() if 'name' in launchpads_df.columns else "No name column")

# Basic statistics
print(f"\n\nBasic Launch Statistics:")
if 'success' in launches_df.columns:
    print(f"Total launches: {len(launches_df)}")
    print(f"Successful launches: {launches_df['success'].sum()}")
    print(f"Failed launches: {(launches_df['success'] == False).sum()}")
    print(f"Success rate: {launches_df['success'].mean():.2%}")

# Save raw data as CSV files
launches_df.to_csv('spacex_launches_raw.csv', index=False)
rockets_df.to_csv('spacex_rockets_raw.csv', index=False)
launchpads_df.to_csv('spacex_launchpads_raw.csv', index=False)

print(f"\n✅ Raw data saved as CSV files")