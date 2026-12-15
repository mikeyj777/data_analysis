'''

How much has the length of the American winter changed?

Climatology · Event detection and trend analysis

Investigate whether the duration of the frost-free growing season has changed 
over the past several decades.


Dataset: NOAA Climate Data Online — obtain daily minimum temperatures from a station 
with approximately 50 years of records, such as a suitable station near the Tri-Cities.

Suggested packages: pandas, numpy, scipy, matplotlib

Objectives:
- Identify the last spring freeze of each year.
- Identify the first autumn freeze of each year.
- Calculate the frost-free season duration.
- Plot the duration against year.
- Determine the rate of change in days per decade.

For this investigation, use 0°C as the freeze threshold. We're measuring the freeze-free 
season as a proxy for winter duration, rather than meteorological winter itself.

use the strict meteorological season definitions.
Parameter	Search window
Last spring freeze	March 1 – May 31
First autumn freeze	September 1 – November 30
Freeze threshold	Daily minimum temperature ≤ 0°C

'''

import numpy as np
import pandas as pd
import matplotlib.pyplot as plt

df = pd.read_csv('4_shorter_winters/data/NOAA_Butte_Bert_Mooney_Airport_Daily_TMIN_Full_Record.csv')

# df = pd.read_csv('4_shorter_winters/data/NOAA_Bangor_International_Airport_Daily_TMIN_Full_Record.csv')
# df = pd.read_csv('4_shorter_winters/data/NOAA_Bangor_International_Airport_Daily_TMIN_1976-2025.csv')
# df = pd.read_csv('4_shorter_winters/data/NOAA_Bristol_Airport_Daily_TMIN_1976-2025.csv')

df['date'] = pd.to_datetime(df['date'], errors='coerce').dropna()
df = df[df['date'] > pd.to_datetime('1969-12-31')]
df['min_temp_c_rolling'] = df['tmin_c'].rolling(window=5).mean()
yearly_grps = df.groupby(df['date'].dt.year)


# Identify the last spring freeze of each year.
# Identify the first autumn freeze of each year.
year = 0
yearly_data = []
for _, grp in yearly_grps:
  try:
    year = grp['date'].min().year
    spring_freeze_data = grp[(grp['date'].dt.month >= 3) & (grp['date'].dt.month <= 5) & (grp['min_temp_c_rolling'] <= 0)]
    latest_spring_freeze_date = spring_freeze_data['date'].max()
    fall_freeze_data = grp[(grp['date'].dt.month >= 9) & (grp['date'].dt.month <= 11) & (grp['min_temp_c_rolling'] <= 0)]
    first_fall_freeze_date = fall_freeze_data['date'].min()
    # Calculate the frost-free season duration.
    thawed_delta = first_fall_freeze_date - latest_spring_freeze_date
    thawed_secs = thawed_delta.total_seconds()
    thawed_days = thawed_secs / 60 / 60 / 24
    yearly_data.append({
      'year': year,
      'latest_spring_freeze_date': latest_spring_freeze_date,
      'first_fall_freeze_date': first_fall_freeze_date,
      'thawed_days': thawed_days
    })
  except Exception as e:
    print(f'Error in calculating annual data.  Year:{year}.  Err: {e}')
    
df_annual = pd.DataFrame(yearly_data)

years = df_annual['year'].values
thawed = df_annual['thawed_days'].values

poly = np.polynomial.Polynomial.fit(years, thawed, deg=1)

# Plot the duration against year.
df_annual.plot.scatter(
    x='year',
    y='thawed_days',
    alpha=0.8,  # Slight transparency
    title='Thawed Days by Year',
    figsize=(8, 5),
)
plt.plot(years, poly(years), c='red')
plt.show()

# Determine the rate of change in days per decade.


apple = 1

