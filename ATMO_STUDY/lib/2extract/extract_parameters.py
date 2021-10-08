#!/usr/bin/env python
# -*- coding: utf-8 -*-

"""
This module gathers the required parameters to perform extraction.
"""

# Authorship information
__author__ = "Ruben Persicot"
__credits__ = ["Antoine Brichot, Benoît Cuilhé, Ruben Persicot"]
__license__ = "Not defined"
__version__ = "1.0"
__maintainer__ = "Ruben Persicot"
__email__ = "antoine.brichot@windmyroof.com"
__status__ = "Production"

import numpy as np
from pathlib import Path
import xml.etree.ElementTree as ET

# Paths
# Working directories
current_path = Path.cwd()
ATMO_STUDY_path = Path(current_path).parents[1]
WIND_STUDY_path = Path(current_path).parents[2]
MESH_path = Path(ATMO_STUDY_path, "MESH")
# Setup path
setup_path = Path(WIND_STUDY_path, "WIND_my_SETUP.xml")
# QGIS input : topographic data
path_data_topo = Path(MESH_path, "topography/topo93")
# QGIS output : shapefile files
path_qgis_output = Path(MESH_path, "shapefile")
# QGIS installation
qgis_prefix_path = "/usr"
qgis_plugins_path = qgis_prefix_path + "/share/qgis/python/plugins/"

# Recovery of the parameters for the extract package
tree = ET.parse(str(setup_path))
root = tree.getroot()
package = root.find('extract')
package_parameters = package.find('parameters').attrib

# Name and coordinates of buildings (latitude then longitude)
coordinates = package_parameters["coordinates"]
number_of_star_buildings = len(coordinates.split(";"))
buildings_coordinates = np.ones((number_of_star_buildings, 2))
for i, coord in enumerate(coordinates.split(";")):
    buildings_coordinates[i, 0] = float(coord.split(",")[0])
    buildings_coordinates[i, 1] = float(coord.split(",")[1])

# Extra buffer length
extra_buffer_length = float(package_parameters["extra_buffer_length"])

# Choice of topographical data to model
buildings_bool = True
water_bool = True
watercourse_bool = False
vegetation_bool = True
