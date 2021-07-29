"""
WIND my ROOF
Authors: Ruben Persicot
Date : 07/2021

The aim of this Python script is to automate SALOME in order to create different configurations
"""

# Useful modules
import numpy as np
import os
import datetime
import salome
from salome.geom import geomBuilder
from salome.smesh import smeshBuilder
import study_manager_writer as smw

# SALOME initialisation
salome.salome_init()
geompy = geomBuilder.New()
gg = salome.ImportComponentGUI("GEOM")
smesh = smeshBuilder.New()

# Paths
AUTO_SALOME_PATH = os.getcwd()
MESH_PATH = os.path.dirname(AUTO_SALOME_PATH)
MESH_HEXA_PATH = MESH_PATH + "/MESH_HEXA"


class Box:
    def __init__(self, x, y, z, lx, ly, lz, name="Box"):
        self.x = x
        self.y = y
        self.z = z
        self.lx = lx
        self.ly = ly
        self.lz = lz
        self.name = name

    def vertices(self):
        vertex_0 = geompy.MakeVertex(self.x - self.lx / 2, self.y - self.ly / 2, self.z)
        vertex_1 = geompy.MakeVertex(self.x + self.lx / 2, self.y - self.ly / 2, self.z)
        vertex_2 = geompy.MakeVertex(self.x + self.lx / 2, self.y + self.ly / 2, self.z)
        vertex_3 = geompy.MakeVertex(self.x - self.lx / 2, self.y + self.ly / 2, self.z)
        vertex_4 = geompy.MakeVertex(self.x - self.lx / 2, self.y - self.ly / 2, self.z + self.lz)
        vertex_5 = geompy.MakeVertex(self.x + self.lx / 2, self.y - self.ly / 2, self.z + self.lz)
        vertex_6 = geompy.MakeVertex(self.x + self.lx / 2, self.y + self.ly / 2, self.z + self.lz)
        vertex_7 = geompy.MakeVertex(self.x - self.lx / 2, self.y + self.ly / 2, self.z + self.lz)
        return [vertex_0, vertex_1, vertex_2, vertex_3, vertex_4, vertex_5, vertex_6, vertex_7]

    def edges(self):
        # Edges
        # Bottom edges
        edge_01 = geompy.MakeEdge(self.vertices()[0], self.vertices()[1])
        edge_12 = geompy.MakeEdge(self.vertices()[1], self.vertices()[2])
        edge_23 = geompy.MakeEdge(self.vertices()[2], self.vertices()[3])
        edge_30 = geompy.MakeEdge(self.vertices()[3], self.vertices()[0])
        # Top edges
        edge_45 = geompy.MakeEdge(self.vertices()[4], self.vertices()[5])
        edge_56 = geompy.MakeEdge(self.vertices()[5], self.vertices()[6])
        edge_67 = geompy.MakeEdge(self.vertices()[6], self.vertices()[7])
        edge_74 = geompy.MakeEdge(self.vertices()[7], self.vertices()[4])
        # Vertical edges
        edge_04 = geompy.MakeEdge(self.vertices()[0], self.vertices()[4])
        edge_15 = geompy.MakeEdge(self.vertices()[1], self.vertices()[5])
        edge_26 = geompy.MakeEdge(self.vertices()[2], self.vertices()[6])
        edge_37 = geompy.MakeEdge(self.vertices()[3], self.vertices()[7])
        return [edge_01, edge_12, edge_23, edge_30, edge_45, edge_56, edge_67, edge_74, edge_04, edge_15, edge_26,
                edge_37]

    def walls(self):
        # Faces
        # Walls
        face_X1 = geompy.MakeQuad(self.edges()[3], self.edges()[11], self.edges()[7], self.edges()[8])
        face_X2 = geompy.MakeQuad(self.edges()[1], self.edges()[10], self.edges()[5], self.edges()[9])
        face_Y1 = geompy.MakeQuad(self.edges()[0], self.edges()[9], self.edges()[4], self.edges()[8])
        face_Y2 = geompy.MakeQuad(self.edges()[2], self.edges()[10], self.edges()[6], self.edges()[11])
        return [face_X1, face_X2, face_Y1, face_Y2]

    def walls_centers(self):
        wall_coordinates_1 = geompy.PointCoordinates(geompy.MakeCDG(self.walls()[0]))
        wall_coordinates_2 = geompy.PointCoordinates(geompy.MakeCDG(self.walls()[1]))
        wall_coordinates_3 = geompy.PointCoordinates(geompy.MakeCDG(self.walls()[2]))
        wall_coordinates_4 = geompy.PointCoordinates(geompy.MakeCDG(self.walls()[3]))
        wall_center_1 = geompy.MakeVertex(wall_coordinates_1[0], wall_coordinates_1[1], wall_coordinates_1[2])
        wall_center_2 = geompy.MakeVertex(wall_coordinates_2[0], wall_coordinates_2[1], wall_coordinates_2[2])
        wall_center_3 = geompy.MakeVertex(wall_coordinates_3[0], wall_coordinates_3[1], wall_coordinates_3[2])
        wall_center_4 = geompy.MakeVertex(wall_coordinates_4[0], wall_coordinates_4[1], wall_coordinates_4[2])
        return [wall_center_1, wall_center_2, wall_center_3, wall_center_4]

    def bottom(self):
        face_Z1 = geompy.MakeQuad(self.edges()[0], self.edges()[1], self.edges()[2], self.edges()[3])
        return face_Z1

    def roof(self):
        face_Z2 = geompy.MakeQuad(self.edges()[4], self.edges()[5], self.edges()[6], self.edges()[7])
        return face_Z2

    def roof_center(self):
        roof_coordinates = geompy.PointCoordinates(geompy.MakeCDG(self.roof()))
        return geompy.MakeVertex(roof_coordinates[0], roof_coordinates[1], roof_coordinates[2])

    def create_box(self):
        return geompy.MakeHexa(self.walls()[0], self.walls()[1], self.walls()[2], self.walls()[3], self.bottom(),
                               self.roof())


