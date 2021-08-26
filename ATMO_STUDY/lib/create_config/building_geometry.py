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

# IO : Group containing the lateral face of the cylinder
# TOP : Group containing the top of the fluid domain
# GROUND : Group containing the bottom of the fluid domain
# ROOF : Group containing the top face of each box
# WALLS : Group containing the lateral faces of each box
GROUP_NAMES = ["IO", "TOP", "GROUND", "ROOF", "WALLS"]
#GROUP_NAMES = ["IO", "TOP", "GROUND", "ROOF"]
#GROUP_NAMES = ["IO", "TOP", "GROUND"]


class Geometry:
    def __init__(self, buildings, name):
        self.buildings = buildings
        self.name = name
        self.groups = []
        self.cut = self._make_cut()

    def _cylinder_properties(self):
        """
        Compute and returns the cylinder position and dimensions. These values depend on the position and dimensions of
        the boxes
        """
        x_cyl = 0#sum(building.center_x for building in self.buildings) / len(self.buildings)
        y_cyl = 0#sum(building.center_y for building in self.buildings) / len(self.buildings)
        z_cyl = 0
        max_height = max([building.height for building in self.buildings])
        cylinder_height = 6 * max_height # Should be 6...
        all_x = np.array([])
        all_y = np.array([])
        for building in self.buildings:
            all_x = np.concatenate((all_x, building.x))
            all_y = np.concatenate((all_y, building.y))
        cylinder_radius = 15*max_height + max([sqrt(xi ** 2 + yi ** 2) for xi, yi in zip(all_x, all_y)])
        return x_cyl, y_cyl, z_cyl, cylinder_height, cylinder_radius

    def _make_cylinder(self):
        """
        Create and return a cylinder based on its position and dimensions. These values come from
        the get_cylinder_properties method
        """
        x_cyl, y_cyl, z_cyl, cylinder_height, cylinder_radius = self._cylinder_properties()
        vertex_bot_center = geompy.MakeVertex(x_cyl, y_cyl, z_cyl)
        vertex_top_center = geompy.MakeVertex(x_cyl, y_cyl, z_cyl + 1)
        vector_cylinder = geompy.MakeVector(vertex_bot_center, vertex_top_center)
        return geompy.MakeCylinder(vertex_bot_center, vector_cylinder, cylinder_radius, cylinder_height)

    def _make_compound(self):
        salome_boxes = [building.make_building() for building in self.buildings]
        return geompy.MakeCompound(salome_boxes)

    def _make_cut(self):
        """
        Perform and return cut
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
        io_face = geompy.GetFaceNearPoint(self.cut,
                                          geompy.MakeVertex(cylinder_radius, cylinder_radius, cylinder_height / 2))
        top_face = geompy.GetFaceNearPoint(self.cut, geompy.MakeVertex(0, 0, cylinder_height))
        ground_face = geompy.GetFaceNearPoint(self.cut, geompy.MakeVertex(cylinder_radius - max_height, 0, 0))
        roof_faces = [geompy.GetFaceNearPoint(self.cut, building.roof_center()) for building in self.buildings]
        wall_faces = []
        for building in self.buildings:
            list_of_walls_centers = building.walls_centers
            for wall in list_of_walls_centers:
                wall_faces.append(geompy.GetFaceNearPoint(self.cut, wall))
        group_faces = [io_face, top_face, ground_face, roof_faces, wall_faces]
        #group_faces = [io_face, top_face, ground_face, roof_faces]
        #group_faces = [io_face, top_face, ground_face]
        for group_name, group_face in zip(GROUP_NAMES, group_faces):
            self._create_group(group_name, group_face)
