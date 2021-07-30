"""
WIND my ROOF
Authors: Ruben Persicot
Date : 07/2021

The aim of this Python script is to automate SALOME in order to create different configurations
"""

# Useful modules
import numpy as np
from pathlib import Path
import datetime
import salome
from salome.geom import geomBuilder
from salome.smesh import smeshBuilder
import study_manager_writer as smw
from box import Box
from cylinder import Cylinder

# SALOME initialisation
salome.salome_init()
geompy = geomBuilder.New()
gg = salome.ImportComponentGUI("GEOM")
smesh = smeshBuilder.New()

# Paths
auto_config_path = Path.cwd()
resources_path = Path(Path(auto_config_path).parents[1], "MESH")
mesh_tetra_path = Path(resources_path, "mesh_tetra")
geometry_path = Path(resources_path, "geometry")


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
        xao_file_path = Path(geometry_path, self.name + ".xao")
        geompy.ExportXAO(self.cut, self.groups, [], "author", str(xao_file_path))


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
    gmf_file_path = Path(mesh_tetra_path, name+".mesh")
    tetra.ExportGMF(str(gmf_file_path))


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
