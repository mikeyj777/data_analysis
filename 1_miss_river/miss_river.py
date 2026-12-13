'''

Does the Mississippi River have a predictable annual cycle?

Hydrology · Time-series analysis

Determine whether the Mississippi River has a statistically identifiable seasonal discharge pattern and how much it varies between years.

Dataset: USGS Water Data — select a Mississippi River monitoring station with at least 20 years of daily discharge records.

Suggested packages: pandas, numpy, matplotlib

Objectives:
- Calculate the mean discharge for each calendar month.
- Determine the standard deviation of discharge for each month.
- Identify the months with the highest and lowest average discharge.
- Determine which year had the greatest annual mean discharge.
- Plot the annual seasonal cycle with a shaded band of ±1 standard deviation.

'''

import os
import sys

sys.path.append(os.path.dirname((os.path.abspath(__file__))))

import pandas as pd

df = pd.read_csv('1_miss_river/data/daily-data-mean.csv')
df['time'] = pd.to_datetime(df['time'])

# Analysis by month

# Calculate the mean discharge for each calendar month.
# Determine the standard deviation of discharge for each month.
# Identify the months with the highest and lowest average discharge.

monthly_data = {
  'mean': df.groupby(df['time'].dt.month).value.mean(),
  'stdev': df.groupby(df['time'].dt.month).value.std(),
  'min_month': df.groupby(df['time'].dt.month).value.idxmin(),
  'max_month': df.groupby(df['time'].dt.month).value.idxmax(),
}

apple = 1