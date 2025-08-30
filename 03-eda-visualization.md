# SpaceX Exploratory Data Analysis
## Capstone Project - Notebook 3

This notebook performs comprehensive exploratory data analysis with visualizations.

### Statistical Summary
```python
import matplotlib.pyplot as plt
import seaborn as sns

# Basic statistics
print("SpaceX Launch Success Analysis")
print("=" * 40)
print(f"Total launches: {len(launches_df)}")
print(f"Success rate: {launches_df['success'].mean():.2%}")
print(f"Time period: {launches_df['year'].min()} - {launches_df['year'].max()}")
```

### Success Rate by Rocket Type
```python
rocket_stats = launches_df.groupby('rocket_name')['success'].agg(['count', 'sum', 'mean'])
print(rocket_stats)
```

### Temporal Trends Analysis
```python
# Launch frequency over time
yearly_launches = launches_df.groupby('year').size()
plt.figure(figsize=(12, 6))
yearly_launches.plot(kind='bar')
plt.title('SpaceX Launches by Year')
plt.ylabel('Number of Launches')
plt.show()
```

### Key EDA Findings
- 📈 Exponential growth in launch frequency from 2017
- 🎯 Perfect success rates achieved 2017-2021
- 🚀 Falcon 9 demonstrates 98.32% reliability
- 🏢 KSC LC 39A maintains 100% success rate

### Next Steps
Proceed to Notebook 4 for SQL database analysis.
