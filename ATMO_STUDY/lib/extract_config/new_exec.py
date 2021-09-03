# -*- coding: utf-8 -*-
"""
Created on Wed Mar 11 10:26:01 2020

@author: WIND my ROOF
"""
import os
from tools import *  # fonctions

## Chargement des couches vectorielles choisies depuis la base de donnée. Attention : / et pas \ pour le chargement des fichiers
layer_dict = {}

if bats_bool:
    layer_dict["bats"] = [os.path.join(path_data_topo, "BATI/BATIMENT.shp"), os.path.join(path_qgis_output, "bats.shp")]
if eau_bool:
    layer_dict["eau"] = [os.path.join(path_data_topo, "HYDROGRAPHIE/PLAN_D_EAU.shp"), os.path.join(path_qgis_output, "eau.shp")]
if cours_d_eau_bool:
    layer_dict["cours_d_eau"] = [os.path.join(path_data_topo, "HYDROGRAPHIE/COURS_D_EAU.shp"), os.path.join(path_qgis_output, "cours_d_eau.shp")]
if vege_bool:
    layer_dict["vege"] = [os.path.join(path_data_topo, "OCCUPATION_DU_SOL/ZONE_DE_VEGETATION.shp"), os.path.join(path_qgis_output, "vege.shp")]


for key in layer_dict.keys():
    layer_dict[key].append(load_vector_layer(layer_dict[key][0]))

# Ecriture des coodonnées du/des batiment(s) d'intérêt dans un csv
write_coordinates_in_csv(os.path.join(path_qgis_output, 'bats_coords.csv'))

## Chargement des coordonées du batiment d'intérêt + export en shp + reprojection dans le bon CRS
path_csv = os.path.join("file:///",path_qgis_output,"bats_coords.csv?encoding=%s&delimiter=%s&xField=%s&yField=%s&crs=%s" % ("UTF-8",";", "long(x)", "lat(y)","epsg:4326"))

bats_coords = load_vector_layer(path_csv, provider_name = "delimitedtext")


write_in_shp(bats_coords, os.path.join(path_qgis_output, 'bats_coords.shp'), False)


result = processing.run("qgis:reprojectlayer", {'INPUT': os.path.join(path_qgis_output, 'bats_coords.shp'),'TARGET_CRS':QgsCoordinateReferenceSystem('IGNF:LAMB93'),'OUTPUT':os.path.join(path_qgis_output, 'bats_coords_reprojected.shp')})

#####################################################################################################################
############################################ Calcul et export Barycentre ############################################
#####################################################################################################################

[x_barycentre, y_barycentre, absc, ordo] = compute_barycentre(os.path.join(path_qgis_output, 'bats_coords.csv'))

layer_bar = QgsVectorLayer('Point?crs=EPSG:4326', 'point', 'memory')
prov = layer_bar.dataProvider()
point = QgsPointXY(x_barycentre,y_barycentre)
feat = QgsFeature()
feat.setGeometry(QgsGeometry.fromPointXY(point))
prov.addFeatures([feat])
layer_bar.updateExtents()

processing.run("qgis:reprojectlayer", {'INPUT':layer_bar,'TARGET_CRS':QgsCoordinateReferenceSystem('IGNF:LAMB93'),'OUTPUT':os.path.join(path_qgis_output, 'barycentre_reprojected.shp')}) # cette fonction va écrire une couche shp dans le dossier de résultat il n'y a donc pas besoin de faire un writeAsVectorFormatV2 après

# print(compute_max_distance(x_barycentre, y_barycentre, absc, ordo))

rayon_domaine = study_radius + compute_max_distance(x_barycentre, y_barycentre, absc, ordo)#int(rayon_etude + compute_max_distance(absc, ordo, x_barycentre, y_barycentre))
# print(20*'-')
# print('rayon_domaine=', rayon_domaine)
# print(20*'-')


#####################################################################################################################
############################################           Tampon            ############################################
#####################################################################################################################

## Creation d'une zone tampon autour du batiment d'intérêt nomme batstar selectionné
# Sélection
batstar_path = os.path.join(path_qgis_output, 'batstar.shp')
buffer_path = os.path.join(path_qgis_output, 'buffer.shp')

processing.run('qgis:selectbylocation', {'INPUT':layer_dict["bats"][2], 'PREDICATE':[0], 'INTERSECT':os.path.join(path_qgis_output, 'barycentre_reprojected.shp'), 'METHOD': 0})
#processing.run('qgis:selectbylocation', {'INPUT':layer_bar, 'PREDICATE':[0], 'INTERSECT':layer_bar, 'METHOD': 0})
selection=layer_dict["bats"][2].selectedFeatures()

write_in_shp(layer_dict["bats"][2], batstar_path, True)

batstar_selected = QgsVectorLayer(batstar_path, '', 'ogr') #besoin d un nom different de batstar ???


processing.run("qgis:buffer", {'INPUT':os.path.join(path_qgis_output, 'barycentre_reprojected.shp'),'DISTANCE':rayon_domaine,'SEGMENTS':20,'END_CAP_STYLE':0,'JOIN_STYLE':0,'MITER_LIMIT':2,'DISSOLVE':False,'OUTPUT':buffer_path})
#processing.run("qgis:buffer", {'INPUT':'D:/bcuilhe/batstar.shp','DISTANCE':10,'SEGMENTS':20,'END_CAP_STYLE':0,'JOIN_STYLE':0,'MITER_LIMIT':2,'DISSOLVE':False,'OUTPUT':buffer_path})
buffer = load_vector_layer(buffer_path)

## Relimitation des shapefiles sur le tampon et chargement des nouveaux shapefiles
for key in layer_dict.keys():
    relimit_buffer(layer_dict[key][0], buffer_path, layer_dict[key][1])

print(layer_dict)
# When your script is complete, call exitQgis() to remove the provider and
# layer registries from memory
qgs.exitQgis()