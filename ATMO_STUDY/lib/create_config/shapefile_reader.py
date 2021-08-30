"""
Add module description
"""

from pathlib import Path
import shapefile
from shapely.geometry import Polygon, MultiPolygon, LineString, shape

# Authorship information
__author__ = "Ruben Persicot"
__credits__ = ["Antoine Brichot, Benoît Cuilhé, Ruben Persicot"]
__license__ = "Not defined"
__version__ = "1.0"
__maintainer__ = "Ruben Persicot"
__email__ = "antoine.brichot@windmyroof.com"
__status__ = "Production"

# Paths
current_path = Path.cwd()
ATMO_STUDY_path = Path(current_path).parents[1]
MESH_path = Path(ATMO_STUDY_path, "MESH")
shapefile_path = Path(MESH_path, "shapefile")


def read_shapefile(file: str):
    shapes = shapefile.Reader(str(Path(shapefile_path, file)))
    features = shapes.shapeRecords()
    shapefile_coords = []
    for feature in features:
        building = feature.shape.__geo_interface__
        shp_geom = shape(building)
        if shp_geom.type == 'Polygon':
            exterior_coords = shp_geom.exterior.coords[:]
            interior_coords = []
            for interior in shp_geom.interiors:
                interior_coords.append(interior.coords[:])
            shapefile_coords.append([exterior_coords, interior_coords])
    return shapefile_coords, features


def get_origin(file="barycentre_reprojected.shp"):
    shapes = shapefile.Reader(str(Path(shapefile_path, file)))
    features = shapes.shapeRecords()
    for feature in features:
        building = feature.shape.__geo_interface__
        shp_geom = shape(building)
        if shp_geom.type == 'Point':
            return [shp_geom.x, shp_geom.y]
        else:
            return "Error: the shapefile describing the centroid of the domain is invalid"


def get_star_ids(file="batstar.shp"):
    shapes = shapefile.Reader(str(Path(shapefile_path, file)))
    features = shapes.shapeRecords()
    number_of_star_buildings = len(features)
    star_ids = []
    for j in range(number_of_star_buildings):
        star_ids.append(features[j].record[0])
    return star_ids


origin = get_origin()
star_ids = get_star_ids()
