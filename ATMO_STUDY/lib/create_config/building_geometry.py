#!/usr/bin/env python
# -*- coding: utf-8 -*-

"""
Module defining the Geometry class
"""

# Useful modules
from math import sqrt
from pathlib import Path

import numpy as np
import salome
from salome.geom import geomBuilder
from salome.smesh import smeshBuilder

from shapefile_reader import origin

# Authorship information
__author__ = "Ruben Persicot"
__credits__ = ["Antoine Brichot, Benoît Cuilhé, Ruben Persicot"]
__license__ = "Not defined"
__version__ = "1.0"
__maintainer__ = "Ruben Persicot"
__email__ = "antoine.brichot@windmyroof.com"
__status__ = "Production"
__all__ = "Geometry"

# Paths
auto_config_path = Path.cwd()
resources_path = Path(Path(auto_config_path).parents[1], "MESH")
mesh_tetra_path = Path(resources_path, "mesh_tetra")
geometry_path = Path(resources_path, "geometry")

# SALOME initialisation
salome.salome_init()
geompy = geomBuilder.New()
gg = salome.ImportComponentGUI("GEOM")
smesh = smeshBuilder.New()

# IO : Group containing the lateral face of the cylinder
# TOP : Group containing the top of the fluid domain
# GROUND : Group containing the bottom of the fluid domain
# ROOF : Group containing the top face of each box
# WALLS : Group containing the lateral faces of each box
# GROUP_NAMES = ["IO", "TOP", "GROUND", "ROOF", "WALLS"]
GROUP_NAMES = ["IO", "TOP", "GROUND", "ROOF", "STAR_ROOF", "WALLS", "STAR_WALLS"]