class Cylinder:
    def __init__(self, x, y, z, height, radius, name="Cylinder"):
        self.x = x
        self.y = y
        self.z = z
        self.height = height
        self.radius = radius
        self.name = name

    def create_cylinder(self):
        vertex_bot_center = geompy.MakeVertex(self.x, self.y, self.z)
        vertex_top_center = geompy.MakeVertex(self.x, self.y, self.z + 1)
        vector_cylinder = geompy.MakeVector(vertex_bot_center, vertex_top_center)
        return geompy.MakeCylinder(vertex_bot_center, vector_cylinder, self.radius, self.height)

    def add_to_study(self):
        geompy.addToStudy(self.create_cylinder(), self.name)


def cutting(boxes, cylinder: Cylinder):
    # Creation of the buildings
    salome_boxes = [box.create_box() for box in boxes]
    piece = geompy.MakeCompound(salome_boxes)
    geompy.addToStudy(piece, "Buildings")
    # Cut
    cut = geompy.MakeCut(cylinder.create_cylinder(), piece)
    cut = geompy.MakeCompound(cut)
    geompy.addToStudy(cut, "cut")

    return cut


GROUP_NAMES = ["IO", "TOP", "GROUND", "ROOF", "WALLS"]


def get_group_names():
    return GROUP_NAMES


class Geometry:
    def __init__(self, boxes, cylinder: Cylinder, cut, name):
        self.boxes = boxes
        self.cylinder = cylinder
        self.cut = cut
        self.name = name
        self.groups = []

    def create_group(self, group_name, group_face):
        group = geompy.CreateGroup(self.cut, geompy.ShapeType["FACE"])
        if type(group_face) != list:
            geompy.UnionList(group, [group_face])
        else:
            geompy.UnionList(group, group_face)
        geompy.addToStudyInFather(self.cut, group, group_name)
        self.groups.append(group)

    def create_groups(self):
        io_face = geompy.GetFaceNearPoint(self.cut,
                                          geompy.MakeVertex(self.cylinder.radius, 0, self.cylinder.height / 2.))
        top_face = geompy.GetFaceNearPoint(self.cut, geompy.MakeVertex(0, 0, self.cylinder.height))
        ground_face = geompy.GetFaceNearPoint(self.cut, geompy.MakeVertex(self.cylinder.radius - 1, 0, 0))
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
        geompy.ExportXAO(self.cut, self.groups, [], "author", MESH_PATH + "/GEOMETRY/" + self.name + ".xao")


def meshing_tetra(geometry: Geometry, cut, name):
    tetra = smesh.Mesh(cut, "cut:tetra")
    # Define 3D algorithm and hypothesis
    algo3d = tetra.Tetrahedron(smeshBuilder.FULL_NETGEN)
    params = algo3d.Parameters()
    params.SetMaxSize(50.)
    params.SetMinSize(0.01)
    algo3d.SetFineness(4)

    # Meshing of the groups
    for group in geometry.get_groups():
        tetra.Group(group)

    # Compute the mesh
    tetra.Compute()
    # Export the mesh in a GMF file
    gmf_file_path = os.path.join(MESH_PATH + "/MESH_TETRA/", name)
    tetra.ExportGMF(gmf_file_path + ".mesh")


