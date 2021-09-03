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
#coordinates = [['bat_1', 48.662561625044084, 2.3802038150578766], ["bat2", 48.66272526264968, 2.381504698017436]]
coordinates = [['1', 48.66738379285402, 2.3734670175925836]]
# Study radius in meters
study_radius = 100

# Choice of layers
buildings_bool = True
water_bool = True
watercourse_bool = False
vegetation_bool = True
