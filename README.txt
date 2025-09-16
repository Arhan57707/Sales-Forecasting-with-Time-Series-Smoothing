 Sales Forecasting with Time Series Smoothing

Author:Arhan57707  
Date:September 2025

## Overview

This project demonstrates time series sales forecasting using moving average smoothing, implemented in Python with Pandas, NumPy, and Matplotlib. The goal is to analyze historical sales data, identify trends, and forecast future sales by reducing noise and fluctuations in the time series.

## Project Objectives

- Clean and preprocess sales data using Pandas.
- Apply moving average smoothing with NumPy to highlight trends.
- Visualize raw vs. smoothed sales data using Matplotlib.
- Analyze the impact of different smoothing window sizes.
- Provide actionable insights for business decision-making.

## Dataset

The dataset used is a simple time series of sales recorded over regular intervals (daily/weekly/monthly).
- Columns: `Date`, `Sales`
- Example included as `sales_data.csv`.
- Source: Sample dataset (or specify original source, e.g. Kaggle).

## Implementation

- Data Loading: Sales data loaded with Pandas for easy manipulation.
- Data Cleaning: Handling missing values, sorting by date.
- Smoothing:Computing moving averages using NumPy `convolve()`.
- Visualization: Raw and smoothed data plotted with Matplotlib for comparative analysis.

## How to Run

1. Clone this repository:
    ```
    git clone https://github.com/yourusername/sales-forecasting-smoothing.git
    cd sales-forecasting-smoothing
    ```
2. Install requirements:
    ```
    pip install pandas numpy matplotlib
    ```
3. Run the notebook or script:
    - Open `sales_forecasting.ipynb` in Jupyter Notebook
    - Or run `python sales_forecasting.py`

4. Make sure `sales_data.csv` is present in your working directory.

## Results

- Raw sales data and smoothed trends visualized for easy comparison.
- Insights into optimal smoothing window size for sales forecasting.
- Practical recommendations for business planning based on clear trends.

## Sample Output

![sales_trend_example](images/sales_trend_example.png)  
*Sample chart comparing raw sales and 3-day moving average smoothing.*

## Extensions

- Try larger window sizes (e.g., 5-day, 7-day) and compare results.
- Use Pandas `.ewm()` for exponential smoothing.
- Apply forecasting to predict future sales