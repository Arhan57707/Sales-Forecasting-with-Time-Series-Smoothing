import pandas as pd 
import numpy as np 
import matplotlib.pyplot as plt

data = pd.read_csv('time_series_sales.csv', parse_dates=['Date'])
print(data.head())

#check basic info and stats:
print(data.info())
print(data.describe())

#plot sales with matplotlib
plt.figure(figsize=(10,5))
plt.plot(data['Date'], data['Sales'], label='Raw Sales')
plt.title('Raw Sales Data Over Time')
plt.xlabel('Date')
plt.ylabel('Sales')
plt.legend()
plt.show()

#checking missing values and dropping them
print(data.isnull().sum())

#sort data by date
data = data.sort_values('Date')
#defining moving average function
def moving_average(series, window_size):
    window = np.ones(window_size) / window_size
    return np.convolve(series, window, mode='valid')
#apply moving average
sales = data['Sales'].values
smoothed_sales = moving_average(sales, 3)

#visualize smoothed sales vs raw data plotting both for comparison 
plt.figure(figsize=(10,5))
plt.plot(data['Date'], sales, label='Raw Sales')
plt.plot(data['Date'][2:], smoothed_sales, label='3-Day Moving Average', color='orange')
plt.title('Sales Data Smoothing')
plt.xlabel('Date')
plt.ylabel('Sales')
plt.legend()
plt.show()