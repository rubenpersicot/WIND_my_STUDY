#!/usr/bin/env python
# -*- coding: utf-8 -*-

"""
This script enables to create a geometrical object described by a shepefile and mesh it.
"""

import sys
sys.path.append("/home/wind/.local/lib/python3.7/site-packages")
print(sys.path)

import salome
from salome.geom import geomBuilder
from building import Building
from building_geometry import Geometry

from create_parameters import *
from shapefile_reader import read_shapefile, get_star_ids
from study_manager_writer import add_case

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
            building = Building(shapefile_coords[j], centroids[j], attribute[18], star_bool)
            buildings.append(building)

    geometry = Geometry(buildings, name)
    geometry.create_groups()
    geometry.exportXAO()
    geometry.meshing()
    salome.sg.updateObjBrowser()
    add_case("on", "CASE_CONFIG", "off", name, "on", name + ".med")
    exit()

# def create():
#     buildings = []
#     # Non star_buildings
#     features, shapefile_coords, centroids = read_shapefile("non_star_buildings.shp")
#     number_of_buildings = len(features)
#     for j in range(number_of_buildings):
#         # Get the points at the base of the building
#         shape_record = features[j]
#         # Get the attributes of the building
#         attribute = shape_record.record
#         # Create the building if its height i.e. attribute[18] is not None
#         if attribute[18] is not None:
#             building = Building(shapefile_coords[j], centroids[j], attribute[18], False)
#             buildings.append(building)
#
#     features, shapefile_coords, centroids = read_shapefile("star_buildings.shp")
#     number_of_buildings = len(features)
#     for j in range(number_of_buildings):
#         # Get the points at the base of the building
#         shape_record = features[j]
#         # Get the attributes of the building
#         attribute = shape_record.record
#         # Create the building if its height i.e. attribute[18] is not None
#         if attribute[18] is not None:
#             building = Building(shapefile_coords[j], centroids[j], attribute[18], True)
#             buildings.append(building)
#
#     geometry = Geometry(buildings, name)
#     geometry.create_groups()
#     geometry.exportXAO()
#     geometry.meshing()
#     salome.sg.updateObjBrowser()
#     add_case("on", "CASE_CONFIG", "off", name, "on", name + ".med")
#     exit()


if __name__ == "__main__":
    create()
