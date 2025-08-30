# Create comprehensive data processing and analysis pipeline
import matplotlib.pyplot as plt
import seaborn as sns

# Data Processing for Analysis
print("=" * 60)
print("DATA PROCESSING AND FEATURE ENGINEERING")
print("=" * 60)

# Process launches data with additional features
launches_processed = launches_df.copy()

# Convert date columns
launches_processed['date_utc'] = pd.to_datetime(launches_processed['date_utc'])
launches_processed['year'] = launches_processed['date_utc'].dt.year
launches_processed['month'] = launches_processed['date_utc'].dt.month
launches_processed['day_of_year'] = launches_processed['date_utc'].dt.dayofyear

# Handle missing success values (upcoming launches)
launches_processed['success'] = launches_processed['success'].fillna(False)

# Create rocket name mapping
rocket_mapping = dict(zip(rockets_df['id'], rockets_df['name']))
launches_processed['rocket_name'] = launches_processed['rocket'].map(rocket_mapping)

# Create launchpad name mapping  
launchpad_mapping = dict(zip(launchpads_df['id'], launchpads_df['name']))
launches_processed['launchpad_name'] = launches_processed['launchpad'].map(launchpad_mapping)

# Add payload mass if available (extract from payloads)
launches_processed['payload_count'] = launches_processed['payloads'].apply(lambda x: len(x) if isinstance(x, list) else 0)

# Filter out upcoming launches for analysis
historical_launches = launches_processed[launches_processed['upcoming'] == False].copy()

print(f"Historical launches for analysis: {len(historical_launches)}")
print(f"Years covered: {historical_launches['year'].min()} - {historical_launches['year'].max()}")

# Basic EDA Statistics
print(f"\nLAUNCH SUCCESS ANALYSIS:")
print(f"- Total historical launches: {len(historical_launches)}")
print(f"- Successful launches: {historical_launches['success'].sum()}")
print(f"- Failed launches: {(historical_launches['success'] == False).sum()}")
print(f"- Overall success rate: {historical_launches['success'].mean():.2%}")

# Analysis by rocket type
print(f"\nSUCCESS RATE BY ROCKET TYPE:")
rocket_success = historical_launches.groupby('rocket_name')['success'].agg(['count', 'sum', 'mean']).round(3)
rocket_success.columns = ['Total_Launches', 'Successful', 'Success_Rate']
print(rocket_success)

# Analysis by launch site
print(f"\nSUCCESS RATE BY LAUNCH SITE:")
site_success = historical_launches.groupby('launchpad_name')['success'].agg(['count', 'sum', 'mean']).round(3)
site_success.columns = ['Total_Launches', 'Successful', 'Success_Rate']
print(site_success)

# Yearly analysis
print(f"\nLAUNCHES BY YEAR:")
yearly_stats = historical_launches.groupby('year').agg({
    'success': ['count', 'sum', 'mean'],
    'flight_number': 'max'
}).round(3)
yearly_stats.columns = ['Total_Launches', 'Successful', 'Success_Rate', 'Max_Flight_Number']
print(yearly_stats.tail(10))

# Save processed data
historical_launches.to_csv('spacex_launches_processed.csv', index=False)
print(f"\n✅ Processed data saved to spacex_launches_processed.csv")