#!/usr/bin/env python
# -*- coding: utf-8 -*-

"""
Add module description
"""

import numpy as np
from pathlib import Path
from shapely.geometry import Point, Polygon, LineString

import salome
from salome.geom import geomBuilder

# Authorship information
__author__ = "Ruben Persicot"
__credits__ = ["Antoine Brichot, Benoît Cuilhé, Ruben Persicot"]
__license__ = "Not defined"
__version__ = "1.0"
__maintainer__ = "Ruben Persicot"
__email__ = "antoine.brichot@windmyroof.com"
__status__ = "Production"

# Paths
current_path = Path.cwd()
ATMO_STUDY_path = Path(current_path).parents[1]
MESH_path = Path(ATMO_STUDY_path, "MESH")
shapefile_path = Path(MESH_path, "shapefile")

# Salome initialization
salome.salome_init()
geompy = geomBuilder.New()
gg = salome.ImportComponentGUI("GEOM")


class Building:
    def __init__(self, base_points, height):
        self.base_points = base_points
        self.height = max(1, height)
        self.number_of_points = len(self.base_points)
        self.x = np.array([self.base_points[i][0] for i in range(self.number_of_points)]) - 653386.8
        self.y = np.array([self.base_points[i][1] for i in range(self.number_of_points)]) - 6840669.7
        self.base_vertices = [geompy.MakeVertex(x, y, 0) for (x, y) in zip(self.x, self.y)]
        # self.center_x = sum(self.x) / self.number_of_points
        # self.center_y = sum(self.y) / self.number_of_points
        self.centroid = self._get_centroid()

    def _get_centroid(self):
        centroid_point = Point(sum(self.x) / self.number_of_points, sum(self.y) / self.number_of_points)
        points = [(xi, yi) for xi, yi in zip(self.x, self.y)]
        polygon = Polygon(points)
        if centroid_point.within(polygon):
            return centroid_point.coords[0]
        else:
            for i in range(self.number_of_points-3):
                middle_index = int(self.number_of_points/2)
                sub_set_x = self.x[middle_index + i: middle_index + i+3]
                sub_set_y = self.y[middle_index + i: middle_index + i+3]
                points = [(xi, yi) for xi, yi in zip(sub_set_x, sub_set_y)]
                polygon = Polygon(points)
                centroid_point = Point(sum(sub_set_x) / 3, sum(sub_set_y) / 3)
                if centroid_point.within(polygon):
                    return centroid_point.coords[0]

        # barycentre = [sum(self.x) / self.number_of_points, sum(self.y) / self.number_of_points]
        # points = [(xi, yi) for xi, yi in zip(self.x, self.y)]
        # linestring = LineString(points)
        # centroid = linestring.representative_point()
        # centroid_coords = centroid.coords[:][0]
        # print(isConvex(points))
        #
        # barycentre_vertex = geompy.MakeVertex(barycentre[0], barycentre[1], self.height)
        # geompy.addToStudy(barycentre_vertex, "barycentre")
        #
        # centroid_vertex = geompy.MakeVertex(centroid_coords[0], centroid_coords[1], self.height)
        # geompy.addToStudy(centroid_vertex, "centroid")

        #return [sum(self.x) / self.number_of_points, sum(self.y) / self.number_of_points]
        # points = [(xi, yi) for xi, yi in zip(self.x, self.y)]
        # if isConvex(points):
        #     centroid = [sum(self.x) / self.number_of_points, sum(self.y) / self.number_of_points]
        #     geompy.addToStudy(centroid, "centroid")
        #     return centroid
        # else:
        #     linestring = LineString(points)
        #     centroid = linestring.representative_point()
        #     geompy.addToStudy(centroid, "centroid")
        #     return centroid.coords[:][0]

    def make_building(self):
        # base_vertices2 = self.base_vertices
        # base_vertices2.append(self.base_vertices[0])
        curve = geompy.MakePolyline(self.base_vertices, True)
        bottom_face = geompy.MakeFaceWires([curve], 1)
        # geompy.addToStudy(bottom_face, "point")
        OZ = geompy.MakeVectorDXDYDZ(0, 0, 1)
        return geompy.MakePrismVecH(bottom_face, OZ, self.height)

    def roof_center(self):
        # if self.height < 2:
        #     return geompy.MakeVertex(self.centroid[0], self.centroid[1], 2)
        # else:
        #     return geompy.MakeVertex(self.centroid[0], self.centroid[1], self.height)
        return geompy.MakeVertex(self.centroid[0], self.centroid[1], self.height)

    @property
    def walls_centers(self):
        walls_centers = []
        for i in range(self.number_of_points - 1):
            walls_centers.append(
                geompy.MakeVertex((self.x[i] + self.x[i + 1]) / 2, (self.y[i] + self.y[i + 1]) / 2, 99*self.height / 100))
        return walls_centers
        # quads = []
        # top_vertices = [geompy.MakeVertex(x, y, self.height) for (x, y) in zip(self.x, self.y)]
        # for i in range(self.number_of_points - 1):
        #     edge_bottom = geompy.MakeEdge(self.base_vertices[i], self.base_vertices[i + 1])
        #     edge_right = geompy.MakeEdge(self.base_vertices[i + 1], top_vertices[i + 1])
        #     edge_top = geompy.MakeEdge(top_vertices[i + 1], top_vertices[i])
        #     edge_left = geompy.MakeEdge(top_vertices[i], self.base_vertices[i])
        #     quads.append(geompy.MakeQuad(edge_bottom, edge_right, edge_top, edge_left))
        # wall_coordinates = [geompy.PointCoordinates(geompy.MakeCDG(quad)) for quad in quads]
        # walls_centers = [geompy.MakeVertex(wall[0], wall[1], wall[2]) for wall in wall_coordinates]
        # return walls_centers
