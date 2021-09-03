# #!/usr/bin/env python
# # -*- coding: utf-8 -*-
#
# """
# PyQgis script
# """
#
# # Authorship information
# __author__ = "Ruben Persicot"
# __credits__ = ["Antoine Brichot, Benoît Cuilhé, Ruben Persicot"]
# __license__ = "Not defined"
# __version__ = "1.0"
# __maintainer__ = "Ruben Persicot"
# __email__ = "antoine.brichot@windmyroof.com"
# __status__ = "Production"
#
# import os
# from tools import *
#
# # Load vector layers from the database
# layer_dict = {}
# if buildings_bool:
#     layer_dict["bats"] = [os.path.join(path_data_topo, "BATI/BATIMENT.shp"), os.path.join(path_qgis_output, "bats.shp")]
# if water_bool:
#     layer_dict["eau"] = [os.path.join(path_data_topo, "HYDROGRAPHIE/PLAN_D_EAU.shp"),
#                          os.path.join(path_qgis_output, "eau.shp")]
# if watercourse_bool:
#     layer_dict["cours_d_eau"] = [os.path.join(path_data_topo, "HYDROGRAPHIE/COURS_D_EAU.shp"),
#                                  os.path.join(path_qgis_output, "cours_d_eau.shp")]
# if vegetation_bool:
#     layer_dict["vege"] = [os.path.join(path_data_topo, "OCCUPATION_DU_SOL/ZONE_DE_VEGETATION.shp"),
#                           os.path.join(path_qgis_output, "vege.shp")]
#
# for key in layer_dict.keys():
#     layer_dict[key].append(load_vector_layer(layer_dict[key][0]))
#
# # Write coordinates of the building(s) in a csv file
# write_coordinates_in_csv(os.path.join(path_qgis_output, 'bats_coords.csv'))
# # Load data of the studied building, project its coordinate in the right coordinate reference system and
# # export it as a shapefile format
# path_csv = os.path.join("file:///", path_qgis_output,
#                         "bats_coords.csv?encoding=%s&delimiter=%s&xField=%s&yField=%s&crs=%s" % (
#                             "UTF-8", ";", "long(x)", "lat(y)", "epsg:4326"))
# bats_coords = load_vector_layer(path_csv, provider_name="delimitedtext")
# write_in_shp(bats_coords, os.path.join(path_qgis_output, 'bats_coords.shp'), False)
# result = processing.run("qgis:reprojectlayer", {'INPUT': os.path.join(path_qgis_output, 'bats_coords.csv'),
#                                                 'TARGET_CRS': QgsCoordinateReferenceSystem('IGNF:LAMB93'),
#                                                 'OUTPUT': os.path.join(path_qgis_output,
#                                                                        'bats_coords_reprojected.shp')})
# # Computation of the barycenter
# [x_barycentre, y_barycentre, x2, y2] = compute_barycentre(os.path.join(path_qgis_output, 'bats_coords.csv'))
# layer_bar = QgsVectorLayer('Point?crs=EPSG:4326', 'point', 'memory')
# prov = layer_bar.dataProvider()
# point = QgsPointXY(x_barycentre, y_barycentre)
# feat = QgsFeature()
# feat.setGeometry(QgsGeometry.fromPointXY(point))
# prov.addFeatures([feat])
# layer_bar.updateExtents()
# processing.run("qgis:reprojectlayer", {'INPUT': layer_bar, 'TARGET_CRS': QgsCoordinateReferenceSystem('IGNF:LAMB93'),
#                                        'OUTPUT': os.path.join(path_qgis_output,
#                                                               'barycentre_reprojected.shp')})
#
# domain_radius = study_radius #+ compute_max_distance(x_barycentre, y_barycentre, x2, y2)
#
# # Buffer management
# # Creation of a buffer zone around the studied building named batstar
# batstar_path = os.path.join(path_qgis_output, 'batstar.shp')
# buffer_path = os.path.join(path_qgis_output, 'buffer.shp')
#
# processing.run('qgis:selectbylocation', {'INPUT': layer_dict["bats"][2], 'PREDICATE': [0],
#                                          'INTERSECT': os.path.join(path_qgis_output, 'barycentre_reprojected.shp'),
#                                          'METHOD': 0})
# selection = layer_dict["bats"][2].selectedFeatures()
#
# write_in_shp(layer_dict["bats"][2], batstar_path, True)
#
# batstar_selected = QgsVectorLayer(batstar_path, '', 'ogr')  # besoin d un nom different de batstar ???
#
# processing.run("qgis:buffer",
#                {'INPUT': os.path.join(path_qgis_output, 'barycentre_reprojected.shp'), 'DISTANCE': domain_radius,
#                 'SEGMENTS': 20, 'END_CAP_STYLE': 0, 'JOIN_STYLE': 0, 'MITER_LIMIT': 2, 'DISSOLVE': False,
#                 'OUTPUT': buffer_path})
# buffer = load_vector_layer(buffer_path)
#
# ## Relimitation of shapefiles on the buffer and loading of the new shapefiles
# for key in layer_dict.keys():
#     relimit_buffer(layer_dict[key][0], buffer_path, layer_dict[key][1])
#
# qgs.exitQgis()

# !/usr/bin/env python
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

import os
from tools import *

# Build a dictionary of paths
# Example : layer_dict = { 'bats': [path_to_database, path_to_shapefile],
#                           'eau': [path_to_database, path_to_shapefile]}
layer_dict = {}
if buildings_bool:
    layer_dict["bats"] = [os.path.join(path_data_topo, "BATI/BATIMENT.shp"), os.path.join(path_qgis_output, "bats.shp")]
