#!/usr/bin/env python
# -*- coding: utf-8 -*-

"""
This module contains all functions used in the extract.py script
"""

# Authorship information
__author__ = "Ruben Persicot"
__credits__ = ["Antoine Brichot, Benoît Cuilhé, Ruben Persicot"]
__license__ = "Not defined"
__version__ = "1.0"
__maintainer__ = "Antoine Brichot"
__email__ = "antoine.brichot@windmyroof.com"
__status__ = "Production"

import csv
import os
import re
import subprocess
import sys

import shapefile
from shapely.geometry import shape
import geopandas as gpd
import pandas as pd

import processing
from processing.core.Processing import Processing
from qgis.analysis import QgsNativeAlgorithms
from qgis.core import QgsApplication, QgsVectorLayer, QgsCoordinateReferenceSystem

from extract_parameters import *

qgs = QgsApplication([], False)
qgs.initQgis()
sys.path.append(qgis_plugins_path)
QgsApplication.setPrefixPath(qgis_prefix_path, True)
QgsApplication.processingRegistry().addProvider(QgsNativeAlgorithms())


def extract_data_base():
    subprocess.call(str.split(
        "7za x -y " +
        str(archive_path) +
        " -o" +
        str(path_temp_database)
    ))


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
    """
    Create and return a dictionary to manage topographical data
    Example: layer_dict = {'topographical_type': ['path_to_database',
                                                  'path_to_shapefile',
                                                   corresponding_vector_layer]}

    Example: layer_dict = {'bats': ['/home/wind/Ruben/WIND_my_STUDY/ATMO_STUDY/MESH/topography/topo93/BATI/BATIMENT.shp',
                                    '/home/wind/Ruben/WIND_my_STUDY/ATMO_STUDY/MESH/shapefile/bats.shp',
                                    <QgsVectorLayer: '' (ogr)>]}
    """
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
    """
    @param array: numpy array
        array of coordinates, please note that the first coordinate is the y-coordinate
        Example : array = np.array([[y0, x0]])
    @param file: csv file containing the coordinates stored in the array
    """
    with open(file, 'w', newline='') as csvfile:
        writer = csv.writer(csvfile, delimiter=';')
        writer.writerow(['lat(y)', 'long(x)'])
        for point in array:
            writer.writerow([point[0], point[1]])


def shapefile_from_coordinates(array, array_name):
    """
    Create a shapefile made of points
    @param array: numpy array
        array containing points coordinates
    @param array_name: str
        name of the array
    @return: shapefile made of points stored in the input array.
    Its name is "array_name.shp"
    """
    path_csv = os.path.join(path_qgis_output, array_name + ".csv")
    write_coordinates_in_csv(array, os.path.join(path_csv))
    processing.run("native:reprojectlayer",
                   {
                       'INPUT': 'delimitedtext://file://' + path_csv + '?type=csv&delimiter=;&maxFields=10000&detectTypes=yes&xField=long(x)&yField=lat(y)&crs=EPSG:4326&spatialIndex=yes&subsetIndex=no&watchFile=no',
                       'TARGET_CRS': QgsCoordinateReferenceSystem('IGNF:LAMB93'),
                       'OPERATION': '+proj=pipeline +step +proj=unitconvert +xy_in=deg +xy_out=rad +step +proj=lcc +lat_0=46.5 +lon_0=3 +lat_1=44 +lat_2=49 +x_0=700000 +y_0=6600000 +ellps=GRS80',
                       'OUTPUT': os.path.join(path_qgis_output, array_name + ".shp")})


def compute_study_centroid():
    """
    Computes and return the coordinates of the study's centroid in the CRS EPSG:4326
    These coordinates are computed thanks to the coordinates of the star buildings which are stored in
    the numpy array buildings_coordinates.
    NOTE: This function might seem redundant with the one called "centroid_XY_coordinates". It is not and these two
    functions should not be mistaken.
    @return: float
    x-coordinate, y-coordinate
    """
    x = sum(buildings_coordinates[:, 0]) / len(buildings_coordinates)
    y = sum(buildings_coordinates[:, 1]) / len(buildings_coordinates)
    return x, y


