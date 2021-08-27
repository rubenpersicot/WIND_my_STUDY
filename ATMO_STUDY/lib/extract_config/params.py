#!/usr/bin/env python
# -*- coding: utf-8 -*-

"""
Module containing the user parameters
"""

import sys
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
# coordinates = [['sdel', 48.664546,  2.366903],
#                  ['da salva', 48.663303,  2.364705],
#                  ['jsp', 48.662325,  2.371123],
#                  ['La roseraie', 48.671403, 2.379829]]
coordinates = [['test_holes', 48.666947358639796, 2.3726803986609784]]
# Study radius in meters
study_radius = 300

# Choice of layers
buildings_bool = True
water_bool = True
watercourse_bool = False
vegetation_bool = True