class Geometry:
    def __init__(self, buildings, name):
        self.buildings = buildings
        self.name = name
        self.groups = []
        self.cut = self._make_cut()

    def _cylinder_properties(self):
        """
        Compute and returns the cylinder position and dimensions. These values depend on the position and dimensions of
        the boxes and are computed according to the Best Practice Guidelines (BPG) for atmospheric studies.
        """
        # Base coordinates: The center of the cylinder must be the center of the study in Code_Saturne
        x_cyl = 0
        y_cyl = 0
        z_cyl = 0
        # Height computed according to the BPG
        max_height = max([building.height for building in self.buildings])
        print(max_height)
        cylinder_height = 6 * max_height
        # Radius computed according to the BPG
        all_x = np.array([])
        all_y = np.array([])
        for building in self.buildings:
            all_x = np.concatenate((all_x, building.x_coord))
            all_y = np.concatenate((all_y, building.y_coord))
        cylinder_radius = 15 * max_height + max([sqrt(xi ** 2 + yi ** 2) for xi, yi in zip(all_x, all_y)])
        print(cylinder_radius)
        return x_cyl, y_cyl, z_cyl, cylinder_height, cylinder_radius

    def _make_cylinder(self):
        """
        Create and return a cylinder based on its position and dimensions. These values come from
        the _cylinder_properties method
        """
        x_cyl, y_cyl, z_cyl, cylinder_height, cylinder_radius = self._cylinder_properties()
        vertex_bot_center = geompy.MakeVertex(x_cyl, y_cyl, z_cyl)
        vertex_top_center = geompy.MakeVertex(x_cyl, y_cyl, z_cyl + 1)
        vector_cylinder = geompy.MakeVector(vertex_bot_center, vertex_top_center)
        return geompy.MakeCylinder(vertex_bot_center, vector_cylinder, cylinder_radius, cylinder_height)

    def _make_compound(self):
        """
        Create every building located in the buildings attribute and aggregate them into a list.
        Return the district
        """
        district = []
        for building in self.buildings:
            base_vertices = [geompy.MakeVertex(x, y, 0) for (x, y) in zip(building.x_coord, building.y_coord)]
            exterior_curve = geompy.MakePolyline(base_vertices, True)
            bottom_face = geompy.MakeFaceWires([exterior_curve], 1)
            if len(building.hole_points) != 0:
                hole_faces = []
                for hole in building.hole_points:
                    hole_x_coord = [hole[i][0] - origin[0] for i in range(len(hole))]
                    hole_y_coord = [hole[i][1] - origin[1] for i in range(len(hole))]
                    hole_vertices = [geompy.MakeVertex(x, y, 0) for (x, y) in zip(hole_x_coord, hole_y_coord)]
                    hole_curve = geompy.MakePolyline(hole_vertices, True)
                    hole_face = geompy.MakeFaceWires([hole_curve], 1)
                    hole_faces.append(hole_face)
                holes_coumpound = geompy.MakeCompound(hole_faces)
                bottom_face = geompy.MakeCut(bottom_face, holes_coumpound)
            OZ = geompy.MakeVectorDXDYDZ(0, 0, 1)
            district.append(geompy.MakePrismVecH(bottom_face, OZ, building.height))
        return geompy.MakeCompound(district)

    def _make_cut(self):
        """
        Perform and return cut. This object represents the fluid domain surrounding the studied area.
        """
        # Create compound and cylinder
        compound = self._make_compound()
        cylinder = self._make_cylinder()
        # Cut
        cut = geompy.MakeCut(cylinder, compound)
        cut = geompy.MakeCompound(cut)
        # Display
        geompy.addToStudy(compound, "buildings")
        geompy.addToStudy(cut, "cut")
        return cut

    def _create_group(self, group_name, group_face):
        group = geompy.CreateGroup(self.cut, geompy.ShapeType["FACE"])
        if type(group_face) != list:
            geompy.UnionList(group, [group_face])
        else:
            geompy.UnionList(group, group_face)
        geompy.addToStudyInFather(self.cut, group, group_name)
        self.groups.append(group)

    def create_groups(self):
        max_height = max([building.height for building in self.buildings])
        *_, cylinder_height, cylinder_radius = self._cylinder_properties()
        # IO
        io_face = geompy.GetFaceNearPoint(self.cut,
                                          geompy.MakeVertex(cylinder_radius, cylinder_radius, cylinder_height / 2))
        # TOP
        top_face = geompy.GetFaceNearPoint(self.cut, geompy.MakeVertex(0, 0, cylinder_height))
        # GROUND
        ground_face = geompy.GetFaceNearPoint(self.cut, geompy.MakeVertex(cylinder_radius - max_height, 0, 0))
        # ROOF
        building_roof_center = [building.roof_center for building in self.buildings if building.star_bool == False]
        roof_faces = [geompy.GetFaceNearPoint(self.cut, roof_center) for roof_center in building_roof_center]
        # STAR ROOF
        star_building_roof_center = [building.roof_center for building in self.buildings if building.star_bool == True]
        star_roof_faces = [geompy.GetFaceNearPoint(self.cut, roof_center) for roof_center in star_building_roof_center]
        # WALLS
        wall_faces = []
        star_wall_faces = []
        OZ = geompy.MakeVectorDXDYDZ(0, 0, 1)
        for building in self.buildings:
            if not building.star_bool:
                list_of_walls_centers = building.walls_centers
                for wall in list_of_walls_centers:
                    wall_face = geompy.GetFaceNearPoint(self.cut, wall)
                    normal_vector = geompy.GetNormal(wall_face)
                    # Check if the normal vector of the wall is normal to 0Z
                    # This prevents roofs from being added to the group "WALLS" i.e.
                    # its prevents faces from overlapping which would cause code_saturne to crash.
                    if geompy.DotProduct(normal_vector, OZ) == 0:
                        wall_faces.append(wall_face)
        # STAR WALLS
            else:
                list_of_walls_centers = building.walls_centers
                for wall in list_of_walls_centers:
                    wall_face = geompy.GetFaceNearPoint(self.cut, wall)
                    normal_vector = geompy.GetNormal(wall_face)
                    # Check if the normal vector of the wall is normal to 0Z
                    # This prevents roofs from being added to the group "WALLS" i.e.
                    # its prevents faces from overlapping which would cause code_saturne to crash.
                    if geompy.DotProduct(normal_vector, OZ) == 0:
                        star_wall_faces.append(wall_face)
        group_faces = [io_face, top_face, ground_face, roof_faces, star_roof_faces, wall_faces, star_wall_faces]

        # Naming
        for group_name, group_face in zip(GROUP_NAMES, group_faces):
            self._create_group(group_name, group_face)

    def get_groups(self):
        """
        Return the geometrical groups
        """
        return self.groups

    def exportXAO(self):
        """
        Export the geometry file to the xao format
        """
        xao_file_path = Path(geometry_path, "test.xao")
        geompy.ExportXAO(self.cut, self.groups, [], "author", str(xao_file_path))