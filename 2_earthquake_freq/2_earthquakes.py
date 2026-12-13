'''

2. How does earthquake frequency change with magnitude?
World seismicity map. Earthquakes represented are (1) M5.51, 1900e2002,... | Download Scientific Diagram

Seismology · Logarithmic relationships

Investigate whether the frequency of earthquakes follows a recognizable mathematical relationship with earthquake magnitude.

Dataset: USGS Earthquake Catalog — download one year of global earthquakes with magnitude 4.0 or greater in CSV format.

Suggested packages: pandas, numpy, scipy, matplotlib

Objectives:

- A. Calculate the cumulative earthquake count \(N(M)\) at magnitude thresholds of 4.0, 4.2, 4.4, etc.
- B. Plot \(N(M)\) versus \(M\) using linear axes.
- C. Repeat using a logarithmic vertical axis.
- D. Perform linear regression of \(\log_{10}N(M)\) against \(M\), excluding zero counts.
- E. Calculate the ratio \(N(6.0)/N(5.0)\) directly from the observed data.
- F. Calculate that same ratio using your fitted mathematical model and compare the two results.

'''

import math
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
from scipy import stats

def plot_data(x, y, logornot = ''):
  plt.scatter(x, y)
  plt.xlabel('M or greater magnitude')
  plt.title(f'{logornot}Count of earthquakes')
  plt.grid(alpha=0.3)
  plt.show()
  

df = pd.read_csv('2_earthquake_freq/data/usgs_earthquake_data_2025.csv')

# A. Calculate the cumulative earthquake count \(N(M)\) at magnitude thresholds of 4.0, 4.2, 4.4, etc.
df['mag'] = df['mag'].astype(float)
min_mag  = df['mag'].min() 
max_mag = df['mag'].max()
max_mag = math.ceil(max_mag)
step = 0.2

intervals = int((max_mag - min_mag) / step) + 1

mags = np.linspace(min_mag, max_mag, intervals)

groups = {}
counts = {}
counts_log10 = {}

for m in mags:
  data_in_bin = df['mag'].loc[(df['mag'] >= m) & (df['mag'] < m + step)]
  if len(data_in_bin) == 0:
    continue
  data = df['mag'].loc[df['mag'] >= m]
  groups[m] = data
  counts[m] = len(data)
  counts_log10[m] = math.log10(len(data))

x = list(counts.keys())
y = list(counts.values())
y_log = list(counts_log10.values())

# B. Plot \(N(M)\) versus \(M\) using linear axes.
plot_data(x, y)
# C. Repeat using a logarithmic vertical axis.
plot_data(x, y_log, logornot='Log ')

# D. Perform linear regression of \(\log_{10}N(M)\) against \(M\), excluding zero counts.
# note - zero counts omitted during data aggregation
res = stats.linregress(x, y_log)
m = res.slope
b = res.intercept

# E. Calculate the ratio \(N(6.0)/N(5.0)\) directly from the observed data.
ans = 0
if 5 in counts and 6 in counts and counts[5] > 0:
  ans = counts[6] / counts[5]

print(f'ratio \(N(6.0)/N(5.0)\) directly from the observed data: {ans}')

# F. Calculate that same ratio using your fitted mathematical model and compare the two results.

ans_6 = m * 6 + b
ans_5 = m * 5 + b

ans_65 = 0
if ans_5 != 0:
  ans_65 = ans_6 / ans_5
  
print(f'ratio of regressed log10_N(6) / log_10N(5): {ans_65}')

apple = 1
