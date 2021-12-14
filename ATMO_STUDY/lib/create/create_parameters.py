#!/usr/bin/env python
# -*- coding: utf-8 -*-

"""
This module gathers the required parameters to perform the creation step.
During this part of the process, the software first creates a 3D District from the data extracted thanks to the extract
package. Then, it creates a tetraedral mesh on the geometry.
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
# from pyproj import Proj
# p = Proj(proj='utm',zone=10,ellps='WGS84', preserve_units=False)

# Paths
# Working directories
current_path = Path.cwd()
ATMO_STUDY_path = Path(current_path).parents[1]
WIND_STUDY_path = Path(current_path).parents[2]
MESH_path = Path(ATMO_STUDY_path, "MESH")
mesh_tetra_path = Path(MESH_path, "mesh_tetra")
geometry_path = Path(MESH_path, "geometry")
shapefile_path = Path(MESH_path, "shapefile")
# shapefile_path = Path(MESH_path, "hamburg_shapefile")  #Hamburg
setup_path = Path(WIND_STUDY_path, "SETUP_my_ROOF.xml")

# Collect parameters
# Global parameters
tree = ET.parse(str(setup_path))
root = tree.getroot()
study_name = root.attrib["name"]
computation_mode = root.attrib["computation_mode"]

# Parameters for the create package
tree = ET.parse(str(setup_path))
root = tree.getroot()
# Study name (usually the name of the client or the building)
name = root.attrib["name"]
package = root.find('create')
package_parameters = package.find('parameters').attrib
# Minimum height, buildings whom height is under that threshold are not extracted.
min_height = float(package_parameters["min_height"])
# Tetra_min_size
tetra_min_size = 1
# tetra_min_size = float(package_parameters["tetra_min_size"])  #Can be set with SETUP_my_ROOF.xml
# Tetra_fineness
tetra_fineness = 10
# tetra_fineness = int(package_parameters["tetra_fineness"]) #Can be set with SETUP_my_ROOF.xml
