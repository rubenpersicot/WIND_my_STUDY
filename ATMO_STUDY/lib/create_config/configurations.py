#!/usr/bin/env python
# -*- coding: utf-8 -*-

"""
Module defining the Salome_model class and several configurations
"""

import numpy as np
import salome
from salome.geom import geomBuilder
from box import Box
from geometry import Geometry
from meshing import meshing_tetra
import study_manager_writer as smw

# Authorship information
__author__ = "Ruben Persicot"
__credits__ = ["Antoine Brichot, Benoît Cuilhé, Ruben Persicot"]
__license__ = "Not defined"
__version__ = "1.0"
__maintainer__ = "Ruben Persicot"
__email__ = "antoine.brichot@windmyroof.com"
__status__ = "Production"
__all__ = ["Salome_model", "configuration_1", "configuration_2",
           "configuration_3", "configuration_4", "configuration_5"]

# SALOME initialisation
salome.salome_init()
geompy = geomBuilder.New()
gg = salome.ImportComponentGUI("GEOM")


class Salome_model:
    """
    A class used to create a model in SALOME

    ...
    Attributes
    ----------
    boxes : A list of boxes, represent all the buildings
    name : The name of the configuration

    Methods
    ------
    run()
        Create a the geometry (see geometry.py) and mesh it (see meshing.py)
    """

    def __init__(self, boxes, name):
        self.boxes = boxes
        self.name = name

    def run(self):
        # Create the geometry
        geometry = Geometry(self.boxes, self.name)
        geometry.create_groups()
        geometry.exportXAO()
        # Mesh the geometry
        meshing_tetra(geometry)
        # Update object browser
        salome.sg.updateObjBrowser()
        # Update the study manager
        smw.add_case("on", "CASE_CONFIG", "off", self.name, "on", self.name + ".med")


def configuration_1(alpha):
    """
    Create a configuration with two buildings. The height of the second building is equal to the height of the
    first building multiplied by alpha
    :param alpha: Ratio of the heights
    :return: Mesh as a .mesh file (GMF format)
    """
    # Boxes creation
    boxes = [Box(x=0, y=0, z=0, lx=1, ly=1, lz=1), Box(x=0, y=2, z=0, lx=1, ly=1, lz=alpha)]
    name = "configuration_1_alpha" + str(round(alpha, 2))
    Salome_model(boxes, name).run()


def configuration_2(d):
    """
    Create a configuration with two similar buildings
    :param d: Distance between the two buildings
    :return: Mesh as a .mesh file (GMF format)
    """
    # Boxes creation
    H1 = 1
    Box1 = Box(x=0, y=0, z=0, lx=1, ly=1, lz=1)
    Box2 = Box(x=d, y=0, z=0, lx=1, ly=1, lz=1)
    boxes = [Box1, Box2]
    name = "configuration_2_d" + str(round(d, 2))
    Salome_model(boxes, name).run()


def configuration_3(n):
    """
    Create a configuration with n*n similar buildings
    :param n : square_root of the number of building, must be uneven
    :return: Mesh as a .mesh file (GMF format)
    """
    # Boxes creation
    coord = np.arange(-(n - 1), n + 1, 2)
    coord_boxes = []
    boxes = []
    for x in coord:
        for y in coord:
            coord_boxes.append([x, y])
    for cb in coord_boxes:
        box = Box(cb[0], cb[1], 0, 1, 1, 1)
        boxes.append(box)
    name = "configuration_3_n" + str(n)
    Salome_model(boxes, name).run()


def configuration_4(h, n=3):
    """
      Create a configuration with n*n buildings with a singular building in the center
      :param h : Height of the building in the center
      :param n : square_root of the number of building, must be uneven
      :return: Mesh as a .mesh file (GMF format)
      """
    coord = np.arange(-(n - 1), n + 1, 2)
    coord_boxes = []
    boxes = []
    for x in coord:
        for y in coord:
            coord_boxes.append([x, y])
    coord_boxes.remove([0, 0])
    for cb in coord_boxes:
        box = Box(cb[0], cb[1], 0, 1, 1, 1)
        boxes.append(box)
    boxes.append(Box(0, 0, 0, 1, 1, h))
    name = "configuration_4_h" + str(h)
    Salome_model(boxes, name).run()


def configuration_5(w):
    """
    Create a configuration with two buildings. The width of the second building is equal to the with of the
    first building multiplied by w
    :param w: Ratio of the widths
    :return: Mesh as a .mesh file (GMF format)
    """
    Box1 = Box(x=0, y=0, z=0, lx=1, ly=1, lz=1)
    Box2 = Box(x=0, y=w + 2, z=0, lx=w, ly=w, lz=1)
    boxes = [Box1, Box2]
    name = "configuration_5_w" + str(round(w, 2))
    Salome_model(boxes, name).run()
