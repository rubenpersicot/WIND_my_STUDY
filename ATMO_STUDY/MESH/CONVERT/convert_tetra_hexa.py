"""
WIND my ROOF
Authors: Ruben Persicot
Date : 07/2021

The aim of this Python script is to automate the conversion of a tetrahedral mesh into a hexahedral mesh using Meshgems
documentation.
"""

# Useful modules
import argparse
import os
from os import listdir
import subprocess
from ctypes import *

# Paths
CONVERT_HEXA_PATH = os.getcwd()  # Current working directory
MESH_PATH = os.path.dirname(CONVERT_HEXA_PATH)  # Parent directory
MESH_TETRA_PATH = MESH_PATH + "/MESH_TETRA"  # Input mesh directory
MESH_HEXA_PATH = MESH_PATH + "/MESH_HEXA"  # Output mesh directory


# Recovery of mesh properties
def get_mesh_properties(name):
    """
    Get mesh properties from the mesh file

    :param name: name of the mesh file without ".mesh"
    :return: number of Vertices, Edges, Triangles and Tetrahedra in the input mesh
    """
    vertices, edges, triangles, tetrahedra = 0, 0, 0, 0
    print(MESH_TETRA_PATH + "/" + name)
    with open(MESH_TETRA_PATH + "/" + name, 'r') as input_mesh_file:
        lines = input_mesh_file.readlines()
        for i in range(len(lines)):
            if lines[i] == "Vertices" + "\n":
                vertices = int(lines[i + 1])
            if lines[i] == "Edges" + "\n":
                edges = int(lines[i + 1])
            if lines[i] == "Triangles" + "\n":
                triangles = int(lines[i + 1])
            if lines[i] == "Tetrahedra" + "\n":
                tetrahedra = int(lines[i + 1])
    return vertices, edges, triangles, tetrahedra


def write_key(name, vertices: int, edges: int, triangles: int, tetrahedra: int):
    """
    Write the Meshgems key associated to the input mesh

    :param name: name of the input mesh without .mesh
    :param vertices: int, number of vertices in the input mesh
    :param edges: int, number of edges in the input mesh
    :param triangles: int, number of triangles in the input mesh
    :param tetrahedra: int, number of tetrahedra in the input mesh
    """
    so_file = CONVERT_HEXA_PATH + "/sign_mesh.so"
    sign_mesh = CDLL(so_file)
    sign_mesh.write_key(name, vertices, edges, triangles, tetrahedra)


def get_key():
    """
    Read the Meshgems key

    :return: return the Meshgems key
    """
    mesh_key = open("key.txt", "r").read()
    return mesh_key


def process_cmd_line():
    """
    Specify arguments that can be passed when running convert.py

    1. Open a Linux Terminal
    2. Reach the directory
    which contains the file convert.py
    3. Launch the Python script with the following command: 'python3 convert.py -m name_of_the_input_mesh &'
    where name_of_the_input_mesh is the name of the input mesh without the '.mesh' extension
    (ex: 'python3 convert.py -m Mesh_1 &')

    :return: arguments meant to be passed to the function main
    """
    parser = argparse.ArgumentParser(prog='python convert.py',
                                     usage="%(prog)s  [options]")

    parser.add_argument("-m", "--mesh", dest="input_mesh_name", type=str,
                        help="name of the input mesh")

    args, unknown = parser.parse_known_args()

    return args


# Automation for all meshes in MESH_TETRA
if __name__ == '__main__':
    input_meshes = listdir(MESH_TETRA_PATH,)
    for mesh_name in input_meshes:
        if mesh_name.endswith(".mesh"):
            vertices, edges, triangles, tetrahedra = get_mesh_properties(mesh_name)
            write_key(mesh_name, vertices, edges, triangles, tetrahedra)
            key = get_key()
            subprocess.call(str.split(
                "./mg-hexa.exe --in " + MESH_TETRA_PATH + "/" + mesh_name + " --out " + MESH_HEXA_PATH + "/" + mesh_name + " --key " + key),
                cwd=CONVERT_HEXA_PATH)

