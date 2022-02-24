#!/usr/bin/env python
# -*- coding: utf-8 -*-

"""
This module gathers the required parameters to prepare the simulation step.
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
POST_star_coords_path = Path(POST_path, "star_coordinates")
mesh_tetra_path = Path(MESH_path, "mesh_tetra")
mesh_hexa_path = Path(MESH_path, "mesh_hexa")
shapefile_path = Path(MESH_path, "shapefile")
setup_path = Path(WIND_STUDY_path, "SETUP_my_ROOF.xml")
new_cs_prepro_setup_path = Path(DATA_PREPRO_path, "setup.xml")
new_cs_run_setup_path = Path(DATA_RUN_path, "setup.xml")

# Collect parameters
# Global parameters
tree = ET.parse(str(setup_path))
root = tree.getroot()
name = root.attrib["name"]
computation_mode = root.attrib["computation_mode"]

# Parameters for the prepare package
package_prepare = root.find('prepare')
package_prepare_parameters = package_prepare.find('parameters').attrib
# Time step
init_time_step = package_prepare_parameters["init_time_step"]
# Number of iterations
iter_num = package_prepare_parameters["iter_num"]
# Max CFL Number
max_CFL = package_prepare_parameters["max_CFL"]
# Directions
directions = package_prepare_parameters["directions"]
sets_of_directions = directions.split(";")
sets_of_directions = [string.split(",") for string in sets_of_directions]


# Management of the indentation
def indent(elem, level=0):
    """
    Indent the file study_manager_config.xml
    Reference: https://stackoverflow.com/questions/749796/pretty-printing-xml-in-python
    """
    i = "\n" + level * "  "
    if len(elem):
        if not elem.text or not elem.text.strip():
            elem.text = i + "  "
        if not elem.tail or not elem.tail.strip():
            elem.tail = i
        for elem in elem:
            indent(elem, level + 1)
        if not elem.tail or not elem.tail.strip():
            elem.tail = i
    else:
        if level and (not elem.tail or not elem.tail.strip()):
            elem.tail = i
