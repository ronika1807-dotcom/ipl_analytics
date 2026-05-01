# IPL 2026 Analytics - Project Summary

## Business Problem
Predict team performance and player rankings for IPL 2026 season using data analytics and machine learning.

## Pipeline Architecture
- **Bronze Layer**: Raw data scraped from Wikipedia (2026 IPL stats)
- **Silver Layer**: Cleaned and transformed data with proper data types
- **Gold Layer**: Business-ready aggregated tables for analytics

## Database Configuration
- **Server**: MySQL (localhost:3306)
- **User**: root
- **Password**: Ronika@123
- **Database**: ipl_analytics
- **Schemas**: bronze, silver, gold

## Files Structure
1. `1.data_extraction.py` - Scrapes IPL 2026 data from Wikipedia
2. `2.database_connection.py` - MySQL connection handler
3. `3.data_loading_bronze.py` - Loads raw CSVs into Bronze layer
4. `4.data_cleaning_silver.py` - Cleans and transforms data to Silver layer
5. `5.data_transform_gold.py` - Creates business-ready Gold layer tables
6. `6.streamlit_eda.py` - Streamlit dashboard with visualizations and ML

## ML Use Cases
- Linear Regression: Predict points from wins
- KMeans Clustering: Group teams by performance
- Performance labeling: Elite/Good/Average for players

## How to Run
1. Start MySQL server
2. Run: `python 2.database_connection.py` (creates DB and schemas)
3. Run: `python 1.data_extraction.py` (scrapes data)
4. Run: `python 3.data_loading_bronze.py` (loads Bronze)
5. Run: `python 4.data_cleaning_silver.py` (creates Silver)
6. Run: `python 5.data_transform_gold.py` (creates Gold)
7. Run: `streamlit run 6.streamlit_eda.py` (launches dashboard)

Or simply run `run_dashboard.bat` to start the Streamlit app.

## Dashboard URL
http://localhost:8501
