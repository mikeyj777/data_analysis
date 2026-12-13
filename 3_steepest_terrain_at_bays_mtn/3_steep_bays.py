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

sys.path.append(os.path.dirname(os.path.dirname((os.path.abspath(__file__)))))

import pwds_and_keys as pwds

api_key = pwds.OPEN_TOPO_KEY

print(api_key)