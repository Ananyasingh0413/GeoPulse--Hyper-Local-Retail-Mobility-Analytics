# GeoPulse: Hyper-Local Retail Mobility Analytics

## 1. Project Overview

GeoPulse is a 20-day Hyper-Local Retail Mobility Analytics project that analyzes synthetic GPS mobility data to understand device movement, retail store catchment areas, store performance and spatial proximity.

The project uses Python-based data analysis, geospatial calculations, visualization and automated testing to generate insights for retail location planning.

## 2. Project Objectives

- Generate and validate synthetic GPS mobility data.
- Analyze device proximity to retail stores.
- Identify devices within a 500-meter catchment radius.
- Perform spatial distance calculations.
- Analyze store performance and customer movement patterns.
- Develop a reusable spatial analysis pipeline.
- Generate structured analytical reports and visualizations.

## 3. Technology Stack

### Technologies Used
- Python
- Pandas
- NumPy
- Matplotlib
- Folium
- Jupyter Notebook
- Pytest
- Git and GitHub

### Additional Project Architecture / Planned Technologies
- Snowflake
- PySpark
- Apache Sedona
- dbt
- SQL

Note: The additional technologies are part of the planned architecture and should not be considered implemented unless supported by project code.

## 4. Dataset Overview

- GPS Records: 100
- Retail Stores: 5
- Device-Store Comparisons: 500
- Missing Values: 0
- Duplicate Records: 0

GPS dataset fields include DeviceID, Lat, Long and Timestamp.

## 5. Week 1 – GPS Data Generation and Analysis

- Generated synthetic GPS mobility records.
- Performed exploratory data analysis.
- Checked missing values and duplicate records.
- Validated GPS coordinate ranges.
- Prepared datasets for spatial analysis.

## 6. Week 2 – Spatial Catchment Analysis

Implemented geographical distance calculations using the Haversine formula.

- Catchment Radius: 500 meters
- Total Comparisons: 500
- Records Within 500m: 4
- Records Outside 500m: 496

### Store-wise Results

| Store | Devices Within 500m |
|---|---:|
| Store A | 1 |
| Store B | 0 |
| Store C | 1 |
| Store D | 1 |
| Store E | 1 |

## 7. Week 3 – Advanced Retail Analytics

Activities included:

- Store visitor comparison.
- Store performance analysis.
- Customer movement analysis.
- Multi-store visitor analysis.
- Store distance analysis.
- Store cannibalization analysis.
- Advanced retail insights.

### Key Findings

- Four stores recorded GPS proximity matches.
- Store B recorded no matches within 500 meters.
- Multi-store visitor analysis found 0 multi-store visitors in the available sample.
- Store A, C, D and E each recorded one catchment match.

## 8. Week 4 – Pipeline and Final Integration

- Developed a modular Python spatial catchment pipeline.
- Generated structured CSV and JSON outputs.
- Created catchment summaries.
- Generated pipeline execution summaries.
- Prepared spatial validation reports.
- Completed project testing and documentation.

### Day 19 Outputs

- outputs/day19_catchment_summary.csv
- outputs/day19_pipeline_summary.json
- outputs/day19_spatial_analysis.csv
- outputs/day19_validation_report.json

### Day 20 Final Reports

- reports/day19_catchment_pipeline_report.md
- reports/day20_final_project_report.md

## 9. Automated Testing

The project includes automated tests using Pytest.

| Test Category | Tests Passed |
|---|---:|
| Catchment Analysis | 3 |
| GPS Validation | 3 |
| Store Validation | 3 |
| Total | 9/9 |

Run tests using:

```bash
python -m pytest -v
```

All 9 automated tests passed successfully.

## 10. Interactive Geospatial Visualization

Created an interactive map using Folium.

Features:
- GPS device location markers.
- Five retail store locations.
- 500-meter catchment circles.
- Interactive markers and popups.
- Esri World Street Map tiles.

Output: `outputs/geopulse_interactive_map.html`

## 11. Project Structure

```text
GeoPulse/
├── data/
├── dbt/
├── notebooks/
├── outputs/
├── reports/
├── sql/
├── src/
│   └── geopulse/
│       ├── catchment.py
│       ├── config.py
│       ├── data_loader.py
│       ├── pipeline.py
│       ├── store_validation.py
│       └── validation.py
├── tests/
│   ├── test_catchment.py
│   ├── test_gps_validation.py
│   └── test_store_validation.py
├── README.md
└── pytest.ini
```

## 12. Limitations

- The project uses synthetic GPS observations.
- The sample contains only 100 GPS records.
- Proximity matches do not establish actual customer visits.
- Larger real-world datasets would be required for reliable commercial decisions.
- Snowflake, PySpark, Apache Sedona and dbt are planned extensions unless separately implemented.

## 13. Conclusion

GeoPulse demonstrates how Python, geospatial distance calculations, data validation, customer movement analysis and visualization can support hyper-local retail mobility analytics.

The 20-day project brings together data preparation, spatial analysis, retail insights, pipeline development, automated testing and final documentation.

**Final Testing Result: 9/9 Tests Passed.**


## Final Interactive Dashboard

GeoPulse includes an interactive retail mobility dashboard developed using Streamlit.

### Dashboard Features
- Executive overview with key performance indicators
- Interactive 3D H3 hexagonal heatmap using PyDeck
- GPS activity visualization
- Store-wise performance analysis
- 500-meter catchment analysis
- Store-to-store distance analysis
- Date, hour and store filters
- Business insights based on spatial analysis

### Technology Stack
- Python
- Pandas and NumPy
- Streamlit
- PyDeck
- H3
- Plotly
- Folium
- Pytest

### Run the Dashboard

Install dependencies:

```bash
pip install -r requirements.txt
```

Start the application:

```bash
python -m streamlit run app.py
```

Open the local URL displayed in the terminal.

### Data Disclaimer
This project uses synthetic GPS data for demonstration and analysis. Geographic proximity does not confirm actual store visits or purchases.
