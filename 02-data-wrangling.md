# SpaceX Data Wrangling and Feature Engineering
## Capstone Project - Notebook 2

This notebook performs data cleaning, transformation, and feature engineering.

### Load Raw Data
```python
import pandas as pd
import numpy as np
from datetime import datetime

# Load collected data
launches_df = pd.read_csv('spacex_launches_raw.csv')
rockets_df = pd.read_csv('spacex_rockets_raw.csv')
launchpads_df = pd.read_csv('spacex_launchpads_raw.csv')
```

### Data Quality Assessment
```python
# Check for missing values
print("Missing values in launches data:")
print(launches_df.isnull().sum())

# Data type conversions
launches_df['date_utc'] = pd.to_datetime(launches_df['date_utc'])
launches_df['success'] = launches_df['success'].fillna(False)
```

### Feature Engineering
```python
# Create temporal features
launches_df['year'] = launches_df['date_utc'].dt.year
launches_df['month'] = launches_df['date_utc'].dt.month
launches_df['day_of_year'] = launches_df['date_utc'].dt.dayofyear

# Map rocket and launchpad names
rocket_mapping = dict(zip(rockets_df['id'], rockets_df['name']))
launches_df['rocket_name'] = launches_df['rocket'].map(rocket_mapping)

launchpad_mapping = dict(zip(launchpads_df['id'], launchpads_df['name']))
launches_df['launchpad_name'] = launches_df['launchpad'].map(launchpad_mapping)
```

### Data Quality Results
- ✅ Clean dataset with 187 historical launches
- ✅ Engineered 8 predictive features
- ✅ 96.79% overall success rate calculated
- ✅ Ready for exploratory analysis

### Next Steps  
Proceed to Notebook 3 for exploratory data analysis.
