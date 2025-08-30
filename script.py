import os
import pandas as pd
import requests
import json
from datetime import datetime

# Create project structure
project_name = "SpaceX-Launch-Analysis-Capstone"
structure = {
    'data': ['raw', 'processed', 'external'],
    'notebooks': [],
    'src': ['data_collection', 'analysis', 'visualization'],
    'reports': ['figures'],
    'models': [],
    'config': []
}

# Display project structure
print("Creating SpaceX Launch Analysis Capstone Project")
print("=" * 50)
print("\nProject Structure:")
for folder, subfolders in structure.items():
    print(f"├── {folder}/")
    for subfolder in subfolders:
        print(f"│   └── {subfolder}/")

# Let's create some sample data by calling SpaceX API
print("\n" + "=" * 50)
print("Fetching SpaceX Data from API...")

# Get launches data
try:
    launches_response = requests.get('https://api.spacexdata.com/v4/launches')
    launches_data = launches_response.json()
    print(f"✅ Successfully fetched {len(launches_data)} launches")
except Exception as e:
    print(f"❌ Error fetching launches: {e}")
    launches_data = []

# Get rockets data
try:
    rockets_response = requests.get('https://api.spacexdata.com/v4/rockets')
    rockets_data = rockets_response.json()
    print(f"✅ Successfully fetched {len(rockets_data)} rockets")
except Exception as e:
    print(f"❌ Error fetching rockets: {e}")
    rockets_data = []

# Get launchpads data
try:
    launchpads_response = requests.get('https://api.spacexdata.com/v4/launchpads')
    launchpads_data = launchpads_response.json()
    print(f"✅ Successfully fetched {len(launchpads_data)} launchpads")
except Exception as e:
    print(f"❌ Error fetching launchpads: {e}")
    launchpads_data = []

print(f"\nTotal data collected: {len(launches_data)} launches, {len(rockets_data)} rockets, {len(launchpads_data)} launchpads")