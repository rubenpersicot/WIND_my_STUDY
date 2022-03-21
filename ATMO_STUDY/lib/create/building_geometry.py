#!/usr/bin/env python
# -*- coding: utf-8 -*-

"""
Module defining the Geometry class
"""

# Useful modules
from math import sqrt

import numpy as np
import salome
from salome.geom import geomBuilder
from salome.smesh import smeshBuilder

from create_parameters import *

# Authorship information
__author__ = "Ruben Persicot"
__credits__ = ["Antoine Brichot, Benoît Cuilhé, Ruben Persicot"]
__license__ = "Not defined"
__version__ = "1.0"
__maintainer__ = "Ruben Persicot"
__email__ = "antoine.brichot@windmyroof.com"
__status__ = "Production"
__all__ = "Geometry"

# SALOME initialisation
salome.salome_init()
geompy = geomBuilder.New()
gg = salome.ImportComponentGUI("GEOM")
smesh = smeshBuilder.New()


class Geometry:
    """
    A class used to create a Geometry in SALOME
    SALOME is an open-source software that can be used to generate CAD models and mesh these models. Its Geometry
    interface allows to create CAD models. The Geometry class creates the geometry of a fluid domain around a set of
    buildings. Buildings are created thanks to the Building class (for more information read the documentation of the
    building.py module). The fluid domain surrounding the boxes is created by cutting (boolean operation) the boxes
    from a cylinder. In order to respect the Best Practice Guidelines (BPG) to perform proper fluid simulations,
    the position and dimensions of the cylinder depend on the position and dimensions of the boxes.
     ...
    Attributes
    ----------
    buildings: List of Buildings. For more information read the documentation of the building.py module
    name: str, name of the configuration
    Methods
    -------
    _cylinder_properties: List of floats. Compute and return the cylinder position and dimensions. These values depend
    on the position and dimensions of the boxes and are computed according to the Best Practice Guidelines (BPG) for
    atmospheric studies.
    make_cylinder: Create and return a cylinder based on its position and dimensions. These values come from
    the _cylinder_properties method
    make_compound: Create every building located in the buildings attribute and aggregate them into a list.
    Return the district
    make_cut: Perform and return cut. This object represents the fluid domain surrounding the studied area.
    create_group (deprecated) : Create a geometrical group with a given set of faces and a name.
    create_groups (deprecated) : Create every geometrical group making a complete geometry
    exportXAO (deprecated) : Export the geometry file to the xao format. The file is saved in WIND_MY_STUDY/ATMO_STUDY/MESH/geometry/
    meshing: Mesh the input geometry and export the mesh in the GMF format. The file is saved in
    WIND_MY_STUDY/ATMO_STUDY/MESH/mesh_tetra/
    """
    # IO : Group containing the lateral face of the fluid domain
    # TOP : Group containing the top of the fluid domain
    # GROUND : Group containing the bottom of the fluid domain
    # ROOF : Group containing the top face of non star-building
    # STAR_ROOF : Group containing the top face of star-buildings
    # WALLS : Group containing the lateral faces of non star-buildings
    # STAR_WALLS : Group containing the lateral faces of star-buildings
    # GROUP_NAMES = ["IO", "TOP", "GROUND", "ROOF", "STAR_ROOF", "WALLS", "STAR_WALLS"]  # deprecated
    cut = None

    def __init__(self, buildings, name):
        self.buildings = buildings
        self.name = name
        self.groups = []

    def cylinder_properties(self):
        """
        Compute and returns the cylinder position and dimensions. These values depend on the position and dimensions of
        the boxes and are computed according to the Best Practice Guidelines (BPG) for atmospheric studies.
        """
        # Base coordinates: The center of the cylinder must be the center of the study in Code_Saturne
        x_cyl = 0
        y_cyl = 0
        z_cyl = 0
        # Height computed according to the BPG i.e. the height of the fluid domain is six times bigger than the tallest
        # building modeled
        file = open("../../CASE_PREPRO/DATA/cylinder.txt", "w")
        max_height = max([building.height for building in self.buildings])
        file.write("max_height = " + str(max_height) + "\n")

        star_height = max([building.height for building in self.buildings if building.star_bool == 1])
        file.write("star_height = " + str(star_height) + "\n")

        coeff_height = 6

        if coeff_height * star_height < 2 * max_height:
            coeff_height = 2
            cylinder_height = coeff_height * max_height
        else:
            cylinder_height = coeff_height * star_height

        file.write("cylinder_height = " + str(cylinder_height) + "\n")

        # if max_height >= 25 and max_height < 75:
        #     coeff_height = -0.08 * max_height + 8
        # elif max_height > 75:
        #     coeff_height = 2
        #
        # cylinder_height = coeff_height * max_height

        # Radius computed according to the BPG. The minimum distance between the modeled district and the boarder of
        # the fluid domain should be fifteen times bigger than the height of the tallest building modeled. Yet,
        # later in the process, a mesh extrusion is performed in order to get clean elements on the lateral side of
        # the cylinder. That is why the cylinder radius is temporary set to be ten times bigger than the tallest
        # building modeled. Eventually the final radius is fifteen times bigger than the height of the tallest building
        # modeled.
        all_x = np.array([])
        all_y = np.array([])
        for building in self.buildings:
            all_x = np.concatenate((all_x, building.exterior_x))
            all_y = np.concatenate((all_y, building.exterior_y))
        district_radius = max([sqrt(xi ** 2 + yi ** 2) for xi, yi in zip(all_x, all_y)])

        coeff_radius = 10
        coeff_radius_big = 3

        if coeff_radius * star_height < coeff_radius_big * max_height:
            coeff_radius = coeff_radius_big
            cylinder_radius = coeff_radius * max_height + district_radius
        else:
            cylinder_radius = coeff_radius * star_height + district_radius

        # file.write("cylinder_radius = " + str(cylinder_radius) + "\n")

        # if max_height >= 25 and max_height < 75:
        #     coeff_radius = -0.08 * max_height + 8
        # elif max_height > 75:
        #     coeff_radius = 2
        #
        # cylinder_radius = coeff_radius * max_height + district_radius
        file.write("district_radius = " + str(district_radius) + "\n")
        file.write("salome_radius = " + str(cylinder_radius))
        file.close()
        return x_cyl, y_cyl, z_cyl, cylinder_height, cylinder_radius

    def make_cylinder(self):
        """
        Create and return a cylinder based on its position and dimensions. These values come from
        the cylinder_properties method
        """
        x_cyl, y_cyl, z_cyl, cylinder_height, cylinder_radius = self.cylinder_properties()
        vertex_bot_center = geompy.MakeVertex(x_cyl, y_cyl, z_cyl)
        vertex_top_center = geompy.MakeVertex(x_cyl, y_cyl, z_cyl + 1)
        vector_cylinder = geompy.MakeVector(vertex_bot_center, vertex_top_center)
        return geompy.MakeCylinder(vertex_bot_center, vector_cylinder, cylinder_radius, cylinder_height)

    def make_compound(self):
        """
        Create every building located in the buildings attribute and aggregate them into a list.
        Return the district
        """
        district = []
        for building in self.buildings:
            base_vertices = [geompy.MakeVertex(x, y, 0) for (x, y) in zip(building.exterior_x, building.exterior_y)]
            exterior_curve = geompy.MakePolyline(base_vertices, True)
            bottom_face = geompy.MakeFaceWires([exterior_curve], 1)
            if len(building.interior_points) != 0:
                hole_faces = []
                for hole in building.interior_points:
                    hole_x_coord = [hole[i][0] - building.origin[0] for i in range(len(hole))]
                    hole_y_coord = [hole[i][1] - building.origin[1] for i in range(len(hole))]
                    hole_vertices = [geompy.MakeVertex(x, y, 0) for (x, y) in zip(hole_x_coord, hole_y_coord)]
                    hole_curve = geompy.MakePolyline(hole_vertices, True)
                    hole_face = geompy.MakeFaceWires([hole_curve], 1)
                    hole_faces.append(hole_face)
                holes_coumpound = geompy.MakeCompound(hole_faces)
                bottom_face = geompy.MakeCut(bottom_face, holes_coumpound)
            OZ = geompy.MakeVectorDXDYDZ(0, 0, 1)
            district.append(geompy.MakePrismVecH(bottom_face, OZ, building.height))
        return geompy.MakeCompound(district)

    def make_cut(self):
        """
        Perform and return cut. This object represents the fluid domain surrounding the studied area.
        """
        # Create compound and cylinder
        compound = self.make_compound()
        cylinder = self.make_cylinder()
        # Cut
        # cut = geompy.MakeCut(cylinder, compound)
        # cut = geompy.MakeCompound(cut)
        # # Display
        # geompy.addToStudy(compound, "buildings")
        # geompy.addToStudy(cylinder, "cylinder")
        # geompy.addToStudy(cut, "cut")
        # self.cut = cut

    # Deprecated: Boundary groups are now identified by Code_Saturne during the preprocessing step.
    # def create_group(self, group_name, group_face):
    #     """
    #     Create a geometrical group with a given set of faces and a name
    #     @param group_name: str
    #         name of the group
    #     @param group_face: set of faces describing the geometrical group
    #     """
    #     group = geompy.CreateGroup(self.cut, geompy.ShapeType["FACE"])
    #     if type(group_face) != list:
    #         geompy.UnionList(group, [group_face])
    #     else:
    #         geompy.UnionList(group, group_face)
    #     geompy.addToStudyInFather(self.cut, group, group_name)
    #     self.groups.append(group)

    # Deprecated: Boundary groups are now identified by Code_Saturne during the preprocessing step.
    # def create_groups(self):
    #     """
    #     Create every geometrical group making a complete geometry
    #     """
    #     self.make_cut()
    #     max_height = max([building.height for building in self.buildings])
    #     *_, cylinder_height, cylinder_radius = self.cylinder_properties()
    #     # IO
    #     io_face = geompy.GetFaceNearPoint(self.cut,
    #                                       geompy.MakeVertex(cylinder_radius, cylinder_radius, cylinder_height / 2))
    #     # TOP
    #     top_face = geompy.GetFaceNearPoint(self.cut, geompy.MakeVertex(0, 0, cylinder_height))
    #     # GROUND
    #     ground_face = geompy.GetFaceNearPoint(self.cut, geompy.MakeVertex(cylinder_radius - max_height, 0, 0))
    #     # ROOF
    #     building_roof_center = [building.roof_center for building in self.buildings if building.star_bool == False]
    #     roof_faces = [geompy.GetFaceNearPoint(self.cut, roof_center) for roof_center in building_roof_center]
    #     # STAR ROOF
    #     star_building_roof_center = [building.roof_center for building in self.buildings if building.star_bool == True]
    #     star_roof_faces = [geompy.GetFaceNearPoint(self.cut, roof_center) for roof_center in star_building_roof_center]
    #     # WALLS
    #     wall_faces = []
    #     star_wall_faces = []
    #     OZ = geompy.MakeVectorDXDYDZ(0, 0, 1)
    #     for building in self.buildings:
    #         if not building.star_bool:
    #             list_of_walls_centers = building.walls_centers
    #             for wall in list_of_walls_centers:
    #                 wall_face = geompy.GetFaceNearPoint(self.cut, wall)
    #                 normal_vector = geompy.GetNormal(wall_face)
    #                 # Check if the normal vector of the wall is normal to 0Z
    #                 if geompy.DotProduct(normal_vector, OZ) == 0:
    #                     wall_faces.append(wall_face)
    #         # STAR WALLS
    #         else:
    #             list_of_walls_centers = building.walls_centers
    #             for wall in list_of_walls_centers:
    #                 wall_face = geompy.GetFaceNearPoint(self.cut, wall)
    #                 normal_vector = geompy.GetNormal(wall_face)
    #                 # Check if the normal vector of the wall is normal to 0Z
    #                 if geompy.DotProduct(normal_vector, OZ) == 0:
    #                     star_wall_faces.append(wall_face)
    #     group_faces = [io_face, top_face, ground_face, roof_faces, star_roof_faces, wall_faces, star_wall_faces]
    #
    #     # Naming
    #     for group_name, group_face in zip(self.GROUP_NAMES, group_faces):
    #         self.create_group(group_name, group_face)

    # Deprecated: Boundary groups are now identified by Code_Saturne during the preprocessing step.
    # def exportXAO(self):
    #     """
    #     Export the geometry file to the xao format
    #     The file is saved in WIND_MY_STUDY/ATMO_STUDY/MESH/geometry/
    #     """
    #     xao_file_path = Path(geometry_path, self.name + ".xao")
    #     geompy.ExportXAO(self.cut, self.groups, [], "author", str(xao_file_path))

    def meshing(self):
        """
        Mesh the input geometry and export the mesh in the GMF format.
        The file is saved in WIND_MY_STUDY/ATMO_STUDY/MESH/mesh_tetra/
        """
        self.make_cut()
        # tetra = smesh.Mesh(self.cut, "cut:tetra")
        # # Define 3D algorithm and hypothesis
        # algo3d = tetra.Tetrahedron(smeshBuilder.FULL_NETGEN)
        # params = algo3d.Parameters()
        # params.SetMinSize(tetra_min_size)
        # #params.SetMaxSize(tetra_max_size)
        # algo3d.SetFineness(tetra_fineness)
        # # Mesh the groups
        # # for group in self.groups:
        # #     tetra.Group(group)
        # # Compute the mesh
        # tetra.Compute()
        # # Export the mesh as GMF file in the WIND_ATMO_STUDY/ATMO_STUDY/MESH/mesh_tetra/ folder
        # gmf_file_path = Path(mesh_tetra_path, self.name + ".mesh")
        # tetra.ExportGMF(str(gmf_file_path))

    def meshing_hexa(self):
        """
        Mesh the input geometry and export the mesh in the GMF format.
        The file is saved in WIND_MY_STUDY/ATMO_STUDY/MESH/mesh_tetra/
        """
        self.make_cut()
        hexa = smesh.Mesh(self.cut, "cut:hexa")
        # Define 3D algorithm and hypothesis
        algo3d = hexa.Tetrahedron(smeshBuilder.GMSH)
        Gmsh_Parameters = algo3d.Parameters()
        Gmsh_Parameters.Set2DAlgo(5)
        Gmsh_Parameters.SetIs2d(0)
        Gmsh_Parameters.Set3DAlgo(0)
        Gmsh_Parameters.SetRecomb2DAlgo(0)
        Gmsh_Parameters.SetRecombineAll(1)
        Gmsh_Parameters.SetSubdivAlgo(2)
        Gmsh_Parameters.SetRemeshAlgo(0)
        Gmsh_Parameters.SetSmouthSteps(1)
        Gmsh_Parameters.SetSizeFactor(1.3)
        Gmsh_Parameters.SetMinSize(0.5)
        Gmsh_Parameters.SetMaxSize(75)

        hexa.Compute()
        # Export the mesh as GMF file in the WIND_ATMO_STUDY/ATMO_STUDY/MESH/mesh_tetra/ folder
        gmf_file_path = Path(mesh_tetra_path, self.name + "_hexa.mesh")
        hexa.ExportGMF(str(gmf_file_path))
