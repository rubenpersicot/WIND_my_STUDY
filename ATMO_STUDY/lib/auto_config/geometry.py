# Useful modules
from math import sqrt
from pathlib import Path

import salome
from salome.geom import geomBuilder

# Paths
auto_config_path = Path.cwd()
resources_path = Path(Path(auto_config_path).parents[1], "MESH")
mesh_tetra_path = Path(resources_path, "mesh_tetra")
geometry_path = Path(resources_path, "geometry")

# SALOME initialisation
salome.salome_init()
geompy = geomBuilder.New()
gg = salome.ImportComponentGUI("GEOM")

GROUP_NAMES = ["IO", "TOP", "GROUND", "ROOF", "WALLS"]


def get_group_names():
    return GROUP_NAMES


class Geometry:
    def __init__(self, boxes, name):
        self.boxes = boxes
        self.name = name
        self.groups = []
        self.cylinder = self.make_cylinder()
        self.cut = self.make_cut()

    def get_cylinder_properties(self):
        x_cyl = sum(box.x for box in self.boxes) / len(self.boxes)
        y_cyl = sum(box.y for box in self.boxes) / len(self.boxes)
        z_cyl = min(box.z for box in self.boxes)
        cylinder_height = 6 * max([box.lz + box.z for box in self.boxes])
        cylinder_radius = 15 * max([sqrt((x_cyl - box.x) ** 2 + (y_cyl - box.y) ** 2) for box in self.boxes])
        return x_cyl, y_cyl, z_cyl, cylinder_height, cylinder_radius

    def make_cylinder(self):
        x_cyl, y_cyl, z_cyl, cylinder_height, cylinder_radius = self.get_cylinder_properties()
        vertex_bot_center = geompy.MakeVertex(x_cyl, y_cyl, z_cyl)
        vertex_top_center = geompy.MakeVertex(x_cyl, y_cyl, z_cyl + 1)
        vector_cylinder = geompy.MakeVector(vertex_bot_center, vertex_top_center)
        cylinder = geompy.MakeCylinder(vertex_bot_center, vector_cylinder, cylinder_radius, cylinder_height)
        geompy.addToStudy(cylinder, "Cylinder")
        return cylinder

    def make_cut(self):
        # Creation of the buildings
        salome_boxes = [box.create_box() for box in self.boxes]
        piece = geompy.MakeCompound(salome_boxes)
        geompy.addToStudy(piece, "Buildings")
        # Cut
        cut = geompy.MakeCut(self.cylinder, piece)
        cut = geompy.MakeCompound(cut)
        geompy.addToStudy(cut, "cut")
        return cut

    def create_group(self, group_name, group_face):
        group = geompy.CreateGroup(self.cut, geompy.ShapeType["FACE"])
        if type(group_face) != list:
            geompy.UnionList(group, [group_face])
        else:
            geompy.UnionList(group, group_face)
        geompy.addToStudyInFather(self.cut, group, group_name)
        self.groups.append(group)

    def create_groups(self):
        *_, cylinder_height, cylinder_radius = self.get_cylinder_properties()
        io_face = geompy.GetFaceNearPoint(self.cut,
                                          geompy.MakeVertex(cylinder_radius, 0, cylinder_height / 2.))
        top_face = geompy.GetFaceNearPoint(self.cut, geompy.MakeVertex(0, 0, cylinder_height))
        ground_face = geompy.GetFaceNearPoint(self.cut, geompy.MakeVertex(cylinder_radius - 1, 0, 0))
        roof_faces = [geompy.GetFaceNearPoint(self.cut, box.roof_center()) for box in self.boxes]
        list_of_walls = []
        for box in self.boxes:
            list_of_walls += box.walls_centers()
            wall_faces = [geompy.GetFaceNearPoint(self.cut, wall) for wall in list_of_walls]
        group_faces = [io_face, top_face, ground_face, roof_faces, wall_faces]

        for group_name, group_face in zip(GROUP_NAMES, group_faces):
            self.create_group(group_name, group_face)

    def get_groups(self):
        return self.groups

    def exportXAO(self):
        xao_file_path = Path(geometry_path, self.name + ".xao")
        geompy.ExportXAO(self.cut, self.groups, [], "author", str(xao_file_path))
