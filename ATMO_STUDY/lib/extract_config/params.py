import numpy as np
from pathlib import Path

# Authorship information
__author__ = "Ruben Persicot"
__credits__ = ["Antoine Brichot, Benoît Cuilhé, Ruben Persicot"]
__license__ = "Not defined"
__version__ = "1.0"
__maintainer__ = "Ruben Persicot"
__email__ = "antoine.brichot@windmyroof.com"
__status__ = "Production"

# Paths
# Working directories
extract_path = Path.cwd()
ATMO_STUDY_path = Path(extract_path).parents[1]
MESH_path = Path(ATMO_STUDY_path, "MESH")
# QGIS input : topographic data
path_data_topo = Path(MESH_path, "topography/topo93")
# QGIS output : shapefile files
path_qgis_output = Path(MESH_path, "shapefile")
# QGIS installation
qgis_prefix_path = "/usr"
qgis_plugins_path = qgis_prefix_path + "/share/qgis/python/plugins/"

#   Name and coordinates of buildings (latitude then longitude)
buildings_coordinates = np.array([[48.666966590114605, 2.372655608735163], [48.66697825679851, 2.3716965113310975]])
# Study radius in meters
extra_length = 50

# Choice of layers
buildings_bool = True
water_bool = True
watercourse_bool = False
vegetation_bool = True