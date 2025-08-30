# Create SQL analysis files and sample data for database work
print("=" * 60)
print("SQL ANALYSIS SETUP")
print("=" * 60)

# Create sample SQL queries for analysis
sql_queries = {
    "launch_success_by_year": """
-- Analysis 1: Launch success rate by year
SELECT 
    year,
    COUNT(*) as total_launches,
    SUM(CASE WHEN success = 1 THEN 1 ELSE 0 END) as successful_launches,
    ROUND(AVG(CASE WHEN success = 1 THEN 1.0 ELSE 0.0 END) * 100, 2) as success_rate_percent
FROM launches 
WHERE upcoming = 0
GROUP BY year
ORDER BY year;
""",
    
    "rocket_performance": """
-- Analysis 2: Rocket performance comparison
SELECT 
    rocket_name,
    COUNT(*) as total_missions,
    SUM(CASE WHEN success = 1 THEN 1 ELSE 0 END) as successful_missions,
    ROUND(AVG(CASE WHEN success = 1 THEN 1.0 ELSE 0.0 END) * 100, 2) as success_rate_percent,
    MIN(date_utc) as first_launch,
    MAX(date_utc) as latest_launch
FROM launches 
WHERE upcoming = 0
GROUP BY rocket_name
ORDER BY total_missions DESC;
""",

    "launch_site_analysis": """
-- Analysis 3: Launch site utilization and performance
SELECT 
    launchpad_name,
    COUNT(*) as total_launches,
    SUM(CASE WHEN success = 1 THEN 1 ELSE 0 END) as successful_launches,
    ROUND(AVG(CASE WHEN success = 1 THEN 1.0 ELSE 0.0 END) * 100, 2) as success_rate_percent,
    ROUND(COUNT(*) * 100.0 / (SELECT COUNT(*) FROM launches WHERE upcoming = 0), 2) as percentage_of_total
FROM launches 
WHERE upcoming = 0
GROUP BY launchpad_name
ORDER BY total_launches DESC;
""",

    "monthly_trends": """
-- Analysis 4: Monthly launch trends
SELECT 
    month,
    COUNT(*) as total_launches,
    AVG(CASE WHEN success = 1 THEN 1.0 ELSE 0.0 END) as avg_success_rate,
    COUNT(DISTINCT year) as years_with_launches
FROM launches 
WHERE upcoming = 0
GROUP BY month
ORDER BY month;
""",

    "payload_analysis": """
-- Analysis 5: Payload and mission complexity
SELECT 
    CASE 
        WHEN payload_count = 0 THEN 'No Payload'
        WHEN payload_count = 1 THEN 'Single Payload'
        WHEN payload_count > 1 THEN 'Multiple Payloads'
    END as payload_category,
    COUNT(*) as missions,
    AVG(CASE WHEN success = 1 THEN 1.0 ELSE 0.0 END) as success_rate,
    rocket_name
FROM launches 
WHERE upcoming = 0
GROUP BY payload_category, rocket_name
ORDER BY rocket_name, payload_category;
"""
}

# Save SQL queries to file
with open('spacex_sql_analysis.sql', 'w') as f:
    f.write("-- SpaceX Launch Analysis SQL Queries\n")
    f.write("-- Generated for Data Science Capstone Project\n\n")
    
    for query_name, query in sql_queries.items():
        f.write(f"-- {query_name.upper().replace('_', ' ')}\n")
        f.write(query)
        f.write("\n" + "="*80 + "\n\n")

# Create SQLite database for demonstration
import sqlite3

# Create in-memory database
conn = sqlite3.connect('spacex_analysis.db')

# Load processed data and create table
historical_launches.to_sql('launches', conn, if_exists='replace', index=False)

print("✅ Created SQLite database: spacex_analysis.db")
print("✅ Created SQL analysis file: spacex_sql_analysis.sql")

# Execute sample queries and show results
print(f"\nSAMPLE SQL QUERY RESULTS:")
print("-" * 40)

# Execute first query
result1 = pd.read_sql_query(sql_queries["launch_success_by_year"], conn)
print("Launch Success by Year (Last 5 years):")
print(result1.tail())

print(f"\nRocket Performance Summary:")
result2 = pd.read_sql_query(sql_queries["rocket_performance"], conn)
print(result2)

conn.close()

# Create additional analysis files
folium_demo_code = '''
# Folium Interactive Map - SpaceX Launch Sites
import folium
import pandas as pd

# Load launch data
df = pd.read_csv('spacex_launches_processed.csv')

# Create base map centered on SpaceX facilities
spacex_map = folium.Map(
    location=[28.5618571, -80.577366],  # Cape Canaveral
    zoom_start=6,
    tiles='OpenStreetMap'
)

# Launch site coordinates (approximate)
launch_sites = {
    'KSC LC 39A': [28.6083, -80.6041],
    'CCSFS SLC 40': [28.5622, -80.5773],
    'VAFB SLC 4E': [34.632, -120.611],
    'Kwajalein Atoll': [9.0479, 167.4421]
}

# Add markers for each launch site
for site_name, coords in launch_sites.items():
    site_data = df[df['launchpad_name'] == site_name]
    if not site_data.empty:
        total_launches = len(site_data)
        success_rate = site_data['success'].mean()
        
        popup_text = f"""
        <b>{site_name}</b><br>
        Total Launches: {total_launches}<br>
        Success Rate: {success_rate:.1%}
        """
        
        folium.Marker(
            coords,
            popup=folium.Popup(popup_text, max_width=200),
            tooltip=site_name,
            icon=folium.Icon(color='green' if success_rate > 0.9 else 'orange')
        ).add_to(spacex_map)

# Save map
spacex_map.save('spacex_launch_sites_map.html')
'''

with open('folium_map_analysis.py', 'w') as f:
    f.write(folium_demo_code)

print(f"\n✅ Created Folium mapping script: folium_map_analysis.py")