from extract_parameters import *
from extract_tools import *
from math import radians, cos, sin, asin, sqrt


def extract():
    # Gather topographic data and create a dictionary of layers
    layer_dict = topographic_dict()

    # Compute and create study centroid
    centroid_coordinates = buildings_coordinates.sum(axis=0) / buildings_coordinates.shape[1]
    shapefile_from_coordinates(centroid_coordinates, "centroid_coordinates")

    # Create buffer
    study_buffer()

    # Recover study buildings
    extract_from_BATI(layer_dict, "buffer", "study_buildings")

    for star_id, coordinates in enumerate(buildings_coordinates, 1):
        # Create a csv and a shp file for each star building's centroid
        coordinates_name = "star_building_{}_centroid".format(star_id)
        shapefile_from_coordinates(coordinates, coordinates_name)

        # Create a shapefile for each star building
        extract_from_BATI(layer_dict,
                          "star_building_{}_centroid".format(star_id),
                          "star_building_{}".format(star_id))

        # Create a buffer around each star building
        star_building_buffer(star_id)

        # Create extension
        extract_from_BATI(layer_dict,
                          "star_building_{}_buffer".format(star_id),
                          "star_building_{}_extended".format(star_id))

        # Dissolve building within extension
        dissolve_star_building_extension(star_id)

    # Remove star buildings from  study buildings
    remove_star_buildings()

    print("ok")


if __name__ == "__main__":
    extract()