def centroid_XY_coordinates():
    """
    Return the coordinates of the study's centroid in the CRS LAMB93
    @return: numpy array
        array containing the x-coordinate and the y-coordinate
    """
    shapes = shapefile.Reader(os.path.join(path_qgis_output, "centroid_coordinates.shp"))
    features = shapes.shapeRecords()
    for feature in features:
        building = feature.shape.__geo_interface__
        shp_geom = shape(building)
        if shp_geom.type == 'Point':
            file = open(os.path.join(path_data_run, "centroid.txt"), "w")
            file.write("x_0 = " + str(shp_geom.x) + "\n")
            file.write("y_0 = " + str(shp_geom.y) + "\n")
            file.close()
            return np.array([shp_geom.x, shp_geom.y])
        else:
            return "Error: the shapefile describing the centroid of the domain is invalid"


def compute_qgis_radius():
    """
    Compute and return the study radius
    This value is computed so that every star building studied gets selected by the function create_buffer().
    If there is only one studied building (also called star building), extra_buffer_length represents the
    radius of the circle within which buildings are extracted.
    If there are several star buildings, the centroid of theses buildings is first computed.
    Then a buffer containing all star buildings is created.
    Eventually, extra_buffer_length is added to the radius of the buffer.
    @return: float
        study_radius
    """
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
    return max(distances) + qgis_radius


def create_buffer(name, radius):
    """
    Create a buffer shapefile which center corresponds to the study centroid. It's radius is computed by
    using the function compute_study_radius()
    """
    path_buffer = os.path.join(path_qgis_output, "{}.shp".format(name))
    processing.run("native:buffer",
                   {'INPUT': os.path.join(path_qgis_output, 'centroid_coordinates.shp'),
                    'DISTANCE': float(radius), 'SEGMENTS': 20, 'END_CAP_STYLE': 0, 'JOIN_STYLE': 0,
                    'MITER_LIMIT': 2,
                    'DISSOLVE': False,
                    'OUTPUT': path_buffer})


def extract_intersection(layer_dict, input_layer, intersect_layer, output_layer):
    """
    Extract features from BATIMENT.shp which intersect with "intersect_layer", create a new layer with these
    features and save it as a shapefile.
    Key function of the script. Allows to perform the selection extremely quickly without having to iterate over
    each building of the database which would take a tremendous amount of time
    @param layer_dict: dict
        topographical dictionary, see the function topographic_dict()
    @param intersect_layer: str
        path to intersect layer
    @param output_layer: str
        path to output layer
    """
    working_layer = QgsVectorLayer(input_layer,
                                   "", "ogr")
    processing.run("native:selectbylocation",
                   {'INPUT': working_layer,
                    'PREDICATE': [0],
                    'INTERSECT': os.path.join(path_qgis_output, intersect_layer + ".shp"),
                    'METHOD': 1})
    working_layer.selectedFeatures()
    layer_dict["bats"][2].selectedFeatures()
    processing.run("native:saveselectedfeatures",
                   {'INPUT': working_layer,
                    'OUTPUT': os.path.join(path_qgis_output, output_layer + ".shp")})


