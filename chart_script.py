import pandas as pd
import plotly.express as px
import plotly.graph_objects as go

# Load the SpaceX launches data
df = pd.read_csv("spacex_launches_processed.csv")

# Filter for historical launches only (upcoming=False)
historical_df = df[df['upcoming'] == False].copy()

# Convert date_utc to datetime if needed
historical_df['date_utc'] = pd.to_datetime(historical_df['date_utc'])

# Group by year and count launches
yearly_launches = historical_df.groupby('year').size().reset_index(name='launches')

# Create line chart
fig = go.Figure()

fig.add_trace(go.Scatter(
    x=yearly_launches['year'],
    y=yearly_launches['launches'],
    mode='lines+markers',
    line=dict(color='#1FB8CD', width=3),
    marker=dict(color='#1FB8CD', size=8),
    name='Launches',
    hovertemplate='Year: %{x}<br>Launches: %{y}<extra></extra>'
))

# Update layout
fig.update_layout(
    title='SpaceX Launch Frequency by Year',
    xaxis_title='Year',
    yaxis_title='Launches',
    showlegend=False
)

# Update traces
fig.update_traces(cliponaxis=False)

# Save the chart
fig.write_image("spacex_launch_frequency.png")