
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
