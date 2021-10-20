#!/usr/bin/env python
# -*- coding: utf-8 -*-

"""
This module gathers the required parameters to perform the creation step.
"""

# Authorship information
__author__ = "Ruben Persicot"
__credits__ = ["Antoine Brichot, Benoît Cuilhé, Ruben Persicot"]
__license__ = "Not defined"
__version__ = "1.0"
__maintainer__ = "Ruben Persicot"
__email__ = "antoine.brichot@windmyroof.com"
__status__ = "Production"

from pathlib import Path
import xml.etree.ElementTree as ET

# Paths
# Working directories
current_path = Path.cwd()
ATMO_STUDY_path = Path(current_path).parents[1]
WIND_STUDY_path = Path(current_path).parents[2]
MESH_path = Path(ATMO_STUDY_path, "MESH")
mesh_tetra_path = Path(MESH_path, "mesh_tetra")
geometry_path = Path(MESH_path, "geometry")
shapefile_path = Path(MESH_path, "shapefile")
setup_path = Path(WIND_STUDY_path, "WIND_my_SETUP.xml")

# Recovery of global parameters
tree = ET.parse(str(setup_path))
root = tree.getroot()
study_name = root.attrib["name"]
computation_mode = root.attrib["computation_mode"]

# Recovery of the parameters for the extract package
tree = ET.parse(str(setup_path))
root = tree.getroot()
name = root.attrib["name"]
package = root.find('create')
package_parameters = package.find('parameters').attrib
# Minimum height, buildings whom height is under that threshold are not extracted.
min_height = float(package_parameters["min_height"])
# Walls_trick_ratio
walls_trick_ratio = float(package_parameters["walls_trick_ratio"])
# Tetra_min_size
tetra_min_size = float(package_parameters["tetra_min_size"])
# Tetra_fineness
tetra_fineness = int(package_parameters["tetra_fineness"])

# Recovery of the parameters for the simulate package
package_simulate = root.find('simulate')
package_simulate_parameters = package_simulate.find('parameters').attrib
# Number of iterations
iter_num = package_simulate_parameters["iter_num"]
# Time step
time_step = package_simulate_parameters["time_step"]
# Reference velocity
u_ref = package_simulate_parameters["u_ref"]


