import csv
import os
import sys

import geopy.distance
import processing
from qgis.analysis import QgsNativeAlgorithms
from qgis.core import QgsApplication, QgsVectorLayer, QgsCoordinateReferenceSystem

from extract_parameters import *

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


def write_coordinates_in_csv(coordinates, coordinates_name):
    """
    @param array: numpy array
        array of coordinates, please note that the first coordinate is the y-coordinate
        Example : array = np.array([[y0, x0]])
    @param file: csv file containing the coordinates stored in the array
    """
    csv_path = os.path.join(path_qgis_output, coordinates_name + ".csv")
    with open(csv_path, 'w', newline='') as csvfile:
        writer = csv.writer(csvfile, delimiter=';')
        writer.writerow(['lat(y)', 'long(x)'])
        writer.writerow([coordinates[0], coordinates[1]])


def shapefile_from_coordinates(coordinates, coordinates_name):
    """
    Create a shapefile made of points
    @param array: numpy array
        array containing points coordinates
    @param array_name: str
        name of the array
    @return: shapefile made of points stored in the input array.
    Its name is "array_name.shp"
    """

    csv_path = os.path.join(path_qgis_output, coordinates_name + ".csv")
    shapefile_path = os.path.join(path_qgis_output, coordinates_name + ".shp")
    write_coordinates_in_csv(coordinates, coordinates_name)
    processing.run("native:reprojectlayer",
                   {
                       'INPUT': 'delimitedtext://file://' + csv_path + '?type=csv&delimiter=;&maxFields=10000&detectTypes=yes&xField=long(x)&yField=lat(y)&crs=EPSG:4326&spatialIndex=yes&subsetIndex=no&watchFile=no',
                       'TARGET_CRS': QgsCoordinateReferenceSystem('IGNF:LAMB93'),
                       'OPERATION': '+proj=pipeline +step +proj=unitconvert +xy_in=deg +xy_out=rad +step +proj=lcc +lat_0=46.5 +lon_0=3 +lat_1=44 +lat_2=49 +x_0=700000 +y_0=6600000 +ellps=GRS80',
                       'OUTPUT': shapefile_path})


def study_buffer():
    """
    Create a buffer shapefile which center corresponds to the study centroid. It's radius is computed by
    using the function compute_study_radius()
    @return:
    """
    centroid = buildings_coordinates.sum(axis=0) / buildings_coordinates.shape[1]

    distances = [geopy.distance.geodesic(centroid, coordinates).km for coordinates in buildings_coordinates]
    study_radius = max(distances) + extra_buffer_length
    buffer_path = os.path.join(path_qgis_output, "buffer.shp")
    processing.run("native:buffer",
                   {'INPUT': os.path.join(path_qgis_output, 'centroid_coordinates.shp'),
                    'DISTANCE': float(study_radius), 'SEGMENTS': 20, 'END_CAP_STYLE': 0, 'JOIN_STYLE': 0,
                    'MITER_LIMIT': 2,
                    'DISSOLVE': False,
                    'OUTPUT': buffer_path})


def star_building_buffer(star_id):
    star_building_shp_name = "star_building_{}.shp".format(star_id)
    buffer_name = "star_building_{}_buffer.shp".format(star_id)
    shp_path = os.path.join(path_qgis_output, star_building_shp_name)
    buffer_path = os.path.join(path_qgis_output, buffer_name)
    processing.run("native:buffer",
                   {'INPUT': shp_path,
                    'DISTANCE': 2, 'SEGMENTS': 5, 'END_CAP_STYLE': 0, 'JOIN_STYLE': 0, 'MITER_LIMIT': 2,
                    'DISSOLVE': False, 'OUTPUT': buffer_path})


def dissolve_star_building_extension(star_id):
    extension_shp_name = "star_building_{}_extended.shp".format(star_id)
    shp_path = os.path.join(path_qgis_output, extension_shp_name)
    dissolved_shp_name = "star_building_{}.shp".format(star_id)
    dissolved_shp_path = os.path.join(path_qgis_output, dissolved_shp_name)
    processing.run("native:dissolve",
                   {'INPUT': shp_path,
                    'FIELD': [], 'OUTPUT': dissolved_shp_path})


def remove_star_buildings():
    # Merge star buildings
    star_building_name = "star_building_{}.shp"
    star_buildings_path = os.path.join(path_qgis_output, "star_buildings.shp")
    layers = [os.path.join(path_qgis_output, star_building_name.format(star_id)) for star_id in range(1, number_of_star_buildings + 1)]
    processing.run("native:mergevectorlayers", {
        'LAYERS': layers, 'CRS': None,
        'OUTPUT': star_buildings_path})

    # Remove star buildings
    study_buildings_path = os.path.join(path_qgis_output, "study_buildings.shp")
    non_star_buildings_path = os.path.join(path_qgis_output, "non_star_buildings.shp")
    processing.run("native:difference",
                   {'INPUT':  study_buildings_path ,
                    'OVERLAY': star_buildings_path,
                    'OUTPUT': non_star_buildings_path})


def extract_from_BATI(layer_dict, intersect_layer, output_layer):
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

