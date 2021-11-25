#!/usr/bin/env python
# -*- coding: utf-8 -*-

"""
Module describing the Mesh class.
The main purpose of this class is to read and create relevant mesh properties
"""

import shapefile
from shapely import affinity
from shapely.geometry import Point, shape
import numpy as np
from ctypes import *

from convert_parameters import *

# Authorship information
__author__ = "Ruben Persicot"
__credits__ = ["Antoine Brichot, Benoît Cuilhé, Ruben Persicot"]
__license__ = "Not defined"
__version__ = "1.0"
__maintainer__ = "Ruben Persicot"
__email__ = "antoine.brichot@windmyroof.com"
__status__ = "Production"


def centroid_XY_coordinates():
    """
    Return the coordinates of the study's centroid in the CRS LAMB93
    @return: numpy array
        array containing the x-coordinate and the y-coordinate
    """
    shapes = shapefile.Reader(str(Path(shapefile_path, "centroid_coordinates.shp")))
    features = shapes.shapeRecords()
    for feature in features:
        building = feature.shape.__geo_interface__
        shp_geom = shape(building)
        if shp_geom.type == 'Point':
            return np.array([shp_geom.x, shp_geom.y])
        else:
            return "Error: the shapefile describing the centroid of the domain is invalid"


class Mesh:
    """
    A class used to extract relevant data from a mesh

    ...
    Attributes
    ----------
    name: str
        name of the mesh
    lines:
        lines of the mesh
    properties: list of integers
        properties relative to vertices, edges, triangles, tetrahedra
    geometry: list of integers
        number of vertices, edges, triangles, tetrahedra
    geometry_index: list of integers
        first index of the first vertex, edge, triangle, tetrahedron
    key: str
        MeshGems' key associated to the mesh

    Methods
    -------
    read_lines:
         Read lines of the input mesh file
    get_mesh_properties
        Browse the lines of the mesh file and return mesh properties
    write_key:
        Write mesh key thanks to a compiled c file
    get_key:
        Read mesh key store within key.txt
    triangle_centroid_and_tag:
        Compute the centroid's coordinate of the three vertices stored in triangle array.
        Return the centroid's coordinate and the face tag which is the last element stored in the input.
    representative_centroids:
        Browse the lines of the mesh file
        Keep only one element for each face
        Create an array, each of its lines correspond to the centroid coordinates of the element and the face tag
    tags_dict:
        Return a dictionary, each entry correspond to a face group, each value correspond to tags of the faces belonging
        to these groups
    """

    def __init__(self, name):
        self.name = name
        self.lines = self.read_file()
        self.properties = self.get_mesh_properties()
        self.geometry = self.properties[0]
        self.geometry_index = self.properties[1]
        self.key = self.get_key()

    def read_file(self):
        """
        Read lines of the input mesh file
        """
        with open(str(Path(mesh_tetra_path, self.name)), 'r') as input_mesh_file:
            return input_mesh_file.readlines()

    def get_mesh_properties(self):
        """
        Browse the lines of the mesh file and return mesh properties
        @return: int
            number of vertices, edges, triangles, tetrahedra
            index of the first vertex, edge, triangle, tetrahedra
        """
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

    def write_key(self):
        """
        Write mesh key thanks to a compiled c file
        """
        vertices, edges, triangles, tetrahedra = self.geometry
        so_file = Path(current_path, "sign_mesh.so")
        sign_mesh = CDLL(str(so_file))
        sign_mesh.write_key(self.name, vertices, edges, triangles, tetrahedra)

    def get_key(self):
        """
        Read mesh key store within key.txt
        """
        self.write_key()
        mesh_key = open("key.txt", "r").read()
        return mesh_key

    def triangle_centroid_and_tag(self, triangle_array):
        """
        Compute the centroid's coordinate of the three vertices stored in triangle array.
        Return the centroid's coordinate and the face tag which is the last element stored in the input.
        @param triangle_array: array of integers
        Ex: triangle_array = [[v1, v2, v3, tag]]
        @return: centroid_and_tag : array
        Ex centroid_and_tag = [[x0, y0, z0, tag]]
        """
        vertices = np.zeros((3, 4))
        vertices_start_index = self.geometry_index[0]
        for i, index in enumerate(triangle_array[0, :-1]):
            vertex_line = self.lines[index + vertices_start_index]
            temp_data = [float(elem) for elem in str.split(vertex_line)]
            vertex = np.array([temp_data[:-1]])
            vertices[i, :3] = vertex
        centroid_and_tag = np.sum(vertices, axis=0) / 3
        centroid_and_tag[3] = triangle_array[0][3]  # tag
        return centroid_and_tag

    def representative_centroids(self):
        """
        Browse the lines of the mesh file
        Keep only one element for each face
        Create an array, each of its lines correspond to the centroid coordinates of the element and the face tag
        Ex: centroids_and_tags = [[ x1, y1, z1, tag_face_1],..., [x_n, y_n, z_n, tag_face_n]]
        Return this array
        """
        total_triangles = self.geometry[2]
        triangles_index = self.geometry_index[2]
        first_line = self.lines[triangles_index + 1]
        first_triangle = np.array([[int(elem) for elem in str.split(first_line)]])
        centroids_and_tags = np.array([self.triangle_centroid_and_tag(first_triangle)])
        for line in self.lines[triangles_index + 2 + 1: triangles_index + total_triangles]:
            triangle_temp = np.array([[int(elem) for elem in str.split(line)]])
            if triangle_temp[0, 3] not in centroids_and_tags[:, 3]:
                triangle_temp = np.array([self.triangle_centroid_and_tag(triangle_temp)])
                centroids_and_tags = np.concatenate((centroids_and_tags, triangle_temp))
        return centroids_and_tags

    def tags_dict(self):
        """
        Return a dictionary, each entry correspond to a face group, each value correspond to tags of the faces belonging
        to these groups
        """
        # Actually, to perform mesh refinement around star buildings, "star_tags" is the only entry necessary.
        # Yet, other tags may come handy for further development.
        tags_dictionary = {'IO_tag': '', 'TOP_tag': '', 'star_tags': '', 'ground_tags': '', 'buildings_tags': ''}
        # Create a representative point for each face of the mesh
        centroids_and_tags = self.representative_centroids()
        tags = centroids_and_tags[:, 3]
        # Project the point on the x,y plane i.e set z coordinate to 0
        points = [Point(coordinates) for coordinates in centroids_and_tags[:, :2]]
        # Translate to the origin of the study
        x0 = centroid_XY_coordinates()[0]
        y0 = centroid_XY_coordinates()[1]
        points = [affinity.translate(point, x0, y0) for point in points]
        # TOP TAG
        TOP_index = np.argmax(centroids_and_tags[:, 2])
        TOP_tag = centroids_and_tags[TOP_index, 3]
        tags_dictionary['TOP_tag'] = str(TOP_tag)
        # # IO TAG
        # distances = np.square(centroids_and_tags[:, 0]) + np.square(centroids_and_tags[:, 1])
        # IO_index = np.argmax(distances)
        # IO_tag = centroids_and_tags[IO_index, 3]
        # tags_dictionary['IO_tag'] = str(IO_tag)
        # # GROUND TAG
        # # Tags recovery
        # ground_tag_index = np.where(centroids_and_tags[:, 2] == 0)
        # ground_tag = centroids_and_tags[ground_tag_index, 3]
        # for tag in ground_tag[0]:
        #     tags_dictionary['ground_tags'] += str(int(tag)) + ','
        # tags_dictionary['ground_tags'] = tags_dictionary['ground_tags'][:-1]  # remove comma
        # # NON BUILDING TAGS
        # temp = [int(tag) for tag in ground_tag[0]]
        # non_building_tag = [TOP_tag, IO_tag] + temp
        # # BUILDINGS TAGS
        # for tag in centroids_and_tags[:, 3]:
        #     if tag not in non_building_tag:
        #         tags_dictionary['buildings_tags'] += str(tag) + ","
        # tags_dictionary['buildings_tags'] = tags_dictionary['buildings_tags'][:-1]  # remove comma
        # STAR TAGS
        # Loop: For each 2D polygon representing the base of a building, for each point constructed in the first part
        # of the code, check if the point belongs to the polygon
        shapes = shapefile.Reader(str(Path(shapefile_path, "star_buildings.shp")))
        features = shapes.shapeRecords()
        for feature in features:
            building = feature.shape.__geo_interface__
            shp_geom = shape(building)
            for i, point in enumerate(points):
                if shp_geom.intersects(point):
                    if tags[i] != TOP_tag:
                        tags_dictionary['star_tags'] += str(int(tags[i])) + ","
                        # tags_dictionary.append(tags[i])
        tags_dictionary['star_tags'] = tags_dictionary['star_tags'][:-1]  # remove comma
        return tags_dictionary
