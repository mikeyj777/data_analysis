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
import math
import numpy as np
import rasterio
import matplotlib.colors as mcolors
import matplotlib.pyplot as plt
import plotly.express as px

sys.path.append(os.path.dirname(os.path.dirname((os.path.abspath(__file__)))))

def calc_grad_degrees(j, i, grad):
  grad_y = grad[0]
  grad_x = grad[1]
  grad_y_at_coord = grad_y[j,i]
  grad_x_at_coord = grad_x[j, i]
  ans = 0
  if grad_y_at_coord is not None and grad_x_at_coord is not None and grad_x_at_coord != 0:
    ans = math.atan2(grad_y_at_coord, grad_x_at_coord)
    ans *= 180 / math.pi
  return ans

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
  elev_src = src.read(1, masked=True).astype(float).filled(np.nan)
  dx *= src.res[0]
  dy *= src.res[1]

grad = np.gradient(elev_src, dy, dx)
elev_data = []
grad_degs = []
idx = 0
for j in range(elev_src.shape[0]-1, -1, -1):
  y = idx * dy
  idx += 1
  for i in range(elev_src.shape[1]):
    x = i * dx
    elev = float(elev_src[j, i])
    elev_data.append([x, y, elev])
    grad_deg = calc_grad_degrees(j=j, i=i, grad=grad)
    grad_degs.append([x, y, grad_deg])

elev = np.array(elev_data)
grad_degs = np.array(grad_degs)
# Generate a color-coded elevation map.

# x = elev[:, 0]
# y = elev[:, 1]
# z = elev[:, 2]

# fig, ax = plt.subplots(figsize=(8, 6))
# sc = ax.scatter(x, y, c=z, cmap="terrain", s=10)
# ax.set_aspect("equal", adjustable="box")
# cbar = fig.colorbar(sc, ax=ax, shrink=0.8)
# cbar.set_label("Elevation (m)")

# ax.set_xlabel("X Distance from Origin (m)")
# ax.set_ylabel("Y Distance from Origin (m)")
# ax.set_title("Elevation (m)")
# plt.tight_layout()
# plt.show()

x, y, z = elev[:, 0], elev[:, 1], elev[:, 2]
degs = grad_degs[:,2]

# Convert Matplotlib 'terrain' colormap to a Plotly colorscale list
cmap = plt.get_cmap("terrain")
terrain_colorscale = [
    [i / 255, mcolors.to_hex(cmap(i / 255))] for i in range(256)
]

fig = px.scatter_3d(
    x=x,
    y=y,
    z=z,
    color=z,
    color_continuous_scale=terrain_colorscale,
    labels={
        "x": "X Distance (m)",
        "y": "Y Distance (m)",
        "z": "Elevation (m)",
        "color": "Elevation (m)"
    },
    title="3D Elevation Point Cloud"
)

# Adjust marker size and enforce 1:1:1 spatial aspect ratio
fig.update_traces(marker=dict(size=3, opacity=0.9))
fig.update_layout(
    scene=dict(aspectmode="data"),
    margin=dict(l=0, r=0, b=0, t=40)
)

# fig.show()

# Generate a map of terrain slope in degrees.
fig = px.scatter_3d(
    x=x,
    y=y,
    z=degs,
    color=degs,
    color_continuous_scale=terrain_colorscale,
    labels={
        "x": "X Distance (m)",
        "y": "Y Distance (m)",
        "z": "Gradient (m)",
        "color": "Gradient (m)"
    },
    title="Gradient Slope"
)

# Adjust marker size and enforce 1:1:1 spatial aspect ratio
fig.update_traces(marker=dict(size=3, opacity=0.9))
fig.update_layout(
    scene=dict(aspectmode="data"),
    margin=dict(l=0, r=0, b=0, t=40)
)

fig.show()

# Determine what percentage of the terrain exceeds a 20° slope.
above_threshold = len(degs[degs >= 20])
pct_above_threshold = above_threshold / len(degs) * 100

print(f'percentage of the terrain exceeds a 20° slope: {pct_above_threshold:.2f}')

apple = 1