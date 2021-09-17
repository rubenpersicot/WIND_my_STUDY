#!/usr/bin/env python
# -*- coding: utf-8 -*-

"""
Module describing the Mesh class.
The main purpose of this class is to read and create relevant  mesh properties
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
    def __init__(self, name):
        self.name = name
        self.lines = self._read_file()
        self.properties = self._get_mesh_properties()
        self.geometry = self.properties[0]
        self.geometry_index = self.properties[1]
        self.key = self.get_key()

    def _read_file(self):
        """
        Read lines of the input mesh file
        """
        with open(str(Path(mesh_tetra_path, self.name)), 'r') as input_mesh_file:
            return input_mesh_file.readlines()

    def _get_mesh_properties(self):
        """
        Browse the lines of the mesh file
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
        Write mesh key
        """
        vertices, edges, triangles, tetrahedra = self.geometry
        so_file = Path(current_path, "sign_mesh.so")
        sign_mesh = CDLL(str(so_file))
        sign_mesh.write_key(self.name, vertices, edges, triangles, tetrahedra)

    def get_key(self):
        """
        Read mesh key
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

    # Useless
    # def polygon_and_tag(self, triangle_array):
    #     points_array = []
    #     vertices_start_index = self.geometry_index[0]
    #     for index in triangle_array[0, :-1]:
    #         vertex_line = self.lines[int(index) + vertices_start_index]
    #         temp_data = [float(elem) for elem in str.split(vertex_line)]
    #         vertex = np.array([temp_data[:-1]])
    #         # points_array.append(Point(vertex[0]))
    #         points_array.append(vertex[0])
    #     u = points_array[0] - points_array[1]
    #     v = points_array[1] - points_array[2]
    #     normal = np.cross(u, v)
    #     return [normal, triangle_array[0][3]]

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
        Return a string containing the tags of star faces
        """
        tags_dictionary = {'star_tags': '', 'ground_tags': ''}
        # Create a representative point for each face of the mesh
        centroids_and_tags = self.representative_centroids()
        tags = centroids_and_tags[:, 3]
        # Project the point on the x,y plane i.e set z coordinate to 0
        points = [Point(coordinates) for coordinates in centroids_and_tags[:, :2]]
        # Translate to the origin of the study
        x0 = centroid_XY_coordinates()[0]
        y0 = centroid_XY_coordinates()[1]
        points = [affinity.translate(point, x0, y0) for point in points]
        # GROUND TAG
        # Tags recovery
        ground_tag_index = np.where(centroids_and_tags[:, 2] == 0)
        ground_tag = centroids_and_tags[ground_tag_index, 3]
        # # Faces recovery
        # total_triangles = self.geometry[2]
        # triangles_index = self.geometry_index[2]
        # potential_ground_elements = np.zeros((len(ground_tag[0]), 4))
        # for i, tag in enumerate(ground_tag[0]):
        #     for index, line in enumerate(self.lines[triangles_index + 2 + 1: triangles_index + total_triangles]):
        #         triangle_temp = np.array([[int(elem) for elem in str.split(line)]])
        #         if triangle_temp[:,3] == tag:
        #             potential_ground_elements[i, :] = triangle_temp
        #             pass
        # for element in potential_ground_elements:
        #     self.polygon_and_tag(np.array([element]))
        for tag in ground_tag[0]:
            tags_dictionary['ground_tags'] += str(int(tag)) + ','
        tags_dictionary['ground_tags'] = tags_dictionary['ground_tags'][:-1]  # remove comma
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
                    tags_dictionary['star_tags'] += str(int(tags[i])) + ","
                    # tags_dictionary.append(tags[i])
        tags_dictionary['star_tags'] = tags_dictionary['star_tags'][:-1]  # remove comma
        return tags_dictionary
