#!/usr/bin/env python
# -*- coding: utf-8 -*-

"""
This script calls the MeshGems suite to convert a tetrahedral mesh into a hexahedral mesh
"""

import subprocess
from mesh_info import Mesh
from convert_parameters import *

# Authorship information
__author__ = "Ruben Persicot"
__credits__ = ["Antoine Brichot, Benoît Cuilhé, Ruben Persicot"]
__license__ = "Not defined"
__version__ = "1.0"
__maintainer__ = "Ruben Persicot"
__email__ = "antoine.brichot@windmyroof.com"
__status__ = "Production"


if __name__ == '__main__':
    for mesh in mesh_tetra_path.iterdir():
        mesh_name = mesh.name
        if mesh_name == study_name + ".mesh":
        # if mesh_name.endswith("mesh"):
            mesh = Mesh(mesh_name)
            key = mesh.get_key()
            subprocess.call(str.split(
                "./mg-hexa.exe" +
                # " --verbose 0"
                " --min_level " + package_parameters["hexa_min_level"]+
                " --in " + str(Path(mesh_tetra_path, mesh_name)) +
                " --out " + str(Path(mesh_hexa_path, mesh_name)) +
                " --local_level_tags " + mesh.tags_dict()['star_tags'] + ":" + package_parameters["hexa_local_levels"] +
                # " --boundary_layers_surface_ids " + mesh.tags_dict()['ground_tags'] +
                # " --boundary_layers_subdomain_direction -1" +
                # " --number_of_boundary_layers 5" +
                # " --height_of_the_first_layer 0.0001" +
                # " --boundary_layers_geometric_progression 1.3" +
                #" --local_level_tags " + mesh.outter_tags_string() + ":0.1" + # Useless
                " --key " + key),
                cwd=current_path)

