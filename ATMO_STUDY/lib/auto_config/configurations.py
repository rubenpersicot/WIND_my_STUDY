# Useful modules
import numpy as np
import salome
from salome.geom import geomBuilder
from box import Box
from geometry import Geometry
from meshing import meshing_tetra
import study_manager_writer as smw

# SALOME initialisation
salome.salome_init()
geompy = geomBuilder.New()
gg = salome.ImportComponentGUI("GEOM")


class Configuration:
    def __init__(self, boxes, name):
        self.boxes = boxes
        self.name = name

    def run(self):
        # Geometry
        geometry = Geometry(self.boxes, self.name)
        geometry.create_groups()
        geometry.exportXAO()
        # Meshing
        meshing_tetra(geometry)
        # Update object browser
        salome.sg.updateObjBrowser()
        smw.add_case("on", "CASE_CONFIG", "off", self.name, "on", self.name + ".med")


def configuration_1(alpha):
    # Boxes creation
    boxes = [Box(x=0, y=0, z=0, lx=1, ly=1, lz=1, name="Box1"), Box(x=0, y=2, z=0, lx=1, ly=1, lz=alpha, name="Box2")]
    name = "configuration_1_alpha" + str(round(alpha, 2))
    Configuration(boxes, name).run()


def configuration_2(d):
    """
    Create a configuration with two similar buildings
    :param d: Distance between the two buildings
    :return: GMF file of the mesh
    """
    # Boxes creation
    H1 = 1
    Box1 = Box(x=0, y=0, z=0, lx=1, ly=1, lz=1, name="Box1")
    Box2 = Box(x=d, y=0, z=0, lx=1, ly=1, lz=1, name="Box2")
    boxes = [Box1, Box2]
    name = "configuration_2_d" + str(round(d, 2))
    Configuration(boxes, name).run()


def configuration_3(n):
    # Boxes creation
    coord = np.arange(-(n - 1), n + 1, 2)
    coord_boxes = []
    boxes = []
    for x in coord:
        for y in coord:
            coord_boxes.append([x, y])
    for cb in coord_boxes:
        box = Box(cb[0], cb[1], 0, 1, 1, 1, str(x) + str(y))
        boxes.append(box)
    name = "configuration_3_n" + str(n)
    Configuration(boxes, name).run()


def configuration_4(h, n=3):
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
    boxes.append(Box(0, 0, 0, 1, 1, h))
    name = "configuration_4_h" + str(h)
    Configuration(boxes, name).run()


def configuration_5(w):
    Box1 = Box(x=0, y=0, z=0, lx=1, ly=1, lz=1, name="Box1")
    Box2 = Box(x=0, y=w + 2, z=0, lx=w, ly=w, lz=1, name="Box2")
    boxes = [Box1, Box2]
    name = "configuration_5_w" + str(round(w, 2))
    Configuration(boxes, name).run()
