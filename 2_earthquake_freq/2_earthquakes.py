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

df = pd.read_csv('2_earthquake_freq/data/usgs_earthquake_data_2025.csv')

# Calculate the cumulative earthquake count \(N(M)\) at magnitude thresholds of 4.0, 4.2, 4.4, etc.
min_mag  = float(df['mag'].min()) 
max_mag = float(df['mag'].max())
max_mag = math.ceil(max_mag)
step = 0.2

intervals = (max_mag - min_mag) / step

mags = np.linspace(min_mag, max_mag,)

groups = {mag:df['mag'].loc[df['mag' >= mag]] for mag in }