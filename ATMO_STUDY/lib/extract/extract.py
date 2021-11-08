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
__maintainer__ = "Ruben Persicot"
__email__ = "antoine.brichot@windmyroof.com"
__status__ = "Production"

from extract_tools import *
# from data_management import *


def extract():
    # Extract database
    extract_data_base()

    # Gather topographic data and create a dictionary of layers
    layer_dict = topographic_dict()

    # Create buildings coordinates
    shapefile_from_coordinates(buildings_coordinates, "star_coordinates")

    # Compute and create study centroid
    x, y = compute_study_centroid()
    centroid_coordinates = np.array([[x, y]])
    shapefile_from_coordinates(centroid_coordinates, "centroid_coordinates")

    # Create buffer
    create_buffer()

    # Recover study buildings
    extract_from_BATI(layer_dict, "buffer", "study_buildings")

    # Recover star buildings
    extract_from_BATI(layer_dict, "star_coordinates", "star_buildings")

    # Delete extracted database
    # delete_data_base()


if __name__ == "__main__":
    extract()
