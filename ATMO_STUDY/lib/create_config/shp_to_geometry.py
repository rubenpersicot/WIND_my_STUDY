#!/usr/bin/env python
# -*- coding: utf-8 -*-

"""
This script enables to create a geometrical object described by a shepefile and mesh it.
"""

from pathlib import Path

import salome
from salome.geom import geomBuilder

from building import Building
from building_geometry import Geometry
from shapefile_reader import read_shapefile, star_ids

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

buildings = []
features, shapefile_coords, centroids = read_shapefile("bats.shp")
number_of_buildings = len(features)
for j in range(number_of_buildings):
    # Get the points at the base of the building
    shape_record = features[j]
    # Get the attributes of the building
    attribute = shape_record.record
    star_bool = attribute[0] in star_ids
    # Create the building if its height i.e. attribute[18] is not None
    if attribute[18] is not None:
        building = Building(shapefile_coords[j], centroids[j], attribute[18], star_bool)
        buildings.append(building)

if __name__ == "__main__":
    geometry = Geometry(buildings, "test")
    geometry.create_groups()
    geometry.exportXAO()
    geometry.meshing()
    salome.sg.updateObjBrowser()