class oldGeometry:
    def __init__(self, boxes, cylinder: Cylinder, cut):
        self.boxes = boxes
        self.cylinder = cylinder
        self.cut = cut

    # Group management
    def io_group(self):
        io = geompy.CreateGroup(self.cut, geompy.ShapeType["FACE"])
        io_face = geompy.GetFaceNearPoint(self.cut,
                                          geompy.MakeVertex(self.cylinder.radius, 0, self.cylinder.height / 2.))
        geompy.UnionList(io, [io_face])
        geompy.addToStudyInFather(self.cut, io, "IO")
        return io

    def get_io_shape(self):
        return geomBuilder.GetMainShape(self.io_group())

    def top_group(self):
        top = geompy.CreateGroup(self.cut, geompy.ShapeType["FACE"])
        top_face = geompy.GetFaceNearPoint(self.cut, geompy.MakeVertex(0, 0, self.cylinder.height))
        geompy.UnionList(top, [top_face])
        geompy.addToStudyInFather(self.cut, top, "TOP")
        return top

    def ground_group(self):
        ground = geompy.CreateGroup(self.cut, geompy.ShapeType["FACE"])
        ground_face = geompy.GetFaceNearPoint(self.cut, geompy.MakeVertex(self.cylinder.radius - 1, 0, 0))
        geompy.UnionList(ground, [ground_face])
        geompy.addToStudyInFather(self.cut, ground, "GROUND")
        return ground

    def roof_group(self):
        roof = geompy.CreateGroup(self.cut, geompy.ShapeType["FACE"])
        roof_faces = [geompy.GetFaceNearPoint(self.cut, box.roof_center()) for box in self.boxes]
        geompy.UnionList(roof, roof_faces)
        geompy.addToStudyInFather(self.cut, roof, "ROOF")
        return roof

    def walls_group(self):
        walls = geompy.CreateGroup(self.cut, geompy.ShapeType["FACE"])
        list_of_walls = []
        for box in self.boxes:
            list_of_walls += box.walls_centers()
        walls_faces = [geompy.GetFaceNearPoint(self.cut, wall) for wall in list_of_walls]
        geompy.UnionList(walls, walls_faces)
        geompy.addToStudyInFather(self.cut, walls, "WALLS")
        return walls


def oldmeshing_tetra(geometry: Geometry, cut, name=str(datetime.datetime.now())):
    tetra = smesh.Mesh(cut, "cut:tetra")
    # Define 3D algorithm and hypothesis
    algo3d = tetra.Tetrahedron(smeshBuilder.FULL_NETGEN)
    params = algo3d.Parameters()
    params.SetMaxSize(50.)
    params.SetMinSize(0.01)
    algo3d.SetFineness(4)
    # Meshing of the groups
    walls_group = geometry.walls_group()
    io_group = geometry.io_group()

    tetra.Group(walls_group)
    tetra.Group(io_group)
    tetra.Group(geometry.roof_group())
    tetra.Group(geometry.ground_group())
    tetra.Group(geometry.top_group())
    # Set local size
    params.SetLocalSizeOnShape(walls_group, 0.1)
    # Compute the mesh
    tetra.Compute()
    # Export the mesh in a GMF file
    gmf_file_path = os.path.join(MESH_PATH + "/MESH_TETRA/", name)
    tetra.ExportGMF(gmf_file_path + ".mesh")


# Two buildings configuration
def configuration_1(alpha: float):
    """
    Create a configuration with two buildings, the height of the main building is fixed whereas the height of the second
    building is determined by alpha.
    :param alpha: ratio of the buildings height, alpha = H2/H1
    :return: GMF file of the mesh
    """
    # Boxes creation
    H1 = 1
    Box1 = Box(x=0, y=0, z=0, lx=1, ly=1, lz=H1, name="Box1")
    print(geompy.PointCoordinates(Box1.vertices()[0]))
    Box2 = Box(x=0, y=2, z=0, lx=1, ly=1, lz=alpha, name="Box2")
    boxes = [Box1, Box2]
    # Cylinder creation
    cylinder = Cylinder(0, 0, 0, 6 * H1, 15 * H1)
    cylinder.create_cylinder()
    cylinder.add_to_study()
    # Cut and group management
    name = "configuration_1_alpha" + str(round(alpha, 2))
    cut = cutting(boxes, cylinder)
    salome_geometry = Geometry(boxes, cylinder, cut, name)
    salome_geometry.create_groups()
    salome_geometry.exportXAO()
    # Meshing
    meshing_tetra(salome_geometry, cut, name)
    # Update object browser
    salome.sg.updateObjBrowser()
    smw.add_case("on", "CASE_CONFIG", "off", name, "on", name + ".med")


