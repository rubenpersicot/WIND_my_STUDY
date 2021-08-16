#!/usr/bin/env python
# -*- coding: utf-8 -*-

"""
Add description
"""


import argparse
import subprocess
from pathlib import Path
from mesh_info import Mesh

# Authorship information
__author__ = "Ruben Persicot"
__credits__ = ["Antoine Brichot, Benoît Cuilhé, Ruben Persicot"]
__license__ = "Not defined"
__version__ = "1.0"
__maintainer__ = "Ruben Persicot"
__email__ = "antoine.brichot@windmyroof.com"
__status__ = "Production"

# Paths
convert_path = Path.cwd()
resources_path = Path(Path(convert_path).parents[1], "MESH")
mesh_tetra_path = Path(resources_path, "mesh_tetra")
mesh_hexa_path = Path(resources_path, "mesh_hexa")

#https://docs.salome-platform.org/7/gui/KERNEL/SALOME_Application.html

if __name__ == '__main__':
    for mesh in mesh_tetra_path.iterdir():
        mesh_name = mesh.name
        if mesh_name.endswith(".mesh"):
            mesh = Mesh(mesh_name)
            key = mesh.get_key()
            subprocess.call(str.split(
                "./mg-hexa.exe" +
                " --min_level 1" +
                " --in " + str(Path(mesh_tetra_path, mesh_name)) +
                " --out " + str(Path(mesh_hexa_path, mesh_name)) +
                " --local_level_tags " + mesh.buildings_tags_string() + ":10" +
                #" --local_level_tags " + mesh.outter_tags_string() + ":0.1" + # Useless
                " --key " + key),
                cwd=convert_path)


# def process_cmd_line():
#     """
#     Specify arguments that can be passed when running convert.py
#
#     1. Open a Linux Terminal
#     2. Reach the directory
#     which contains the file convert.py
#     3. Launch the Python script with the following command: 'python3 convert.py -m name_of_the_input_mesh &'
#     where name_of_the_input_mesh is the name of the input mesh without the '.mesh' extension
#     (ex: 'python3 convert.py -m Mesh_1 &')
#
#     :return: arguments meant to be passed to the function main
#     """
#     parser = argparse.ArgumentParser(prog='python convert.py',
#                                      usage="%(prog)s  [options]")
#
#     parser.add_argument("-m", "--mesh", dest="input_mesh_name", type=str,
#                         help="name of the input mesh")
#
#     args, unknown = parser.parse_known_args()
#
#     return args



