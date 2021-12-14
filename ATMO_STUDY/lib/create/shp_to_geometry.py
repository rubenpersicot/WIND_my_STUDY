#!/usr/bin/env python
# -*- coding: utf-8 -*-

"""
This script enables to create a geometrical object described by a shepefile and mesh it.
"""

import sys

sys.path.append("/home/wind/.local/lib/python3.7/site-packages")

import salome
from salome.geom import geomBuilder
from building import Building
from building_geometry import Geometry

from create_parameters import *
from shapefile_reader import read_shapefile, get_star_ids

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


def create():
    buildings = []
    features, shapefile_coords, centroids = read_shapefile("study_buildings.shp")
    number_of_buildings = len(features)
    for j in range(number_of_buildings):
        # Get the points at the base of the building
        shape_record = features[j]
        # Get the attributes of the building
        attribute = shape_record.record
        star_bool = attribute[0] in get_star_ids()
        # Create the building if its height i.e. attribute[18] is not None
        if attribute[18] is not None:
            building = Building(shapefile_coords[j], centroids[j], attribute[18] - 1, star_bool)
            buildings.append(building)

    geometry = Geometry(buildings, name)
    # geometry.create_groups()      # deprecated
    # geometry.exportXAO()          # deprecated
    geometry.meshing()
    salome.sg.updateObjBrowser()
    exit()


if __name__ == "__main__":
    create()

# Function written to create a mesh of site located in Hamburg
# Dirty but should work
# def create_hamburg():
#     buildings = []
#     features, shapefile_coords, centroids = read_shapefile("study_buildings.shp")
#     number_of_buildings = len(features)
#     for j in range(number_of_buildings):
#         # Get the points at the base of the building
#         shape_record = features[j]
#         # Get the attributes of the building
#         attribute = shape_record.record
#         star_bool = attribute[0] in get_star_ids()
#         type = attribute[-3]
#         number_of_floors = attribute[-1]
#         if type == "appartements" or type == "service" or type == "office":
#             height = 3.5 * (1 + number_of_floors)
#         else:
#             height = 8
#
#         projected_shapefile_ext_coords = []
#         projected_shapefile_int_coords = []
#         for coord in shapefile_coords[j][0]:
#             projected_shapefile_ext_coords.append(p(coord[0], coord[1]))
#         for coord_int in shapefile_coords[j][1]:
#             projected_shapefile_int_coords.append(p(coord_int[0], coord_int[1]))
#
#         projected_centroid = list(p(centroids[j][0], centroids[j][1]))
#
#         building = Building([projected_shapefile_ext_coords, projected_shapefile_int_coords],
#                             projected_centroid, height - 1,
#                             star_bool)
#         buildings.append(building)
#
#     geometry = Geometry(buildings, name)
#     geometry.make_cut()
