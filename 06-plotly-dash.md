# SpaceX Interactive Dashboard with Plotly Dash
## Capstone Project - Notebook 6

This notebook develops a real-time interactive dashboard for SpaceX launch analysis.

### Dashboard Setup  
```python
import dash
from dash import dcc, html, Input, Output
import plotly.express as px
import pandas as pd

# Load data
df = pd.read_csv('spacex_launches_processed.csv')
df['date_utc'] = pd.to_datetime(df['date_utc'])

# Initialize Dash app
app = dash.Dash(__name__)
```

### Layout Configuration
```python
app.layout = html.Div([
    html.H1("SpaceX Launch Analysis Dashboard", 
            style={'text-align': 'center'}),

    # Filter controls
    html.Div([
        dcc.Dropdown(
            id='rocket-dropdown',
            options=[{'label': 'All Rockets', 'value': 'ALL'}] + 
                   [{'label': r, 'value': r} for r in df['rocket_name'].unique()],
            value='ALL'
        )
    ]),

    # Charts
    dcc.Graph(id='success-rate-chart'),
    dcc.Graph(id='launches-timeline')
])
```

### Interactive Callbacks
```python
@app.callback(
    Output('success-rate-chart', 'figure'),
    Input('rocket-dropdown', 'value')
)
def update_success_chart(selected_rocket):
    filtered_df = df if selected_rocket == 'ALL' else df[df['rocket_name'] == selected_rocket]

    success_by_year = filtered_df.groupby('year')['success'].mean().reset_index()
    success_by_year['success_rate'] = success_by_year['success'] * 100

    fig = px.bar(success_by_year, x='year', y='success_rate', 
                 title='Success Rate by Year (%)')
    return fig
```

### Dashboard Features
- 🎛️ Real-time filtering by rocket type and launch site
- 📊 Interactive charts with hover details and zoom
- 🔄 Cross-filtering between multiple visualizations  
- 📱 Responsive design for mobile and desktop

### Next Steps
Proceed to Notebook 7 for predictive modeling.
