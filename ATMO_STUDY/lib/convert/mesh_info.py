"""
WIND my ROOF
Authors: Ruben Persicot
Date : 07/2021

The aim of this Python script is to automate the conversion of a tetrahedral mesh into a hexahedral mesh using Meshgems
documentation.
"""

# Useful modules
import numpy as np
from ctypes import *
from pathlib import Path

# Paths
convert_path = Path.cwd()
resources_path = Path(Path(convert_path).parents[1], "MESH")
mesh_tetra_path = Path(resources_path, "mesh_tetra")
mesh_hexa_path = Path(resources_path, "mesh_hexa")


class Mesh:
    def __init__(self, name):
        self.name = name
        self.properties = self.get_mesh_properties()
        self.geometry = self.properties[0]
        self.geometry_index = self.properties[1]
        self.triangles_tags = self.properties[2]
        self.key = self.get_key()

    # Recovery of mesh properties
    def get_mesh_properties(self):
        with open(str(Path(mesh_tetra_path, self.name)), 'r') as input_mesh_file:
            lines = input_mesh_file.readlines()
        # Mesh geometry recovery
        vertices_index = 5
        vertices = int(lines[vertices_index])
        edges_index = vertices_index + vertices + 3
        edges = int(lines[edges_index])
        triangles_index = edges_index + edges + 3
        triangles = int(lines[triangles_index])
        tetrahedra_index = triangles_index + triangles + 3
        tetrahedra = int(lines[tetrahedra_index])
        # Triangles tags_recovery
        triangles_tags = []
        for k in range(2, triangles):
            tag = int(str.split(lines[triangles_index + k])[3])
            if tag not in triangles_tags:
                triangles_tags.append(tag)

        return [[vertices, edges, triangles, tetrahedra],
                [vertices_index, edges_index, triangles_index, tetrahedra_index],
                triangles_tags]

    def write_key(self):
        vertices, edges, triangles, tetrahedra = self.geometry
        so_file = Path(convert_path, "sign_mesh.so")
        # so_file = CONVERT_HEXA_PATH + "/sign_mesh.so"
        sign_mesh = CDLL(str(so_file))
        sign_mesh.write_key(self.name, vertices, edges, triangles, tetrahedra)

    def get_key(self):
        self.write_key()
        mesh_key = open("key.txt", "r").read()
        return mesh_key

    def buildings_tags_string(self):
        face_tags = ""
        for tag in self.triangles_tags[:-3]:
            face_tags += str(tag) + ","
        return face_tags[:-1]

    def outter_tags_string(self):
        outter_tags = ""
        for tag in self.triangles_tags[-3:]:
            outter_tags += str(tag) + ","
        return outter_tags[:-1]



