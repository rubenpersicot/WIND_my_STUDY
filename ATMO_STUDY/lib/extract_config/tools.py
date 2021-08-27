#!/usr/bin/env python
# -*- coding: utf-8 -*-

"""
This module contains all functions used in the exec.py script
"""

# Authorship information
__author__ = "Ruben Persicot"
__credits__ = ["Antoine Brichot, Benoît Cuilhé, Ruben Persicot"]
__license__ = "Not defined"
__version__ = "1.0"
__maintainer__ = "Ruben Persicot"
__email__ = "antoine.brichot@windmyroof.com"
__status__ = "Production"

import csv

from qgis.analysis import QgsNativeAlgorithms
from qgis.core import QgsApplication, QgsVectorLayer, QgsProject, QgsCoordinateReferenceSystem, QgsPointXY, \
    QgsDistanceArea, QgsUnitTypes, QgsVectorFileWriter, QgsFeature, QgsGeometry

from params import *

qgs = QgsApplication([], False)
qgs.initQgis()
sys.path.append(qgis_plugins_path)
import processing
from processing.core import Processing

QgsApplication.setPrefixPath(qgis_prefix_path, True)
QgsApplication.processingRegistry().addProvider(QgsNativeAlgorithms())


def write_coordinates_in_csv(file):
    """
    Write in the MESH/shapefile folder a csv file containing a title line and the coordinates of points
    entered by the user in the file params.py
    :param file: name of the shapefile file
    :type file: str
    """
    with open(file, 'w', newline='') as csvfile:
        writer = csv.writer(csvfile, delimiter=';')
        writer.writerow(['Nom', 'lat(y)', 'long(x)'])
        for i in range(len(coordinates)):
            writer.writerow([coordinates[i][0], coordinates[i][1], coordinates[i][2]])


def load_vector_layer(path, provider_name="ogr"):
    """
    Load in QGIS the vector layer stored in path. Check if the layer is properly loaded.
    :param path: location of the vector layer
    :type path: str
    :returns : QGIS vector layer
    """
    layer = QgsVectorLayer(path, "", provider_name)
    if not layer:
        print("Layer failed to load!")
    return layer


def relimit_buffer(path_in, path_buffer, path_out):
    """
    Extrait dans les données du shapefile contenues au chemin \verb!path_in!
    celles qui sont dans la zone tampon (shapefile dont le chemin est path_buffer)
    Charge ensuite la couche qui contient les données relimitées.
    """
    processing.run("native:extractbylocation",
                   {'INPUT': path_in, 'PREDICATE': [0], 'INTERSECT': path_buffer, 'OUTPUT': path_out})
    load_vector_layer(path_out)


def compute_barycentre(csv_file):
    """
    Open the a csv file containing topographical data of the studied buildings.
    Compute the barycenter and return its coordinates
    :param csv_file: csv file containing topographical data
    :type csv_file: str
    :returns x_barycentre : barycenter of the buildings
    :rtype: list
    """
    with open(csv_file, 'r') as csvfile:
        reader = csv.reader(csvfile, delimiter=";")
        next(reader)  # on saute la ligne des titres
        x_coord = []
        y_coord = []
        for row in reader:
            # row[0] = name, row[1] = lat(y), row[2] = long(x)
            # In the csv file, coordinates are string which is why the function float is called
            x_coord.append(float(row[2]))
            y_coord.append(float(row[1]))
        x_barycentre = sum(x_coord) / (reader.line_num - 1)
        y_barycentre = sum(y_coord) / (reader.line_num - 1)
        # Subtract 1 because the first line of the csv file is the header
        return [x_barycentre, y_barycentre, x_coord, y_coord]


def compute_max_distance(x, y, x2, y2):
    """
    Compute and return the distance between the point (x,y) and the point (x2,y2)
    :param x: x-coordinate of the first point
    :param y: y-coordinate of the second point
    :param x2: x-coordinate of the second point
    :param y2: y-coordinate of the second point
    :type x, y, x2, y2 : float
    :returns: distance between the point (x,y) and the point (x2,y2)
    :rtype : float
    """
    distance = []
    point_ref = QgsPointXY(x, y)
    for i in range(len(x2)):
        point = QgsPointXY(x2[i], y2[i])
        crs = QgsCoordinateReferenceSystem('IGNF:LAMB93')
        length = QgsDistanceArea()
        length.setEllipsoid(crs.ellipsoidAcronym())
        # length.setSourceCrs(QgsCoordinateReferenceSystem('IGNF:LAMB93'))
        dist = length.measureLine(point_ref, point)
        # dist = length.convertLengthMeasurement(dist,  DistanceMeters)
        distance.append(dist)
        # length.convertLengthMeasurement(dist,  QgsUnitTypes.DistanceMeters)
    return max(distance)


