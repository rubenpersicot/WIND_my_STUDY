#!/usr/bin/env python
# -*- coding: utf-8 -*-

"""
Module defining the Geometry class
"""

# Useful modules
from math import sqrt
from pathlib import Path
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


def get_group_names():
    """Return a list containing the name of each group"""
    return GROUP_NAMES


class Geometry:
    """
    A class used to create a Geometry in SALOME

    SALOME is an open-source software that can be used to generate CAD models and mesh these models.
    Its Geometry interface allows to create CAD models.
    The Geometry class creates the geometry of a fluid domain around a set of buildings. Buildings are represented as
    boxes (for more information read the documentation of the box.py module). The fluid domain surrounding the boxes is
    created by cutting (boolean operation) the boxes from a cylinder. In order to respect the Best Practice Guidelines
    (BPG) to perform proper fluid simulations, the position and dimensions of the cylinder depend on the position and
    dimensions of the boxes.

    ...
    Attributes
    ----------
    boxes : Box
        A list of boxes, represent all the buildings
    name : str
        The name of the geometry
    groups :
        The groups of the geometry.
    cylinder :
        The cylinder/fluid domain surrounding the boxes
    cut :
        The cut

    Methods
    -------
    _get_cylinder_properties()
        Compute and returns the cylinder position and dimensions. These values depend on the position and dimensions of
        the boxes
    _make_cylinder()
        Create and return a cylinder based on its position and dimensions. These values come from
        the get_cylinder_properties method
    _make_cut()
        Perform and return cut
    _create_group()
        Create group
    create_groups()
        Create groups
    get_groups()
        Return the geometrical groups
    exportXAO()
        Export the geometry file to the xao format
    """

    def __init__(self, boxes, name):
        self.boxes = boxes
        self.name = name
        self.groups = []
        self.cylinder = self._make_cylinder()
        self.cut = self._make_cut()

    def _cylinder_properties(self):
        """
        Compute and returns the cylinder position and dimensions. These values depend on the position and dimensions of
        the boxes
        """
        x_cyl = sum(box.x_coord for box in self.boxes) / len(self.boxes)
        y_cyl = sum(box.y_coord for box in self.boxes) / len(self.boxes)
        z_cyl = min(box.z for box in self.boxes)
        cylinder_height = 6 * max([box.lz + box.z for box in self.boxes])
        cylinder_radius = 15 * max([sqrt((x_cyl - box.x_coord) ** 2 + (y_cyl - box.y_coord) ** 2) for box in self.boxes])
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
        cylinder = geompy.MakeCylinder(vertex_bot_center, vector_cylinder, cylinder_radius, cylinder_height)
        geompy.addToStudy(cylinder, "Cylinder")
        return cylinder

    def _make_cut(self):
        """
        Perform and return cut
        """
        # Creation of the buildings
        salome_boxes = [box.create_box() for box in self.boxes]
        piece = geompy.MakeCompound(salome_boxes)
        geompy.addToStudy(piece, "Buildings")
        # Cut
        cut = geompy.MakeCut(self.cylinder, piece)
        cut = geompy.MakeCompound(cut)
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
        *_, cylinder_height, cylinder_radius = self._cylinder_properties()
        io_face = geompy.GetFaceNearPoint(self.cut,
                                          geompy.MakeVertex(cylinder_radius, 0, cylinder_height / 2))
        top_face = geompy.GetFaceNearPoint(self.cut, geompy.MakeVertex(0, 0, cylinder_height))
        ground_face = geompy.GetFaceNearPoint(self.cut, geompy.MakeVertex(cylinder_radius - 1, 0, 0))
        roof_faces = [geompy.GetFaceNearPoint(self.cut, box.roof_center()) for box in self.boxes]
        wall_faces = []
        for box in self.boxes:
            list_of_walls_centers = box.walls_centers()
            for wall in list_of_walls_centers:
                wall_faces.append(geompy.GetFaceNearPoint(self.cut, wall))
        group_faces = [io_face, top_face, ground_face, roof_faces, wall_faces]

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
        xao_file_path = Path(geometry_path, self.name + ".xao")
        geompy.ExportXAO(self.cut, self.groups, [], "author", str(xao_file_path))
