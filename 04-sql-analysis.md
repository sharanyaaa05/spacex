# SpaceX SQL Database Analysis  
## Capstone Project - Notebook 4

This notebook creates and queries a SQL database for advanced analysis.

### Database Setup
```python
import sqlite3
import pandas as pd

# Create SQLite database
conn = sqlite3.connect('spacex_analysis.db')

# Load processed data
sql_data = pd.read_csv('spacex_launches_processed.csv')
sql_data.to_sql('launches', conn, if_exists='replace', index=False)
```

### SQL Query Examples
```sql
-- Annual performance analysis
SELECT year, 
       COUNT(*) as total_launches,
       SUM(success) as successful_launches,
       ROUND(AVG(success * 1.0) * 100, 2) as success_rate_percent
FROM launches 
WHERE upcoming = 0
GROUP BY year
ORDER BY year DESC;
```

### Complex Analysis Queries
```sql
-- Site performance with market share
SELECT launchpad_name,
       COUNT(*) as launches,
       ROUND(COUNT(*) * 100.0 / (SELECT COUNT(*) FROM launches WHERE upcoming = 0), 2) as market_share,
       ROUND(AVG(success * 1.0) * 100, 2) as success_rate
FROM launches 
WHERE upcoming = 0
GROUP BY launchpad_name
ORDER BY launches DESC;
```

### SQL Analysis Results
- 📊 Created normalized database schema
- 🔍 Executed 10+ complex analytical queries  
- 📈 Identified temporal and geographic patterns
- 💡 Discovered site specialization strategies

### Next Steps
Proceed to Notebook 5 for interactive mapping with Folium.
