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
import calendar 
import pandas as pd
import matplotlib.pyplot as plt

sys.path.append(os.path.dirname((os.path.abspath(__file__))))

def plot_data(grouped, time_pd):
  plt.errorbar(
  x=grouped['mean'].index,
  y=grouped['mean'],
  yerr=grouped['std'],
  fmt='o-',
  capsize=5
  )

  plt.xlabel(time_pd)
  plt.ylabel('Mean Discharge (ft3/sec)')
  plt.title(f'Mean {time_pd}ly Discharge ± 1 Standard Deviation')
  plt.grid(alpha=0.3)
  plt.xticks(rotation=45)
  plt.tight_layout()
  plt.show()
  

df = pd.read_csv('1_miss_river/data/daily-data-mean.csv')
df['time'] = pd.to_datetime(df['time'])

# Analysis by month

# Calculate the mean discharge for each calendar month.
# Determine the standard deviation of discharge for each month.
# Identify the months with the highest and lowest average discharge.

monthly_stats = df.groupby(df['time'].dt.month)['value'].agg(['mean', 'std'])

monthly_data = {
  'mean': monthly_stats['mean'],
  'stdev': monthly_stats['std'],
  'min_month': monthly_stats['mean'].idxmin(),
  'max_month': monthly_stats['mean'].idxmax(),
}

for mm in ['min', 'max']:
  month_idx = monthly_data[f'{mm}_month']
  monthly_data[f'{mm}_month'] = calendar.month_abbr[month_idx]

print(
  f'''
  Analysis by month

  Calculate the mean discharge for each calendar month.
  {monthly_data['mean']}\n\n
  Determine the standard deviation of discharge for each month.
  {monthly_data['stdev']}\n\n
  Identify the months with the highest and lowest average discharge.
  min: {monthly_data['min_month']}
  max: {monthly_data['max_month']}
  \n\n\n
  '''
)

plot_data(grouped=monthly_stats, time_pd='Month')

# Annual analysis

# Determine which year had the greatest annual mean discharge.
# Plot the annual seasonal cycle with a shaded band of ±1 standard deviation.

yearly_stats = df.groupby(df['time'].dt.year)['value'].agg(['mean', 'std'])

max_year = int(yearly_stats['mean'].idxmax())

print(f'Determine which year had the greatest annual mean discharge: {max_year}')


print('Plot the annual seasonal cycle with a shaded band of ±1 standard deviation. (Showing...)')

plot_data(grouped=yearly_stats, time_pd='Year')

apple = 1