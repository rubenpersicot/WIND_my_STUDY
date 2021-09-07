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
import os
import processing
import sys

from qgis.analysis import QgsNativeAlgorithms
from qgis.core import QgsApplication, QgsVectorLayer, QgsCoordinateReferenceSystem
import shapefile
from shapely.geometry import shape

from params import *

qgs = QgsApplication([], False)
qgs.initQgis()
sys.path.append(qgis_plugins_path)
QgsApplication.setPrefixPath(qgis_prefix_path, True)
QgsApplication.processingRegistry().addProvider(QgsNativeAlgorithms())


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


def topographic_dict():
    layer_dict = {}
    if buildings_bool:
        layer_dict["bats"] = [os.path.join(path_data_topo, "BATI/BATIMENT.shp"),
                              os.path.join(path_qgis_output, "bats.shp")]
    if water_bool:
        layer_dict["eau"] = [os.path.join(path_data_topo, "HYDROGRAPHIE/PLAN_D_EAU.shp"),
                             os.path.join(path_qgis_output, "eau.shp")]
    if watercourse_bool:
        layer_dict["cours_d_eau"] = [os.path.join(path_data_topo, "HYDROGRAPHIE/COURS_D_EAU.shp"),
                                     os.path.join(path_qgis_output, "cours_d_eau.shp")]
    if vegetation_bool:
        layer_dict["vege"] = [os.path.join(path_data_topo, "OCCUPATION_DU_SOL/ZONE_DE_VEGETATION.shp"),
                              os.path.join(path_qgis_output, "vege.shp")]
    for key in layer_dict.keys():
        layer_dict[key].append(load_vector_layer(layer_dict[key][0]))
    return layer_dict


def write_coordinates_in_csv(array, file):
    with open(file, 'w', newline='') as csvfile:
        writer = csv.writer(csvfile, delimiter=';')
        writer.writerow(['lat(y)', 'long(x)'])
        for point in array:
            writer.writerow([point[0], point[1]])


def shapefile_from_coordinates(array, array_name):
    path_csv = os.path.join(path_qgis_output, array_name + ".csv")
    write_coordinates_in_csv(array, os.path.join(path_csv))
    processing.run("native:reprojectlayer",
                   {
                       'INPUT': 'delimitedtext://file://' + path_csv + '?type=csv&delimiter=;&maxFields=10000&detectTypes=yes&xField=long(x)&yField=lat(y)&crs=EPSG:4326&spatialIndex=yes&subsetIndex=no&watchFile=no',
                       'TARGET_CRS': QgsCoordinateReferenceSystem('IGNF:LAMB93'),
                       'OPERATION': '+proj=pipeline +step +proj=unitconvert +xy_in=deg +xy_out=rad +step +proj=lcc +lat_0=46.5 +lon_0=3 +lat_1=44 +lat_2=49 +x_0=700000 +y_0=6600000 +ellps=GRS80',
                       'OUTPUT': os.path.join(path_qgis_output, array_name + ".shp")})


def compute_study_centroid():
    x = sum(buildings_coordinates[:, 0]) / len(buildings_coordinates)
    y = sum(buildings_coordinates[:, 1]) / len(buildings_coordinates)
    return x, y


def centroid_XY_coordinates():
    """
    Open a shapefile and return its barycenter
    @param file: str
        Name of the shapefile located in WIND_MY_STUDY/ATMO_STUDY/MESH/shapefile/
    @return: List containing the x,y coordinates of the barycenter
    """
    shapes = shapefile.Reader(os.path.join(path_qgis_output, "centroid_coordinates.shp"))
    features = shapes.shapeRecords()
    for feature in features:
        building = feature.shape.__geo_interface__
        shp_geom = shape(building)
        if shp_geom.type == 'Point':
            return np.array([shp_geom.x, shp_geom.y])
        else:
            return "Error: the shapefile describing the centroid of the domain is invalid"


def compute_study_radius():
    centroid_coordinates = centroid_XY_coordinates()
    buildings_coordinates_LAMB93 = np.zeros((len(buildings_coordinates), 2))
    shapes = shapefile.Reader(os.path.join(path_qgis_output, "star_coordinates.shp"))
    features = shapes.shapeRecords()
    for i, feature in enumerate(features):
        building = feature.shape.__geo_interface__
        shp_geom = shape(building)
        if shp_geom.type == 'Point':
            buildings_coordinates_LAMB93[i, 0] = shp_geom.x
            buildings_coordinates_LAMB93[i, 1] = shp_geom.y
        else:
            return "Error: the shapefile describing the centroid of the domain is invalid"
    distances = np.sqrt(np.sum((buildings_coordinates_LAMB93 - centroid_coordinates) ** 2, axis=1))
    return max(distances) + extra_length


def create_buffer(buffer_layer):
    study_radius = compute_study_radius()
    path_buffer = os.path.join(path_qgis_output, buffer_layer + ".shp")
    processing.run("native:buffer",
                   {'INPUT': os.path.join(path_qgis_output, 'centroid_coordinates.shp'),
                    'DISTANCE': float(study_radius), 'SEGMENTS': 20, 'END_CAP_STYLE': 0, 'JOIN_STYLE': 0,
                    'MITER_LIMIT': 2,
                    'DISSOLVE': False,
                    'OUTPUT': path_buffer})


def extract_from_BATI(layer_dict, intersect_layer, output_layer):
    BATI_layer = QgsVectorLayer(os.path.join(path_data_topo, "BATI/BATIMENT.shp"),
                                "", "ogr")
    processing.run("native:selectbylocation",
                   {'INPUT': BATI_layer,
                    'PREDICATE': [0],
                    'INTERSECT': os.path.join(path_qgis_output, intersect_layer + ".shp"),
                    'METHOD': 1})
    BATI_layer.selectedFeatures()
    layer_dict["bats"][2].selectedFeatures()
    processing.run("native:saveselectedfeatures",
                   {'INPUT': BATI_layer,
                    'OUTPUT': os.path.join(path_qgis_output, output_layer + ".shp")})
