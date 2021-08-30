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

from shapefile_reader import origin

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
    def __init__(self, base_points, hole_points, height, star_bool):
        self.base_points = base_points
        self.hole_points = hole_points
        self.height = max(1, height)
        self.star_bool = star_bool
        self.number_of_points = len(self.base_points)
        self.x_coord = np.array([self.base_points[i][0] for i in range(self.number_of_points)]) - origin[0]
        self.y_coord = np.array([self.base_points[i][1] for i in range(self.number_of_points)]) - origin[1]
        self.centroid = self._get_centroid()

    def _get_centroid(self, start_index=0):
        centroid_point = Point(sum(self.x_coord) / self.number_of_points, sum(self.y_coord) / self.number_of_points)
        points = [(xi, yi) for xi, yi in zip(self.x_coord, self.y_coord)]
        polygon = Polygon(points)
        if centroid_point.within(polygon):
            return centroid_point.coords[0]
        else:
            for i in range(self.number_of_points - 3):
                sub_set_x = self.x_coord[start_index + i: start_index + i + 3]
                sub_set_y = self.y_coord[start_index + i: start_index + i + 3]
                points = [(xi, yi) for xi, yi in zip(sub_set_x, sub_set_y)]
                polygon = Polygon(points)
                centroid_point = Point(sum(sub_set_x) / 3, sum(sub_set_y) / 3)
                if centroid_point.within(polygon):
                    return centroid_point.coords[0]

    @property
    def roof_center(self):
        return geompy.MakeVertex(self.centroid[0], self.centroid[1], self.height)

    @property
    def walls_centers(self):
        walls_centers = []
        for i in range(self.number_of_points - 1):
            walls_centers.append(
                geompy.MakeVertex((self.x_coord[i] + self.x_coord[i + 1]) / 2, (self.y_coord[i] + self.y_coord[i + 1]) / 2,
                                  99 * self.height / 100))
        return walls_centers
