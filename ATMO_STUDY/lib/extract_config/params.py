#!/usr/bin/env python
# -*- coding: utf-8 -*-

"""
Add description
"""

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
# Input
topography_path = Path(MESH_path, "topography")
# Output
shapefile_path = Path(MESH_path, "shapefile")
# QGIS installation

# Name and coordinates of buildings (latitude then longitude)
#coordonnees = [ ['sdel', 48.664546,  2.366903],
                # ['da salva', 48.663303,  2.364705],
                # ['jsp', 48.662325,  2.371123],
                # ['La roseraie', 48.671403, 2.379829] ]
coordonnees = [ ['mairiegrangesleroi', 48.502000,  2.019178] ]

rayon_etude = 450 # metres

# Choix des couches
bats_bool = True
eau_bool = True
cours_d_eau_bool = False
vege_bool = True

# Paths
path_data_topo = 'C:/Users/benoi/Documents/WMR/tests/donnees_topo'
path_qgis_output = 'C:/Users/benoi/Documents/WMR/tests/qgis_output'

# QGIS installation
qgis_plugins_path = 'C:/Program Files/QGIS 3.14/apps/qgis/python/plugins'
qgis_prefix_path = 'C:/Program Files/QGIS 3.14/apps/qgis'