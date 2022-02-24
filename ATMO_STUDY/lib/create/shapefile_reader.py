#!/usr/bin/env python
# -*- coding: utf-8 -*-

"""
This module is designed to read a shapefile and extract some relevant data.
"""

import shapefile
from shapely.geometry import shape
from shapely.ops import unary_union
from create_parameters import *

# Authorship information
__author__ = "Ruben Persicot"
__credits__ = ["Antoine Brichot, Benoît Cuilhé, Ruben Persicot"]
__license__ = "Not defined"
__version__ = "1.0"
__maintainer__ = "Ruben Persicot"
__email__ = "antoine.brichot@windmyroof.com"
__status__ = "Production"


def read_shapefile(file: str):
    """
    Read a shapefile and return data relative to each building
    @param file: str
        The name of the shapefile located in WIND_MY_STUDY/ATMO_STUDY/MESH/shapefile/
    @return:
    features: List containing the data of each building
    shapefile_coords: Tuple containing the base coordinates of each building. The first element is a tuple of exterior points.
    The second element is a tuple of interior points. It is empty if the building does not have holes. Otherwise, this
    tuple contains a tuple for each hole.
    Example: interior_points = [[(hole_1_point_1),...,(hole_1_point_L1)],...,[(hole_n_point_1),...,(hole_n_point_Ln)]]
    centroids: List containing the centroid of each building
    """
    shapes = shapefile.Reader(str(Path(shapefile_path, file)))
    features = shapes.shapeRecords()
    shapefile_coords = []
    centroids = []
    for feature in features:
        building = feature.shape.__geo_interface__
        shp_geom = shape(building)
        if shp_geom.type == 'Polygon':
            exterior_coords = shp_geom.exterior.coords[:]
            interior_coords = []
            for interior in shp_geom.interiors:
                interior_coords.append(interior.coords[:])
            shapefile_coords.append([exterior_coords, interior_coords])
            # The method representative_point() is extremely convenient for the class "Building" defined in building.py.
            # It allows to get a point within a given polygon no matter if it is concave or not.
            centroid = shp_geom.representative_point()
            centroids.append([centroid.x, centroid.y])
    return features, shapefile_coords, centroids


def get_origin(file="centroid_coordinates.shp"):
    """
    Open a shapefile and return its barycenter
    @param file: str
        Name of the shapefile located in WIND_MY_STUDY/ATMO_STUDY/MESH/shapefile/
    @return: List containing the x,y coordinates of the barycenter
    """
    if computation_mode == "study":
        return [0, 0]
    else:
        shapes = shapefile.Reader(str(Path(shapefile_path, file)))
        features = shapes.shapeRecords()
        for feature in features:
            building = feature.shape.__geo_interface__
            shp_geom = shape(building)
            if shp_geom.type == 'Point':
                return [shp_geom.x, shp_geom.y]
            else:
                return "Error: the shapefile describing the centroid of the domain is invalid"


def get_star_ids(file="star_buildings.shp"):
    """
    Open a shapefile and return a list containing the ids of each building represented in the file.
    In practice, this function is used to collect the ids of all star-buildings i.e. buildings of interest.
    @param file: str
        Name of the shapefile located in WIND_MY_STUDY/ATMO_STUDY/MESH/shapefile/
    @return: List of strings. Each string is the id of a building
    Ex : 'BATIMENT0000000247331496'
    """
    shapes = shapefile.Reader(str(Path(shapefile_path, file)))
    features = shapes.shapeRecords()
    print(features)
    number_of_star_buildings = len(features)
    print(number_of_star_buildings)
    star_ids = []
    for j in range(number_of_star_buildings):
        star_ids.append(features[j].record[0])
    print(star_ids)
    return star_ids


def get_star_ids_hamburg(file="star_buildings.shp"):
    """
    Open a shapefile and return a list containing the ids of each building represented in the file.
    In practice, this function is used to collect the ids of all star-buildings i.e. buildings of interest.
    @param file: str
        Name of the shapefile located in WIND_MY_STUDY/ATMO_STUDY/MESH/shapefile/
    @return: List of strings. Each string is the id of a building
    Ex : 'BATIMENT0000000247331496'
    """
    shapes = shapefile.Reader(str(Path(shapefile_path, file)))
    features = shapes.shapeRecords()
    print(features)
    number_of_star_buildings = len(features)
    print(number_of_star_buildings)
    star_ids = []
    for j in range(number_of_star_buildings):
        star_ids.append(round(features[j].record[0], 6))
    print(star_ids)
    return star_ids