if water_bool:
    layer_dict["eau"] = [os.path.join(path_data_topo, "HYDROGRAPHIE/PLAN_D_EAU.shp"),
                         os.path.join(path_qgis_output, "eau.shp")]
if watercourse_bool:
    layer_dict["cours_d_eau"] = [os.path.join(path_data_topo, "HYDROGRAPHIE/COURS_D_EAU.shp"),
                                 os.path.join(path_qgis_output, "cours_d_eau.shp")]
if vegetation_bool:
    layer_dict["vege"] = [os.path.join(path_data_topo, "OCCUPATION_DU_SOL/ZONE_DE_VEGETATION.shp"),
                          os.path.join(path_qgis_output, "vege.shp")]

# Associate a vector layer to each key of the dictionary
# Example : layer_dict = { 'bats': [path_to_database, path_to_shapefile, <QgsVectorLayer: '' (ogr)> ],
#                           'eau': [path_to_database, path_to_shapefile, <QgsVectorLayer: '' (ogr)> ]}
for key in layer_dict.keys():
    layer_dict[key].append(load_vector_layer(layer_dict[key][0]))

# Write coordinates of the building(s) in a csv file
write_coordinates_in_csv(os.path.join(path_qgis_output, 'bats_coords.csv'))

# Load data of the studied building, project its coordinate in the right coordinate reference system and
# export it as a shapefile format
path_csv = os.path.join("file:///", path_qgis_output,
                        "bats_coords.csv?encoding=%s&delimiter=%s&xField=%s&yField=%s&crs=%s" % (
                            "UTF-8", ";", "long(x)", "lat(y)", "epsg:4326"))
print(path_csv)
bats_coords = load_vector_layer(path_csv, provider_name="delimitedtext")
write_in_shp(bats_coords, os.path.join(path_qgis_output, 'bats_coords.shp'), True)
result = processing.run("qgis:reprojectlayer", {'INPUT': os.path.join(path_qgis_output, 'bats_coords.csv'),
                                                'TARGET_CRS': QgsCoordinateReferenceSystem('IGNF:LAMB93'),
                                                'OUTPUT': os.path.join(path_qgis_output,
                                                                       'bats_coords_reprojected.shp')})

# Computation of the barycenter
[x_barycentre, y_barycentre, x_coord, y_coord] = compute_barycentre(os.path.join(path_qgis_output, 'bats_coords.csv'))
layer_bar = QgsVectorLayer('Point?crs=EPSG:4326', 'point', 'memory')
prov = layer_bar.dataProvider()
point = QgsPointXY(x_barycentre, y_barycentre)
feat = QgsFeature()
feat.setGeometry(QgsGeometry.fromPointXY(point))
prov.addFeatures([feat])
layer_bar.updateExtents()
processing.run("qgis:reprojectlayer", {'INPUT': layer_bar, 'TARGET_CRS': QgsCoordinateReferenceSystem('IGNF:LAMB93'),
                                       'OUTPUT': os.path.join(path_qgis_output,
                                                              'barycentre_reprojected.shp')})

domain_radius = study_radius + compute_max_distance(x_barycentre, y_barycentre, x_coord, y_coord)

# Buffer management
# Creation of a buffer zone around the studied building named batstar
batstar_path = os.path.join(path_qgis_output, 'batstar.shp')
buffer_path = os.path.join(path_qgis_output, 'buffer.shp')

#processing.run('qgis:selectbylocation', {'INPUT': layer_dict["bats"][2], 'PREDICATE': [1],
                                         # 'INTERSECT': os.path.join(path_qgis_output, 'bats_coords.shp'),
                                         # 'METHOD': 0})



processing.run("qgis:buffer",
               {'INPUT': os.path.join(path_qgis_output, 'barycentre_reprojected.shp'), 'DISTANCE': domain_radius,
                'SEGMENTS': 20, 'END_CAP_STYLE': 0, 'JOIN_STYLE': 0, 'MITER_LIMIT': 2, 'DISSOLVE': False,
                'OUTPUT': buffer_path})
buffer = load_vector_layer(buffer_path)

# Relimitation of shapefiles on the buffer and loading of the new shapefiles
for key in layer_dict.keys():
    relimit_buffer(layer_dict[key][0], buffer_path, layer_dict[key][1])

processing.run('qgis:selectbylocation', {'INPUT': layer_dict["bats"][2], 'PREDICATE': [0],
                                         'INTERSECT': os.path.join(path_qgis_output, 'barycentre_reprojected.shp'),
                                         'METHOD': 0})
selection = layer_dict["bats"][2].selectedFeatures()

write_in_shp(layer_dict["bats"][2], batstar_path, True)

batstar_selected = QgsVectorLayer(batstar_path, '', 'ogr')  # besoin d un nom different de batstar ???
# processing.run("native:selectbylocation", {'INPUT':'/home/wind/Ruben/WIND_my_STUDY/ATMO_STUDY/MESH/shapefile/bats.shp','PREDICATE':[1],'INTERSECT':'delimitedtext://file:///home/wind/Ruben/WIND_my_STUDY/ATMO_STUDY/MESH/shapefile/bats_coords.csv?type=csv&delimiter=;&maxFields=10000&detectTypes=yes&xField=long(x)&yField=lat(y)&crs=EPSG:4326&spatialIndex=yes&subsetIndex=no&watchFile=no','METHOD':0})
# selection = layer_dict["bats"][2].selectedFeatures()
# write_in_shp(layer_dict["bats"][2], batstar_path, True)
# batstar_selected = QgsVectorLayer(batstar_path, '', 'ogr')  # besoin d un nom different de batstar ???
qgs.exitQgis()