def configuration_2(d: float):
    """
    Create a configuration with two similar buildings
    :param d: Distance between the two buildings
    :return: GMF file of the mesh
    """
    # Boxes creation
    H1 = 1
    Box1 = Box(x=0, y=0, z=0, lx=1, ly=1, lz=H1, name="Box1")
    Box2 = Box(x=d, y=2, z=0, lx=1, ly=1, lz=H1, name="Box2")
    boxes = [Box1, Box2]
    # Cylinder creation
    cylinder = Cylinder(0, 0, 0, 6 * H1, d + 15 * H1)
    # cylinder = Cylinder(0, 0, 0, 6 * H1, 15 * H1)
    salome_cylinder = cylinder.create_cylinder()
    cylinder.add_to_study()
    # Cut and group management
    cut = cutting(boxes, cylinder)
    salome_geometry = Geometry(boxes, cylinder, cut)
    # Meshing
    name = "configuration_2_d" + str(round(d, 2))
    meshing_tetra(salome_geometry, cut, name)
    # Update object browser
    salome.sg.updateObjBrowser()
    smw.add_case("on", "CASE_CONFIG", "off", name, "on", name + "_hexa.med")


def configuration_3(n):
    H1 = 1
    coord = np.arange(-(n - 1), n + 1, 2)
    coord_boxes = []
    boxes = []
    for x in coord:
        for y in coord:
            coord_boxes.append([x, y])
    for cb in coord_boxes:
        box = Box(cb[0], cb[1], 0, 1, 1, H1, str(x) + str(y))
        boxes.append(box)
    # Cylinder creation
    cylinder = Cylinder(0, 0, 0, 6 * H1, 15 * H1 + (n + n - 1) * np.sqrt(2) / 2)
    salome_cylinder = cylinder.create_cylinder()
    cylinder.add_to_study()
    # Cut and group management
    cut = cutting(boxes, cylinder)
    salome_geometry = Geometry(boxes, cylinder, cut)
    # Meshing
    name = "configuration_3_n" + str(n)
    meshing_tetra(salome_geometry, cut, name)
    # Update object browser
    salome.sg.updateObjBrowser()
    smw.add_case("on", "CASE_CONFIG", "off", name, "on", name + "_hexa.med")


def configuration_4(H1, n=3):
    coord = np.arange(-(n - 1), n + 1, 2)
    coord_boxes = []
    boxes = []
    for x in coord:
        for y in coord:
            coord_boxes.append([x, y])
    coord_boxes.remove([0, 0])
    for cb in coord_boxes:
        box = Box(cb[0], cb[1], 0, 1, 1, 1, str(x) + str(y))
        boxes.append(box)
    boxes.append(Box(0, 0, 0, 1, 1, H1))
    # Cylinder creation
    cylinder = Cylinder(0, 0, 0, 6 * H1, 15 * H1 + (n + n - 1) * np.sqrt(2) / 2)
    salome_cylinder = cylinder.create_cylinder()
    cylinder.add_to_study()
    # Cut and group management
    cut = cutting(boxes, cylinder)
    salome_geometry = Geometry(boxes, cylinder, cut)
    # Meshing
    name = "configuration_4_H1" + str(H1)
    meshing_tetra(salome_geometry, cut, name)
    # Update object browser
    salome.sg.updateObjBrowser()
    smw.add_case("on", "CASE_CONFIG", "off", name, "on", name + "_hexa.med")


def configuration_5(w):
    """
    Create a configuration with two buildings, the height of the main building is fixed whereas the height of the second
    building is determined by alpha.
    :param alpha: ratio of the buildings height, alpha = H2/H1
    :return: GMF file of the mesh
    """
    # Boxes creation
    H1 = 1
    Box1 = Box(x=0, y=0, z=0, lx=1, ly=1, lz=H1, name="Box1")
    Box2 = Box(x=0, y=w + 2, z=0, lx=w, ly=w, lz=H1, name="Box2")
    boxes = [Box1, Box2]
    # Cylinder creation
    cylinder = Cylinder(0, 0, 0, 6 * H1, 15 * H1)
    salome_cylinder = cylinder.create_cylinder()
    cylinder.add_to_study()
    # Cut and group management
    cut = cutting(boxes, cylinder)
    salome_geometry = Geometry(boxes, cylinder, cut)
    # Meshing
    name = "configuration_5_w" + str(round(w, 2))
    meshing_tetra(salome_geometry, cut, name)
    # Update object browser
    salome.sg.updateObjBrowser()
    smw.add_case("on", "CASE_CONFIG", "off", name, "on", name + "_hexa.med")


if __name__ == "__main__":
    # Configuration 1
    alphas = [1, 2]
    for alpha in alphas:
        configuration_1(alpha)
    ## Configuration 2
    # d_list = np.arange(1.5, 10, 0.5)
    # for d in d_list:
    #     configuration_2(d)
    ## Configuration 3
    # list_n = [3,5,7,9]
    # for n in list_n:
    #     configuration_3(n)
    # Configuration 4