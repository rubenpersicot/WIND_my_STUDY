#!/usr/bin/env python
# -*- coding: utf-8 -*-

"""
Add module description
"""

import numpy as np
from pathlib import Path
import shapefile
import struct
from shapely.geometry import LineString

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

# Coordinate system
O = geompy.MakeVertex(0, 0, 0)
OZ = geompy.MakeVectorDXDYDZ(0, 0, 1)

# Open the main (.shp) file and the dBASE file (.dbf)
main_file = open(str(Path(shapefile_path, "bats.shp")), "rb")
dbase_file = open(str(Path(shapefile_path, "bats.dbf")), "rb")
# Read files
r = shapefile.Reader(shp=main_file, dbf=dbase_file, encoding="UTF-8")
main_file_read = main_file.read(100)  # Read the first 100 bytes
shape_records = r.shapeRecords()  # Read geometry and records
# Unpack buildings coordinates (Xmin, Ymin, Xmax, Ymax)
struct.unpack('<4d', main_file_read[36:68])

buildings = []
number_of_buildings = len(shape_records)
height = np.ones(number_of_buildings)

for j in range(number_of_buildings):
    # Get the points at the base of the building
    shape_record = shape_records[j]
    # Get the height of the building
    attribute = shape_record.record
    # Create the building
    if attribute[18] is not None:
        # print(attribute[18])
        # print(shape_record.shape.points)
        # x=[]
        # y=[]
        # for elem in shape_record.shape.points:
        #     x.append(elem[0])
        #     y.append(elem[0])
        # linestring = LineString([(xi, yi) for xi, yi in zip(x, y)])
        # rpoint = linestring.representative_point()
        # print(rpoint.coords[:])
        building = Building(shape_record.shape.points, attribute[18])
        buildings.append(building)
        building.make_building()

Geometry(buildings, "test").create_groups()
salome.sg.updateObjBrowser()
