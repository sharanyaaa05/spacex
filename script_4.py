# Fix the database creation by handling list columns
import sqlite3
import json

print("=" * 60)
print("CREATING SPACEX DATABASE FOR SQL ANALYSIS")
print("=" * 60)

# Create a clean version of data for SQL database
sql_data = historical_launches.copy()

# Convert list columns to JSON strings for SQL compatibility
list_columns = ['failures', 'crew', 'ships', 'capsules', 'payloads', 'cores']
for col in list_columns:
    if col in sql_data.columns:
        sql_data[col] = sql_data[col].apply(lambda x: json.dumps(x) if isinstance(x, list) else str(x))

# Select key columns for analysis
key_columns_for_sql = [
    'flight_number', 'name', 'date_utc', 'success', 'upcoming', 
    'rocket', 'rocket_name', 'launchpad', 'launchpad_name', 
    'year', 'month', 'payload_count', 'details'
]

# Filter to available columns
available_sql_columns = [col for col in key_columns_for_sql if col in sql_data.columns]
sql_ready_data = sql_data[available_sql_columns].copy()

# Convert boolean to integer for SQLite
sql_ready_data['success'] = sql_ready_data['success'].astype(int)
sql_ready_data['upcoming'] = sql_ready_data['upcoming'].astype(int)

# Create database
conn = sqlite3.connect('spacex_analysis.db')
sql_ready_data.to_sql('launches', conn, if_exists='replace', index=False)

print("✅ Successfully created SQLite database with launches table")
print(f"Database contains {len(sql_ready_data)} records with {len(available_sql_columns)} columns")

# Test the database with sample queries
print(f"\nSQL ANALYSIS RESULTS:")
print("=" * 40)

# Query 1: Launch success by year
query1 = """
SELECT 
    year,
    COUNT(*) as total_launches,
    SUM(success) as successful_launches,
    ROUND(AVG(success * 1.0) * 100, 2) as success_rate_percent
FROM launches 
WHERE upcoming = 0
GROUP BY year
ORDER BY year DESC
LIMIT 10;
"""

result1 = pd.read_sql_query(query1, conn)
print("LAUNCH SUCCESS BY YEAR (Recent Years):")
print(result1)

# Query 2: Rocket performance
query2 = """
SELECT 
    rocket_name,
    COUNT(*) as total_missions,
    SUM(success) as successful_missions,
    ROUND(AVG(success * 1.0) * 100, 2) as success_rate_percent
FROM launches 
WHERE upcoming = 0
GROUP BY rocket_name
ORDER BY total_missions DESC;
"""

result2 = pd.read_sql_query(query2, conn)
print(f"\nROCKET PERFORMANCE ANALYSIS:")
print(result2)

# Query 3: Launch site analysis
query3 = """
SELECT 
    launchpad_name,
    COUNT(*) as total_launches,
    SUM(success) as successful_launches,
    ROUND(AVG(success * 1.0) * 100, 2) as success_rate_percent
FROM launches 
WHERE upcoming = 0
GROUP BY launchpad_name
ORDER BY total_launches DESC;
"""

result3 = pd.read_sql_query(query3, conn)
print(f"\nLAUNCH SITE ANALYSIS:")
print(result3)

# Save query results as CSV for presentation
result1.to_csv('sql_results_yearly_success.csv', index=False)
result2.to_csv('sql_results_rocket_performance.csv', index=False)
result3.to_csv('sql_results_launch_sites.csv', index=False)

conn.close()
print(f"\n✅ SQL analysis results saved as CSV files")

# Create Plotly Dash application code
dash_app_code = '''
import dash
from dash import dcc, html, Input, Output
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go

# Load processed SpaceX data
df = pd.read_csv('spacex_launches_processed.csv')
df['date_utc'] = pd.to_datetime(df['date_utc'])

# Initialize Dash app
app = dash.Dash(__name__)

# Define app layout
app.layout = html.Div([
    html.H1("SpaceX Launch Analysis Dashboard", style={'text-align': 'center'}),
    
    html.Div([
        html.Div([
            html.Label("Select Rocket Type:"),
            dcc.Dropdown(
                id='rocket-dropdown',
                options=[{'label': 'All Rockets', 'value': 'ALL'}] + 
                        [{'label': rocket, 'value': rocket} for rocket in df['rocket_name'].unique()],
                value='ALL'
            )
        ], style={'width': '48%', 'display': 'inline-block'}),
        
        html.Div([
            html.Label("Select Launch Site:"),
            dcc.Dropdown(
                id='site-dropdown',
                options=[{'label': 'All Sites', 'value': 'ALL'}] + 
                        [{'label': site, 'value': site} for site in df['launchpad_name'].unique()],
                value='ALL'
            )
        ], style={'width': '48%', 'float': 'right', 'display': 'inline-block'})
    ]),
    
    html.Div([
        dcc.Graph(id='success-rate-chart')
    ]),
    
    html.Div([
        dcc.Graph(id='launches-timeline')
    ]),
    
    html.Div([
        dcc.Graph(id='payload-analysis')
    ])
])

# Callback for success rate chart
@app.callback(
    Output('success-rate-chart', 'figure'),
    [Input('rocket-dropdown', 'value'),
     Input('site-dropdown', 'value')]
)
def update_success_rate(selected_rocket, selected_site):
    filtered_df = df.copy()
    
    if selected_rocket != 'ALL':
        filtered_df = filtered_df[filtered_df['rocket_name'] == selected_rocket]
    if selected_site != 'ALL':
        filtered_df = filtered_df[filtered_df['launchpad_name'] == selected_site]
    
    success_by_year = filtered_df.groupby('year')['success'].agg(['count', 'sum', 'mean']).reset_index()
    success_by_year['success_rate'] = success_by_year['mean'] * 100
    
    fig = px.bar(success_by_year, x='year', y='success_rate', 
                 title='Success Rate by Year (%)')
    return fig

# Callback for launches timeline
@app.callback(
    Output('launches-timeline', 'figure'),
    [Input('rocket-dropdown', 'value'),
     Input('site-dropdown', 'value')]
)
def update_timeline(selected_rocket, selected_site):
    filtered_df = df.copy()
    
    if selected_rocket != 'ALL':
        filtered_df = filtered_df[filtered_df['rocket_name'] == selected_rocket]
    if selected_site != 'ALL':
        filtered_df = filtered_df[filtered_df['launchpad_name'] == selected_site]
    
    launches_by_year = filtered_df.groupby('year').size().reset_index(name='launches')
    
    fig = px.line(launches_by_year, x='year', y='launches', 
                  title='Number of Launches Over Time')
    return fig

if __name__ == '__main__':
    app.run_server(debug=True)
'''

with open('spacex_dash_app.py', 'w') as f:
    f.write(dash_app_code)

print(f"\n✅ Created Plotly Dash application: spacex_dash_app.py")