#!/usr/bin/env python
# -*- coding: utf-8 -*-

"""
Module defining the Building class
"""

import numpy as np

import salome
from salome.geom import geomBuilder

import shapefile_reader
from create_parameters import *

# Authorship information
__author__ = "Ruben Persicot"
__credits__ = ["Antoine Brichot, Benoît Cuilhé, Ruben Persicot"]
__license__ = "Not defined"
__version__ = "1.0"
__maintainer__ = "Ruben Persicot"
__email__ = "antoine.brichot@windmyroof.com"
__status__ = "Production"

# Salome initialization
salome.salome_init()
geompy = geomBuilder.New()
gg = salome.ImportComponentGUI("GEOM")


class Building:
    """
    A class used to create a Building from shapefile data
    ...
    Attributes
    ----------
    exterior_points: tuple
        Tuple of exterior points
    interior_points: tuple
        Tuple of interior points. It is empty if the building does not have holes. Otherwise, this tuple contains a tuple
        for each hole.
        Example: interior_points = [[(hole_1_point_1),...,(hole_1_point_L1)],...,[(hole_n_point_1),...,(hole_n_point_Ln)]]
    centroid: list
        Center of the face at the bottom of the building.
    height: float
        Height of the building
    star_bool: bool
        Boolean, is equal to True if the building is a star-building
    Methods
    -------
    exterior_x:
        Return an array containing the x-coordinates of exterior points.
    exterior_y:
        Return an array containing the y-coordinates of exterior points.
    roof_center (deprecated) :
        Create and return the top face of the building
    walls_centers (deprecated) :
        Create and return the lateral faces of the building
   """

    def __init__(self, base_points, centroid, height, star_bool, origin=shapefile_reader.get_origin()):
        self.interior_points = base_points[1]
        self.exterior_points = base_points[0]
        self.centroid = centroid
        self.height = max(min_height, height)
        self.star_bool = star_bool
        self.origin = origin
        # self.origin = list(p(origin[0], origin[1])) #Hamburg

    @property
    def exterior_x(self):
        """
        @return: Array containing the x-coordinates of exterior points
        """
        return np.array([points[0] for points in self.exterior_points]) - self.origin[0]

    @property
    def exterior_y(self):
        """
        @return: Array containing the y-coordinates of exterior points
        """
        return np.array([points[1] for points in self.exterior_points]) - self.origin[1]

    # Deprecated: Boundary groups are now identified by Code_Saturne during the preprocessing step.
    # @property
    # def roof_center(self):
    #     """
    #     Create and return the top face of the building
    #     @return: GEOM._objref_GEOM_Object representing the building's roof center
    #     """
    #     return geompy.MakeVertex(self.centroid[0] - self.origin[0], self.centroid[1] - self.origin[1], self.height)

    # Deprecated: Boundary groups are now identified by Code_Saturne during the preprocessing step.
    # @property
    # def walls_centers(self):
    #     """
    #     Create and return the lateral faces of the building
    #     @return: List of GEOM._objref_GEOM_Object, each element represents the center of one of the walls.
    #     """
    #     # The x and y coordinates of this point correspond to the coordinates of the middle of the segment lying at
    #     # the bottom of the wall.
    #     # The z coordinate of this point should be equal to self.height/2. However, by giving such value to SALOME, the
    #     # software fails to identify the wall faces properly. When to building are about the same height and are close
    #     # from each other SALOME may select twice the same face. Using z = 99 * self.height / 100 enables to circumvent
    #     # this issue.
    #     walls_centers = []
    #     # Exterior walls
    #     number_of_exterior_points = len(self.exterior_x)
    #     for i in range(number_of_exterior_points - 1):
    #         walls_centers.append(
    #             geompy.MakeVertex((self.exterior_x[i] + self.exterior_x[i + 1]) / 2,
    #                               (self.exterior_y[i] + self.exterior_y[i + 1]) / 2,
    #                               self.height * 99/100))
    #     # Interior walls
    #     if len(self.interior_points) != 0:
    #         for hole in self.interior_points:
    #             hole_x_coord = [hole_point[0] - self.origin[0] for hole_point in hole]
    #             hole_y_coord = [hole_point[1] - self.origin[1] for hole_point in hole]
    #             for j in range(len(hole) - 1):
    #                 walls_centers.append(
    #                     geompy.MakeVertex((hole_x_coord[j] + hole_x_coord[j + 1]) / 2,
    #                                       (hole_y_coord[j] + hole_y_coord[j + 1]) / 2,
    #                                       99 * self.height / 100))
    #     return walls_centers