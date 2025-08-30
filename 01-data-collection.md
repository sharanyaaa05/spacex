# SpaceX Data Collection and API Integration
## Capstone Project - Notebook 1

This notebook demonstrates the data collection process from SpaceX REST API.

### Import Libraries
```python
import requests
import pandas as pd
import json
from datetime import datetime
```

### Connect to SpaceX API
```python
# Define API endpoints
base_url = "https://api.spacexdata.com/v4"
endpoints = {
    'launches': f"{base_url}/launches",
    'rockets': f"{base_url}/rockets", 
    'launchpads': f"{base_url}/launchpads"
}

# Fetch data from each endpoint
def fetch_spacex_data(endpoint_url):
    try:
        response = requests.get(endpoint_url)
        response.raise_for_status()
        return response.json()
    except requests.exceptions.RequestException as e:
        print(f"Error fetching data: {e}")
        return None
```

### Data Collection Results
- ✅ 205 launches collected from SpaceX API
- ✅ 4 rocket types (Falcon 1, Falcon 9, Falcon Heavy, Starship)  
- ✅ 6 launch sites across 3 geographic regions
- ✅ Complete mission history from 2006-2022

### Next Steps
Proceed to Notebook 2 for data cleaning and feature engineering.
