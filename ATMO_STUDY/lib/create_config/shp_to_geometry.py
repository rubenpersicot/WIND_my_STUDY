#!/usr/bin/env python
# -*- coding: utf-8 -*-

"""
Add module description
"""

import numpy as np
from pathlib import Path
import shapefile
import struct
from shapely.geometry import Polygon, MultiPolygon, LineString, shape

import salome
from salome.geom import geomBuilder
from building import Building
from building_geometry import Geometry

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

# Open the main (.shp) file and the dBASE file (.dbf)
main_file = open(str(Path(shapefile_path, "bats.shp")), "rb")
dbase_file = open(str(Path(shapefile_path, "bats.dbf")), "rb")
# Read files
main_file_read = main_file.read(100)  # Read the first 100 bytes
# Unpack buildings coordinates (Xmin, Ymin, Xmax, Ymax)
struct.unpack('<4d', main_file_read[36:68])

# Get
shapes = shapefile.Reader(str(Path(shapefile_path, "bats.shp")))
features = shapes.shapeRecords()
shapefile_coords = []
for feature in features:
    building = feature.shape.__geo_interface__
    shp_geom = shape(building)
    if shp_geom.type == 'Polygon':
        exterior_coords = shp_geom.exterior.coords[:]
        interior_coords = []
        for interior in shp_geom.interiors:
            interior_coords.append(interior.coords[:])
        shapefile_coords.append([exterior_coords, interior_coords])

buildings = []
number_of_buildings = len(features)
for j in range(number_of_buildings):
    # Get the points at the base of the building
    shape_record = features[j]
    # print(type(shape_record))
    # Get the attributes of the building
    attribute = shape_record.record
    # Create the building if its height i.e. attribute[18] is not None
    if attribute[18] is not None:
        building = Building(shapefile_coords[j][0], shapefile_coords[j][1], attribute[18])
        buildings.append(building)

geometry = Geometry(buildings, "test")
geometry.create_groups()
geometry.exportXAO()
salome.sg.updateObjBrowser()
