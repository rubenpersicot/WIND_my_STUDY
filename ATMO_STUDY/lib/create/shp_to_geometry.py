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
from shapefile_reader import read_shapefile, get_star_ids, get_star_ids_hamburg

# Authorship information
__author__ = "Ruben Persicot"
__credits__ = ["Antoine Brichot, Benoît Cuilhé, Ruben Persicot"]
__license__ = "Not defined"
__version__ = "1.0"
__maintainer__ = "Antoine Brichot"
__email__ = "antoine.brichot@windmyroof.com"
__status__ = "Production"

# Salome initialization
salome.salome_init()
geompy = geomBuilder.New()
gg = salome.ImportComponentGUI("GEOM")


def create():
    buildings = []
    features, shapefile_coords, centroids = read_shapefile("study_buildings_full.shp")
    number_of_buildings = len(features)
    for j in range(number_of_buildings):
        # Get the points at the base of the building
        shape_record = features[j]
        # Get the attributes of the building
        attribute = shape_record.record
        star_bool = attribute[0] in get_star_ids()
        # Create the building if its height i.e. attribute[18] is not None
        print(attribute)
        if attribute[1] is not None and attribute[1] > 6:
            building = Building(shapefile_coords[j], centroids[j], attribute[1] - 1, star_bool)
            buildings.append(building)
        else:
            building = Building(shapefile_coords[j], centroids[j], 5, star_bool)
            buildings.append(building)

    geometry = Geometry(buildings, name)
    # geometry.create_groups()      # deprecated
    # geometry.exportXAO()          # deprecated
    # geometry.meshing_hexa()
    geometry.meshing()
    salome.sg.updateObjBrowser()
    exit()


def create_hamburg():
    buildings = []
    features, shapefile_coords, centroids = read_shapefile("study_buildings.shp")
    number_of_buildings = len(features)
    for j in range(number_of_buildings):
        print(j)
        # Get the points at the base of the building
        shape_record = features[j]
        # Get the attributes of the building
        attribute = shape_record.record
        # print(attribute)
        print(attribute[0])
        star_bool = round(attribute[0], 6) in get_star_ids_hamburg()
        # Create the building if its height i.e. attribute[18] is not None
        # print(shapefile_coords[j])
        if star_bool:
            print(star_bool)
        building = Building(shapefile_coords[j], centroids[j], attribute[-1] - 1, star_bool)
        buildings.append(building)

    geometry = Geometry(buildings, name)
    geometry.make_cylinder()
    geometry.make_cut()
    # You need to mesh it by hand


if __name__ == "__main__":
    # create_hamburg()
    create()
