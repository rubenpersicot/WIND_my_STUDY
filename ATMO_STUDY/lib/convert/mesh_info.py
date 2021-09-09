#!/usr/bin/env python
# -*- coding: utf-8 -*-

"""
Add description
"""
import struct
import shapefile
from shapely.geometry import Point, shape
import numpy as np
from collections import Counter
from ctypes import *
from pathlib import Path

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
shapefile_path = Path(resources_path, "shapefile")
mesh_tetra_path = Path(resources_path, "mesh_tetra")
mesh_hexa_path = Path(resources_path, "mesh_hexa")


class Mesh:
    def __init__(self, name):
        self.name = name
        self.lines = self._read_file()
        self.properties = self._get_mesh_properties()
        self.geometry = self.properties[0]
        self.geometry_index = self.properties[1]
        self.list_of_tags = self.get_list_of_tags()
        self.key = self.get_key()

    def _read_file(self):
        with open(str(Path(mesh_tetra_path, self.name)), 'r') as input_mesh_file:
            return input_mesh_file.readlines()

    # Recovery of mesh properties
    def _get_mesh_properties(self):
        # Mesh geometry recovery
        vertices_index = 5
        vertices = int(self.lines[vertices_index])
        edges_index = vertices_index + vertices + 3
        edges = int(self.lines[edges_index])
        triangles_index = edges_index + edges + 3
        triangles = int(self.lines[triangles_index])
        tetrahedra_index = triangles_index + triangles + 3
        tetrahedra = int(self.lines[tetrahedra_index])

        return [[vertices, edges, triangles, tetrahedra],
                [vertices_index, edges_index, triangles_index, tetrahedra_index]]

    def get_list_of_tags(self):
        total_triangles = self.geometry[2]
        triangles_index = self.geometry_index[2]
        triangles_tags = [int(str.split(line)[3]) for line in
                          self.lines[triangles_index + 2:triangles_index + total_triangles]]
        triangles_dict = Counter(triangles_tags)
        sorted_dict = dict(sorted(triangles_dict.items(), key=lambda item: item[1]))
        return list(sorted_dict.keys())

    def write_key(self):
        vertices, edges, triangles, tetrahedra = self.geometry
        so_file = Path(convert_path, "sign_mesh.so")
        sign_mesh = CDLL(str(so_file))
        sign_mesh.write_key(self.name, vertices, edges, triangles, tetrahedra)

    def get_key(self):
        self.write_key()
        mesh_key = open("key.txt", "r").read()
        return mesh_key

    def buildings_tags_string(self):
        face_tags = ""
        for tag in self.get_list_of_tags()[:-3]:
            face_tags += str(tag) + ","
        return face_tags[:-1]

    def outter_tags_string(self):
        outter_tags = ""
        for tag in self.get_list_of_tags()[-3:]:
            outter_tags += str(tag) + ","
        return outter_tags[:-1]

    def triangle_centroid_and_tag(self, triangle_array):
        vertices = np.zeros((3, 4))
        vertices_start_index = self.geometry_index[0]
        for i, index in enumerate(triangle_array[0, :-1]):
            vertex_line = self.lines[index + vertices_start_index]
            temp_data = [float(elem) for elem in str.split(vertex_line)]
            vertex = np.array([temp_data[:-1]])
            vertices[i, :3] = vertex
        centroid_and_tag = np.sum(vertices, axis=0) / 3
        centroid_and_tag[3] = triangle_array[0][3] #tag
        return centroid_and_tag

    def representative_triangles(self):
        total_triangles = self.geometry[2]
        triangles_index = self.geometry_index[2]
        first_line = self.lines[triangles_index + 1]
        first_triangle = np.array([[int(elem) for elem in str.split(first_line)]])
        centroids_and_tags = np.array([self.triangle_centroid_and_tag(first_triangle)])
        print(centroids_and_tags[:, 3])
        for line in self.lines[triangles_index + 2 + 1: triangles_index + total_triangles]:
            triangle_temp = np.array([[int(elem) for elem in str.split(line)]])
            if triangle_temp[0, 3] not in centroids_and_tags[:, 3]:
                triangle_temp = np.array([self.triangle_centroid_and_tag(triangle_temp)])
                centroids_and_tags = np.concatenate((centroids_and_tags, triangle_temp))
        return centroids_and_tags

    def read_shapefile(self):
        star_tags = []
        centroids_and_tags = self.representative_triangles()
        tags = centroids_and_tags[:,3]
        points = [Point(coordinates) for coordinates in centroids_and_tags[:, :3]]
        shapes = shapefile.Reader(str(Path(shapefile_path, "star_buildings.shp")))
        features = shapes.shapeRecords()
        for feature in features:
            building = feature.shape.__geo_interface__
            shp_geom = shape(building)
            for i, point in enumerate(points):
                if shp_geom.contains(point):
                    star_tags.append(tags[i])
        return star_tags



test_mesh = Mesh("configuration_4_n3.mesh")
test_mesh.read_shapefile()
# test_arr = np.array([[3, 4, 1, 292]])
# test_mesh.representative_triangles()
# print(len(test_mesh.get_list_of_tags()))
# class Mesh:
#     def __init__(self, name):
#         self.name = name
#         self.properties = self.get_mesh_properties()
#         self.geometry = self.properties[0]
#         self.geometry_index = self.properties[1]
#         self.triangles_tags = self.properties[2]
#         self.key = self.get_key()
#
#     # Recovery of mesh properties
#     def get_mesh_properties(self):
#         with open(str(Path(mesh_tetra_path, self.name)), 'r') as input_mesh_file:
#             lines = input_mesh_file.readlines()
#         # Mesh geometry recovery
#         vertices_index = 5
#         vertices = int(lines[vertices_index])
#         edges_index = vertices_index + vertices + 3
#         edges = int(lines[edges_index])
#         triangles_index = edges_index + edges + 3
#         triangles = int(lines[triangles_index])
#         tetrahedra_index = triangles_index + triangles + 3
#         tetrahedra = int(lines[tetrahedra_index])
#         # Triangles tags_recovery
#         triangles_tags = []
#         for k in range(2, triangles):
#             tag = int(str.split(lines[triangles_index + k])[3])
#             if tag not in triangles_tags:
#                 triangles_tags.append(tag)
#
#         return [[vertices, edges, triangles, tetrahedra],
#                 [vertices_index, edges_index, triangles_index, tetrahedra_index],
#                 triangles_tags]
#
#     def write_key(self):
#         vertices, edges, triangles, tetrahedra = self.geometry
#         so_file = Path(convert_path, "sign_mesh.so")
#         # so_file = CONVERT_HEXA_PATH + "/sign_mesh.so"
#         sign_mesh = CDLL(str(so_file))
#         sign_mesh.write_key(self.name, vertices, edges, triangles, tetrahedra)
#
#     def get_key(self):
#         self.write_key()
#         mesh_key = open("key.txt", "r").read()
#         return mesh_key
#
#     def buildings_tags_string(self):
#         face_tags = ""
#         for tag in self.triangles_tags[:-3]:
#             face_tags += str(tag) + ","
#         return face_tags[:2]
#
#     def outter_tags_string(self):
#         outter_tags = ""
#         for tag in self.triangles_tags[-3:]:
#             outter_tags += str(tag) + ","
#         return outter_tags[:-1]
