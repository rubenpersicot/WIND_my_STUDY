#!/usr/bin/env python
# -*- coding: utf-8 -*-

"""
This module gathers the required parameters to perform extraction.
This first part of the algorithm is meant to extract buildings data from a database.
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
setup_path = Path(WIND_STUDY_path, "SETUP_my_ROOF.xml")
# QGIS input : topographic data
path_database = Path(MESH_path, "BDTOPO")
path_temp_database = Path(path_database, "temp_database")
path_rugosity = Path(MESH_path, "rugosity")
# QGIS output : shapefile files
path_qgis_output = Path(MESH_path, "shapefile")
path_data_run = Path(ATMO_STUDY_path, "CASE_RUN/DATA")
# QGIS installation
qgis_prefix_path = "/usr"
qgis_plugins_path = qgis_prefix_path + "/share/qgis/python/plugins/"


# Collect parameters
# Global parameters
tree = ET.parse(str(setup_path))
root = tree.getroot()

# Extract parameters
package = root.find('extract')
package_parameters = package.find('parameters').attrib

# Departement
departement = package_parameters["departement"]
if len(departement) == 1:
    archive_path = Path(path_database, "BDTOPO_3-0_TOUSTHEMES_SHP_LAMB93_D00" + departement + "_2021-03-15.7z")
    path_data_topo = Path(path_temp_database,
                          "BDTOPO_3-0_TOUSTHEMES_SHP_LAMB93_D00" +
                          departement +
                          "_2021-03-15/BDTOPO/1_DONNEES_LIVRAISON_2021-03-00272/BDT_3-0_SHP_LAMB93_D00" + departement + "-ED2021-03-15")

else:
    archive_path = Path(path_database, "BDTOPO_3-0_TOUSTHEMES_SHP_LAMB93_D0" + departement + "_2021-03-15.7z")
    path_data_topo = Path(path_temp_database,
                          "BDTOPO_3-0_TOUSTHEMES_SHP_LAMB93_D0" +
                          departement +
                          "_2021-03-15/BDTOPO/1_DONNEES_LIVRAISON_2021-03-00272/BDT_3-0_SHP_LAMB93_D0" + departement +"-ED2021-03-15")

# Name and coordinates of buildings (latitude then longitude)
coordinates = package_parameters["coordinates"]
number_of_star_buildings = len(coordinates.split(";"))
buildings_coordinates = np.ones((number_of_star_buildings, 2))
for i, coord in enumerate(coordinates.split(";")):
    buildings_coordinates[i, 0] = float(coord.split(",")[0])
    buildings_coordinates[i, 1] = float(coord.split(",")[1])

# Extra buffer length
# Note:
# - if there is only one studied building (also called star building), extra_buffer_length represents the
# radius of the circle within which buildings are extracted.
# - if there are several star buildings, the centroid of theses buildings is first computed.
# Then a buffer containing all star buildings is created.
# Eventually, extra_buffer_length is added to the radius of the buffer.
extra_buffer_length = float(package_parameters["extra_buffer_length"])

# Choice of topographical data to model
# These boolean are not used in the software but may be in future versions.
# Currently, only building data is extracted from the database.
buildings_bool = True
water_bool = True
watercourse_bool = False
vegetation_bool = True

