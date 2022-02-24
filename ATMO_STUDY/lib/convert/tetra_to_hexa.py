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


def tetra_to_hexa_standard():
    for mesh in mesh_tetra_path.iterdir():
        mesh_name = mesh.name
        if mesh_name == study_name + ".mesh":
            mesh = Mesh(mesh_name)
            key = mesh.get_key()
            tags = mesh.tags_dict()
            subprocess.call(str.split(
                "./mg-hexa.exe" +
                " --verbose 3" +
                " --min_size " + package_parameters["min_size"] +
                " --max_size " + package_parameters["max_size"] + #"r" +
                " --in " + str(Path(mesh_tetra_path, mesh_name)) +
                " --out " + str(Path(mesh_hexa_path, mesh_name)) +
                #" --local_level_tags " + tags['star_tags'] + ":" + package_parameters["hexa_local_levels"] +
                " --max_number_of_threads 28" +
                " --key " + key),
                cwd=current_path)


if __name__ == '__main__':
    if computation_mode == "standard":
        tetra_to_hexa_standard()
