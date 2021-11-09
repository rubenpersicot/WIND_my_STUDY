#!/usr/bin/env python
# -*- coding: utf-8 -*-

"""
This module gathers the required parameters to perform the simulation step.
"""

# Authorship information
__author__ = "Ruben Persicot"
__credits__ = ["Antoine Brichot, Benoît Cuilhé, Ruben Persicot"]
__license__ = "Not defined"
__version__ = "1.0"
__maintainer__ = "Ruben Persicot"
__email__ = "antoine.brichot@windmyroof.com"
__status__ = "Production"

from datetime import datetime
from pathlib import Path
import xml.etree.ElementTree as ET

# Paths
# Working directories
current_path = Path.cwd()
ATMO_STUDY_path = Path(current_path).parents[1]
DATA_PREPRO_path = Path(ATMO_STUDY_path, "CASE_PREPRO", "DATA")
DATA_RUN_path = Path(ATMO_STUDY_path, "CASE_RUN", "DATA")
cs_setup_path = Path(current_path, "setup.xml")

WIND_STUDY_path = Path(current_path).parents[2]
MESH_path = Path(ATMO_STUDY_path, "MESH")
POST_path = Path(ATMO_STUDY_path, "POST")
POST_boxes_path = Path(POST_path, "boxes")
mesh_tetra_path = Path(MESH_path, "mesh_tetra")
mesh_hexa_path = Path(MESH_path, "mesh_hexa")
geometry_path = Path(MESH_path, "geometry")
shapefile_path = Path(MESH_path, "shapefile")
setup_path = Path(WIND_STUDY_path, "WIND_my_SETUP.xml")
new_cs_prepro_setup_path = Path(DATA_PREPRO_path, "setup.xml")
new_cs_run_setup_path = Path(DATA_RUN_path, "setup.xml")

# Collect parameters
# Global parameters
tree = ET.parse(str(setup_path))
root = tree.getroot()
name = root.attrib["name"]
computation_mode = root.attrib["computation_mode"]

# Parameters for the simulate package
package_simulate = root.find('simulate')
package_simulate_parameters = package_simulate.find('parameters').attrib
# Reference velocity
u_ref = package_simulate_parameters["u_ref"]
# Time step
init_time_step = package_simulate_parameters["init_time_step"]
# Number of iterations
iter_num = package_simulate_parameters["iter_num"]
# Max CFL Number
max_CFL = package_simulate_parameters["max_CFL"]

