#!/usr/bin/env python
# -*- coding: utf-8 -*-

"""
Add module description
"""

import numpy as np
from pathlib import Path
import shapefile
import struct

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

max_height = 20
min_height = 1
buildings = []
number_of_buildings = len(shape_records)
height = np.ones(number_of_buildings)
extrusion = list(np.ones(number_of_buildings))

for j in range(number_of_buildings):
    polygon = shape_records[j]
    Points = polygon.shape.points
    attribute = polygon.record  # will show you the attributes
    number_of_points = len(Points)
    x = [k for k in range(number_of_points)]
    y = [k for k in range(number_of_points)]
    for i in range(number_of_points):
        x[i] = Points[i][0]
        y[i] = Points[i][1]
        # print x[i],y[i]
        # Boucle pour d�terminer la taille de Vertex
        if i > 0 and x[i] != x[0] and y[i] != y[0]:
            taille = i
        if i > 0 and x[i] == x[0] and y[i] == y[0]:
            break
        i = i + 1

    V = taille + 2
    Vertex = [k for k in range(V)]

    for i in range(V):
        Vertex_i = geompy.MakeVertex(x[i], y[i], 0)
        Vertex[i] = Vertex_i
        i = i + 1
    curve = geompy.MakePolyline(Vertex, True)
    bottom_face = geompy.MakeFaceWires([curve], 1)
    # Assign height to the j-th building
    if attribute[18] is not None and attribute[18] != "":
        if float(attribute[18]) > max_height:
            height[j] = max_height
        elif float(attribute[18]) <= min_height:
            height[j] = min_height
        else:
            height[j] = float(attribute[18])
    else:
        height[j] = 6
    # Create volume by extrusion from bottom face and height
    if height[j] > 0:
        extrusion_j = geompy.MakePrismVecH(bottom_face, OZ,
                                           height[j])
        extrusion_j_compound = geompy.MakeCompound(extrusion_j)
        extrusion[j] = extrusion_j
        props = geompy.BasicProperties(extrusion_j)
    buildings.append(extrusion_j_compound)
    j = j + 1

fuse = geompy.MakeFuse(buildings[0], buildings[1])
for k in range(2, len(buildings)):
    fuse = geompy.MakeFuse(fuse, buildings[k])

# REPRINTER LES POINTS p1 et p2 pour savoir si les valeurs ci dessous correspondent bien
vector = geompy.MakeVectorDXDYDZ(-653386.8, -6840669.7, 0)
piece = geompy.MakeTranslationVector(fuse, vector)
piece = geompy.MakeScaleTransform(piece, O, 10 ** (-2))
id_piece = geompy.addToStudy(piece, 'batiments')