def assign_rugosity(rugo_layer):
    """
    Map CLC 18 zone to z0 rugosity value and saves new enhanced shapefile for postprocessing
    z0 values are taken from reference :
        ROUGHNESS LENGTH CLASSIFICATION OF CORINE LAND COVER CLASSES
        Julieta Silva et al. doi=10.1.1.608.2707
    @param rugo_layer: str
        path to input rugosity layer from CLC18
    """

    rugosity_zones = {
        # Continuous urban traffic
        "111": 1.2,
        # Broad-leaved forest, Coniferous forest, Mixed forest
        "311": 0.75, "312": 0.75, "313": 0.75,
        # Green urban areas, Transitional woodland/shrub, Burnt areas
        "141": 0.6, "324": 0.6, "334": 0.6,
        # Discontinuous urban fabric, Construction sites, Industrial or commercial units,
        # Sport and leisure facilities, Port areas
        "112": 0.5, "133": 0.5, "121": 0.5, "142": 0.5, "123": 0.5,
        # Agro-forestry areas, Complex cultivation patterns, Land principally occupied by agriculture,
        # with significant areas of natural vegetation
        "242": 0.3, "243": 0.3, "244": 0.3,
        # Annual crops associated with permanent crops, Fruit trees and berry plantations, Vineyard, Olive groves
        "241": 0.1, "221": 0.1, "222": 0.1, "223": 0.1,
        # Road and rail networks and associated land
        "122": 0.075,
        # Non-irrigated arable land, Permanently irrigated land, Rice fields, Salt marshes
        "211": 0.05, "212": 0.05, "213": 0.05, "411": 0.05, "421": 0.05,
        # Sclerophylous vegetation, Moors and heathland, Natural grassland, Pastures
        "321": 0.03, "322": 0.03, "323": 0.03, "231": 0.03,
        # Dump sites, Mineral extraction sites, Airports, Bare rock, Sparsely vegetated areas
        "131": 0.005, "132": 0.005, "124": 0.005, "332": 0.005, "333": 0.005,
        # Glaciers and perpetual snow
        "335": 0.001,
        # Peatbogs, Salines, Intertidal flats
        "422": 0.0005, "412": 0.0005, "423": 0.0005,
        # Beaches, dunes, and sand plains
        "331": 0.0003,
        # Water courses, Water bodies, Coastal lagoons, Estuaries, Sea and ocean
        "511": 0.0, "512": 0.0, "523": 0.0, "522": 0.0, "521": 0.0,
    }

    rug_shp = gpd.read_file(rugo_layer)

    rug_shp['rugosity'] = rug_shp['Code_18'].apply(lambda c: rugosity_zones[str(c)])

    rug_shp.to_file(os.path.join(path_qgis_output, 'rugosity_new.shp'))


def rasterize():
    """
    Convert a shapefile (rugosity.shp) to a tif file.
    """
    # In order to perform this conversion, qgis needs a bounding box of the object to rasterize. This bounding box,
    # which is a square, is represented by four values (x_min, x_max, y_min, y_max).
    layer = QgsVectorLayer(os.path.join(path_qgis_output, "rugosity_buffer_tif.shp"), "", "ogr")
    iter = layer.getFeatures()
    for feature in iter:
        extent_string = feature.geometry().boundingBox().toString()
        x_min, y_min, x_max, y_max = re.split(',|:', extent_string)

    # Call of Qgis algorithm
    # Caution: If you happen to work with a new shapefile containing data relative to the
    # rugosity (i.e a new rugosity.shp), you need to manualy create a new feature "CODE_CLC" by converting the
    # rugosity, which is a string, to an integer
    Processing.initialize()
    processing.run("gdal:rasterize",
                   {'INPUT': os.path.join(path_qgis_output, "rugosity.shp"),
                    'FIELD': 'CODE_CLC', 'BURN': 0, 'UNITS': 0, 'WIDTH': 1000, 'HEIGHT': 1000,
                    'EXTENT': "{},{},{},{} [EPSG:2154]".format(x_min, x_max, y_min, y_max),
                    'NODATA': 0, 'OPTIONS': '', 'DATA_TYPE': 5, 'INIT': None, 'INVERT': False, 'EXTRA': '',
                    'OUTPUT': os.path.join(path_data_run, "rugosity.tif")})

    # processing.run("gdal:rasterize",
    #                {'INPUT': os.path.join(path_qgis_output, "rugosity.shp"),
    #                 'FIELD': 'CODE_18', 'BURN': 0, 'UNITS': 0, 'WIDTH': 1000, 'HEIGHT': 1000,
    #                 'EXTENT': "{},{},{},{} [EPSG:2154]".format(x_min, x_max, y_min, y_max),
    #                 'NODATA': 0, 'OPTIONS': '', 'DATA_TYPE': 5, 'INIT': None, 'INVERT': False, 'EXTRA': '',
    #                 'OUTPUT': os.path.join(path_data_run, "rugosity.tif")})

