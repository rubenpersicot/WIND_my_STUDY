#!/usr/bin/env python
# -*- coding: utf-8 -*-

"""
Add module description
"""

import geopandas as gpd
from shapely.ops import unary_union

# Authorship information
__author__ = "Antoine Brichot"
__credits__ = ["Antoine Brichot, Benoît Cuilhé, Ruben Persicot"]
__license__ = "Not defined"
__version__ = "1.0"
__maintainer__ = "Ruben Persicot"
__email__ = "antoine.brichot@windmyroof.com"
__status__ = "Production"


def import_shapefile(path):
    # import shapefile using geopandas
    sjer_plot_locations = gpd.read_file(path)

    # create right dataset for geometry reconstruction
    # La colonne des coordonnées des batiments DOIT ETRE APPELEE 'geometry' pour que l'export en shp
    # (via la fonction to_file) se passe bien
    columns = ['BAT_ID', 'geometry', 'BAT_HAUTEUR', 'Z_SOL']
    bat = gpd.GeoDataFrame(index=range(len(sjer_plot_locations.geometry[:])), columns=columns)

    for i in range(len(sjer_plot_locations.geometry[:])):
        bat.at[i, 'BAT_ID'] = sjer_plot_locations.ID[i]
        bat.at[i, 'BAT_HAUTEUR'] = sjer_plot_locations.HAUTEUR[i]
        bat.at[i, 'Z_SOL'] = sjer_plot_locations.Z_MIN_SOL[i]
        bat.at[i, 'geometry'] = sjer_plot_locations.geometry[i]

    return bat, sjer_plot_locations


bat, sjer = import_shapefile('/home/windmyroof/salome_shp/lglr.shp')

n_bats = [i for i in range(len(bat.index))]

# cleaning geometry

u = unary_union([bat.at[i, 'geometry'] for i in range(len(bat.index)) if i in n_bats])
poly_u = u.convex_hull
poly_u_simple = poly_u.simplify(3)


bat.to_file('/home/windmyroof/salome_shp/lglrcleaned.shp')