def write_in_shp(donnees, path, only_selected_features):
    """
    Write in the folder located in path a shapefile file containing the data
    """
    save_options = QgsVectorFileWriter.SaveVectorOptions()
    save_options.driverName = "ESRI Shapefile"
    save_options.fileEncoding = "UTF-8"
    save_options.onlySelectedFeatures = only_selected_features
    transform_context = QgsProject.instance().transformContext()
    writer = QgsVectorFileWriter.writeAsVectorFormatV2(donnees,
                                                       path,
                                                       transform_context,
                                                       save_options)
    del writer



# def relimit_buffer(path_in, path_buffer, path_out):
#     """
#     Extrait dans les données du shapefile contenues au chemin \verb!path_in!
#     celles qui sont dans la zone tampon (shapefile dont le chemin est path_buffer)
#     Charge ensuite la couche qui contient les données relimitées.
#     """
#     processing.run("native:extractbylocation",
#                    {'INPUT': path_in, 'PREDICATE': [0], 'INTERSECT': path_buffer, 'OUTPUT': path_out})
#     load_vector_layer(path_out)
#
# # OK
# def compute_barycentre(csv_file):
#     """
#     Open the a csv file containing topographical data of the studied buildings.
#     Compute the barycenter and return its coordinates
#
#     :param csv_file: csv file containing topographical data
#     :type csv_file: str
#     :returns x_barycentre : barycenter of the buildings
#     :rtype: list
#     """
#     with open(csv_file, 'r') as csvfile:
#         reader = csv.reader(csvfile, delimiter=";")
#         next(reader)  # on saute la ligne des titres
#         x_coord = []
#         y_coord = []
#         for row in reader:
#             # row[0] = name, row[1] = lat(y), row[2] = long(x)
#             # In the csv file, coordinates are string which is why the function float is called
#             x_coord.append(float(row[2]))
#             y_coord.append(float(row[1]))
#             y_coord.append(float(row[1]))
#         x_barycentre = sum(x_coord) / (reader.line_num - 1)
#         y_barycentre = sum(y_coord) / (reader.line_num - 1)
#         # Subtract 1 because the first line of the csv file is the header
#         return [x_barycentre, y_barycentre, x_coord, y_coord]
#
#
# def compute_max_distance(x, y, x2, y2):
#     """
#     Compute and return the distance between the point (x,y) and the point (x2,y2)
#
#     :param x: x-coordinate of the first point
#     :param y: y-coordinate of the second point
#     :param x2: x-coordinate of the second point
#     :param y2: y-coordinate of the second point
#     :type x, y, x2, y2 : float
#     :returns: distance between the point (x,y) and the point (x2,y2)
#     :rtype : float
#     """
#     distance = []
#     point_ref = QgsPointXY(x, y)
#     for i in range(len(x2)):
#         point = QgsPointXY(x2[i], y2[i])
#         crs = QgsCoordinateReferenceSystem('IGNF:LAMB93')
#         length = QgsDistanceArea()
#         length.setEllipsoid(crs.ellipsoidAcronym())
#         # length.setSourceCrs(QgsCoordinateReferenceSystem('IGNF:LAMB93'))
#         dist = length.measureLine(point_ref, point)
#         # dist = length.convertLengthMeasurement(dist,  DistanceMeters)
#         distance.append(dist)
#         # length.convertLengthMeasurement(dist,  QgsUnitTypes.DistanceMeters)
#     return max(distance)
#
#
# def write_in_shp(donnees, path, only_selected_features):
#     """
#     Write in the folder located in path a shapefile file containing the data
#     """
#     save_options = QgsVectorFileWriter.SaveVectorOptions()
#     save_options.driverName = "ESRI Shapefile"
#     save_options.fileEncoding = "UTF-8"
#     save_options.onlySelectedFeatures = only_selected_features
#     transform_context = QgsProject.instance().transformContext()
#     writer = QgsVectorFileWriter.writeAsVectorFormatV2(donnees,
#                                                        path,
#                                                        transform_context,
#                                                        save_options)
#     del(writer)
