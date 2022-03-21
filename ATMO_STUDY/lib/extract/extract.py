#!/usr/bin/env python
# -*- coding: utf-8 -*-

"""
PyQgis script
"""

# Authorship information
__author__ = "Ruben Persicot"
__credits__ = ["Antoine Brichot, Benoît Cuilhé, Ruben Persicot"]
__license__ = "Not defined"
__version__ = "1.0"
__maintainer__ = "Antoine Brichot"
__email__ = "antoine.brichot@windmyroof.com"
__status__ = "Production"

import os.path

from extract_tools import *


def extract():
    # # Extract database
    extract_data_base()

    # Gather topographic data and create a dictionary of layers
    layer_dict = topographic_dict()

    # # Create buildings coordinates
    shapefile_from_coordinates(buildings_coordinates, "star_coordinates")

    # Compute and create study centroid
    x, y = compute_study_centroid()
    centroid_coordinates = np.array([[x, y]])
    shapefile_from_coordinates(centroid_coordinates, "centroid_coordinates")

    # Create buffer
    radius = compute_qgis_radius()
    create_buffer("buildings_buffer", radius)
    create_buffer("rugosity_buffer", 15 * radius)
    create_buffer("rugosity_buffer_tif", 5 * radius)

    # Recover study buildings
    extract_intersection(layer_dict,
                         os.path.join(path_data_topo, "BATI/BATIMENT.shp"),
                         "buildings_buffer",
                         "study_buildings")

    # Recover study buildings
    extract_intersection(layer_dict,
                         os.path.join(path_data_topo, "BATI/RESERVOIR.shp"),
                         "buildings_buffer",
                         "study_reservoirs")

    # Recover star buildings
    extract_intersection(layer_dict,
                         os.path.join(path_data_topo, "BATI/BATIMENT.shp"),
                         "star_coordinates",
                         "star_buildings")

    # Recover local rugosity
    extract_intersection(layer_dict,
                         os.path.join(path_rugosity, "CLC18_FR.shp"),
                         "rugosity_buffer",
                         "rugosity")


    # extract_intersection(layer_dict,
    #                      os.path.join(path_rugosity, "EUROPE", "a0000000b.gdbtable"),
    #                      "rugosity_buffer",
    #                      "rugosity")

    # Conversion from shapefile to tiff
    rasterize()

    # assign_rugosity(os.path.join(path_qgis_output, 'rugosity.shp'))


if __name__ == "__main__":
    extract()
