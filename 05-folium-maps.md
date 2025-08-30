# SpaceX Interactive Mapping with Folium
## Capstone Project - Notebook 5

This notebook creates interactive geographic visualizations of SpaceX launch sites.

### Folium Map Creation
```python
import folium
import pandas as pd

# Create base map
spacex_map = folium.Map(
    location=[28.5618571, -80.577366],  # Cape Canaveral
    zoom_start=6,
    tiles='OpenStreetMap'
)

# Launch site coordinates
launch_sites = {
    'KSC LC 39A': [28.6083, -80.6041],
    'CCSFS SLC 40': [28.5622, -80.5773], 
    'VAFB SLC 4E': [34.632, -120.611],
    'Kwajalein Atoll': [9.0479, 167.4421]
}
```

### Interactive Markers
```python
# Add markers with launch statistics
for site_name, coords in launch_sites.items():
    site_data = launches_df[launches_df['launchpad_name'] == site_name]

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
            popup=popup_text,
            icon=folium.Icon(color='green' if success_rate > 0.9 else 'orange')
        ).add_to(spacex_map)
```

### Geographic Insights
- 🗺️ Interactive map with click-enabled statistics
- 🎯 Color-coded success rate indicators
- 📍 Strategic coastal locations for orbital mechanics
- 🌊 Geographic specialization by mission type

### Next Steps
Proceed to Notebook 6 for Plotly Dash dashboard development.
