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
DATA_path = Path(ATMO_STUDY_path, "CASE_CONFIG", "DATA")
cs_setup_path = Path(current_path, "setup.xml")

WIND_STUDY_path = Path(current_path).parents[2]
MESH_path = Path(ATMO_STUDY_path, "MESH")
POST_path = Path(ATMO_STUDY_path, "POST")
mesh_tetra_path = Path(MESH_path, "mesh_tetra")
mesh_hexa_path = Path(MESH_path, "mesh_hexa")
geometry_path = Path(MESH_path, "geometry")
shapefile_path = Path(MESH_path, "shapefile")
setup_path = Path(WIND_STUDY_path, "WIND_my_SETUP.xml")
new_cs_setup_path = Path(DATA_path, "setup.xml")

# Recovery of the parameters for the global package
tree = ET.parse(str(setup_path))
root = tree.getroot()
name = root.attrib["name"]
computation_mode = root.attrib["computation_mode"]

# Recovery of the parameters for the simulate package
package_simulate = root.find('simulate')
package_simulate_parameters = package_simulate.find('parameters').attrib
# Number of iterations
iter_num = package_simulate_parameters["iter_num"]
# Time step
time_step = package_simulate_parameters["time_step"]
# Reference velocity
u_ref = package_simulate_parameters["u_ref"]
# Probes activation
probes_activation = package_simulate_parameters["probes_activation"]
