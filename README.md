# SpaceX Launch Analysis - Data Science Capstone Project

## Project Overview

This capstone project provides a comprehensive analysis of SpaceX launch data, featuring data collection, exploratory data analysis, interactive visualizations, SQL analysis, machine learning predictions, and interactive dashboards.

## Project Structure

```
SpaceX-Launch-Analysis-Capstone/
├── data/
│   ├── raw/                          # Original API data
│   ├── processed/                    # Cleaned and engineered data  
│   └── external/                     # Additional datasets
├── notebooks/
│   ├── 01-data-collection.ipynb     # Data gathering from SpaceX API
│   ├── 02-data-wrangling.ipynb      # Data cleaning and processing
│   ├── 03-eda-visualization.ipynb   # Exploratory data analysis
│   ├── 04-sql-analysis.ipynb        # SQL database analysis
│   ├── 05-folium-maps.ipynb         # Interactive mapping
│   ├── 06-plotly-dash.ipynb         # Dashboard development
│   └── 07-predictive-modeling.ipynb # Machine learning models
├── src/
│   ├── data_collection/              # Data retrieval scripts
│   ├── analysis/                     # Analysis modules
│   └── visualization/                # Plotting utilities
├── reports/
│   ├── figures/                      # Generated charts and plots
│   └── presentation.pdf              # Final presentation
├── models/                           # Trained ML models
└── README.md                         # This file
```

## Data Sources

- **SpaceX API v4**: https://api.spacexdata.com/v4/
- **Launch Data**: 205 launches from 2006-2022
- **Rocket Information**: Falcon 1, Falcon 9, Falcon Heavy, Starship
- **Launch Sites**: KSC, CCSFS, VAFB, Kwajalein Atoll

## Key Findings

### Launch Success Analysis
- **Overall Success Rate**: 96.79% (181/187 historical launches)
- **Falcon 9**: 98.32% success rate (176/179 launches)
- **Falcon Heavy**: 100% success rate (3/3 launches) 
- **Falcon 1**: 40% success rate (2/5 launches)

### Launch Site Performance
- **KSC LC 39A**: 100% success rate (55 launches)
- **CCSFS SLC 40**: 97.98% success rate (99 launches)
- **VAFB SLC 4E**: 96.43% success rate (28 launches)
- **Kwajalein Atoll**: 40% success rate (5 launches)

### Temporal Trends
- Launch frequency increased dramatically from 2017 onwards
- Perfect success rates achieved in 2017-2021
- 44 launches in 2022 with 97.73% success rate

## Technical Implementation

### 1. Data Collection & Wrangling
- RESTful API data extraction using `requests`
- JSON data normalization with `pandas`
- Feature engineering for temporal and categorical variables
- Data validation and cleaning processes

### 2. Exploratory Data Analysis (EDA)
- Statistical analysis of launch success patterns
- Correlation analysis between variables
- Distribution analysis of launches by time, location, and rocket type
- Success rate trends over time

### 3. SQL Database Analysis
- SQLite database creation with normalized schema
- Complex queries for aggregated statistics
- Year-over-year performance comparisons
- Launch site utilization analysis

### 4. Interactive Visualizations

#### Folium Interactive Maps
- Geographic visualization of launch sites
- Success rate indicators with color coding
- Popup information with detailed statistics
- Launch trajectory and landing site mapping

#### Plotly Dash Dashboard
- Real-time filtering by rocket type and launch site
- Interactive time series charts
- Success rate visualization
- Payload analysis dashboard

### 5. Predictive Analysis

#### Machine Learning Models
- **Random Forest**: 97.37% accuracy (best performing)
- **Logistic Regression**: 94.74% accuracy
- **Support Vector Machine**: 94.74% accuracy
- **K-Nearest Neighbors**: 94.74% accuracy

#### Feature Importance
1. Cumulative flights experience (32.7%)
2. Flight number sequence (27.2%) 
3. Years since company founding (11.4%)
4. Day of year (seasonal effects) (11.1%)
5. Rocket type (7.0%)

## Key Technologies Used

- **Python**: Primary programming language
- **Pandas**: Data manipulation and analysis
- **Scikit-learn**: Machine learning algorithms
- **Plotly & Dash**: Interactive visualizations
- **Folium**: Interactive mapping
- **SQLite**: Database storage and analysis
- **Matplotlib/Seaborn**: Statistical plotting

## Model Deployment

The trained Random Forest model can predict launch success with 97.37% accuracy using features such as:
- Rocket type (Falcon 1, Falcon 9, Falcon Heavy)
- Launch site location
- Temporal factors (month, day of year)
- Mission sequence number
- Payload characteristics

## Business Impact

This analysis provides valuable insights for:
- **Launch Planning**: Optimal timing and site selection
- **Risk Assessment**: Success probability estimation
- **Competitive Analysis**: SpaceX performance benchmarking
- **Investment Decisions**: Data-driven market analysis

## Future Enhancements

- Real-time data pipeline integration
- Landing success prediction modeling
- Cost analysis integration
- Weather impact correlation analysis
- Satellite deployment success tracking

## Files and Deliverables

### Core Analysis Files
- `spacex_launches_processed.csv` - Cleaned launch dataset
- `spacex_analysis.db` - SQLite database with launch data
- `spacex_sql_analysis.sql` - Comprehensive SQL queries

### Interactive Applications
- `spacex_dash_app.py` - Plotly Dash dashboard application
- `spacex_launch_sites_interactive_map.html` - Folium interactive map

### Machine Learning Assets
- `best_launch_success_model.pkl` - Trained Random Forest model
- `launch_success_predictor.py` - Prediction utility function
- `ml_model_results.json` - Model comparison results

### Visualization Assets
- `spacex_launch_frequency.png` - Launch analysis dashboard
- SQL result CSV files for presentation

## Installation and Usage

```bash
# Install required packages
pip install pandas numpy scikit-learn plotly dash folium requests

# Run the Dash dashboard
python spacex_dash_app.py

# Open the interactive map
open spacex_launch_sites_interactive_map.html

# Use the prediction model
python launch_success_predictor.py
```

## Author

Data Science Capstone Project
SpaceX Launch Analysis
August 2025
