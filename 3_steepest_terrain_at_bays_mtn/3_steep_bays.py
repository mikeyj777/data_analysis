'''
3. Where is the steepest terrain on Bays Mountain?

Geospatial science · Numerical differentiation

Use elevation data to calculate and visualize the spatial distribution of terrain steepness 
around Bays Mountain in Kingsport.

Dataset: OpenTopography (https://opentopography.org/) — obtain a digital elevation model (DEM), preferably a 30-meter resolution dataset, 
covering Bays Mountain.

Suggested packages: rasterio, numpy, matplotlib

Objectives:
- Load the elevation raster into a two-dimensional NumPy array.
- Generate a color-coded elevation map.
- Calculate the elevation gradient in both spatial directions.
- Generate a map of terrain slope in degrees.
- Determine what percentage of the terrain exceeds a 20° slope.

'''

import os
import sys
import numpy as np
import rasterio
import matplotlib.pyplot as plt

sys.path.append(os.path.dirname(os.path.dirname((os.path.abspath(__file__)))))

coords_sw = {
  'lat': 36.507599,
  'lon': -82.612793,
}

coords_ne = {
  'lat': 36.511193,
  'lon': -82.609201
}

xmin = min(coords_sw['lon'], coords_ne['lon'])
xmax = max(coords_sw['lon'], coords_ne['lon'])
ymin = min(coords_sw['lat'], coords_ne['lat'])
ymax = max(coords_sw['lat'], coords_ne['lat'])

ns_dist = 401.58 # meters
ew_dist = 322.20 # meters

dx = ew_dist / (xmax - xmin)
dy = ns_dist / (ymax - ymin) 

# Load the elevation raster into a two-dimensional NumPy array.
with rasterio.open('3_steepest_terrain_at_bays_mtn/data/output_be.tif') as src:
  z = src.read(1, masked=True).astype(float).filled(np.nan)
  dx *= src.res[0]
  dy *= src.res[1]

elev_data = []
for j in range(z.shape[0]):
  y = j * dy
  for i in range(z.shape[1]):
    x = i * dx
    elev = float(z[j, i])
    elev_data.append([x, y, elev])

elev = np.array(elev_data)

# Generate a color-coded elevation map.

x = elev[:, 0]
y = elev[:, 1]
z = elev[:, 2]

fig, ax = plt.subplots(figsize=(8, 6))
sc = ax.scatter(x, y, c=z, cmap="terrain", s=10)
ax.set_aspect("equal", adjustable="box")
cbar = fig.colorbar(sc, ax=ax, shrink=0.8)
cbar.set_label("Elevation (m)")

ax.set_xlabel("X Distance from Origin (m)")
ax.set_ylabel("Y Distance from Origin (m)")
ax.set_title("Elevation (m)")
plt.tight_layout()
plt.show()

apple = 1