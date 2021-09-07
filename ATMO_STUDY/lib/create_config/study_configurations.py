#!/usr/bin/env python
# -*- coding: utf-8 -*-

"""
Module defining the Salome_model class and several configurations
"""


import salome
from salome.geom import geomBuilder

from building import Building
from building_geometry import Geometry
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
    buildings : List of buildings, for more information check the class Building defined in building.py
    name : The name of the configuration

    Methods
    ------
    run()
        Create a the geometry
        Export the geometry as a XAO file
        Mesh the geometry
        Export the mesh as a GMF file
        Add the case to the study_manager_config.xml
    """

    def __init__(self, buildings, name):
        self.buildings = buildings
        self.name = name

    def run(self):
        """
        Create a the geometry
        Export the geometry as a XAO file
        Mesh the geometry
        Export the mesh as a GMF file
        Add the case to the study_manager_config.xml
        """
        # Create the geometry
        geometry = Geometry(self.buildings, self.name)
        geometry.create_groups()
        geometry.exportXAO()
        # Mesh the geometry
        geometry.meshing()
        # Update object browser
        salome.sg.updateObjBrowser()
        # Update the study manager
        smw.add_case("on", "CASE_CONFIG", "off", self.name, "on", self.name + ".med")


def box_to_building(centroid, lx, ly, height):
    """
    Dirty but convenient

    @param centroid: list
        Coordinates of the building bottom face center
    @param lx: float
        Length of the building along the x-axis
    @param ly: float
        Length of the building along the y-axis
    @param height: float
        Height of the building
    @return:
    base_points: list
        Coordinates of the points at the base of the building
    @centroid: list
        Coordinates of the building bottom face center
    @height: float
        Height of the building
    """
    exterior_points = [(centroid[0] - lx / 2, centroid[1] - ly / 2),
                       (centroid[0] + lx / 2, centroid[1] - ly / 2),
                       (centroid[0] + lx / 2, centroid[1] + ly / 2),
                       (centroid[0] - lx / 2, centroid[1] + ly / 2),
                       (centroid[0] - lx / 2, centroid[1] - ly / 2)]
    base_points = [exterior_points, []]
    return base_points, centroid, height


def configuration_1(alpha):
    """
    Create a configuration with two buildings. The height of the second building is equal to the height of the
    first building multiplied by alpha
    :param alpha: Ratio of the heights
    :return: Mesh as a .mesh file (GMF format)
    """
    # Boxes creation
    # base_points, centroid, height = box_to_building([0, 0], lx=1, ly=1, height=1)
    # building_1 = Building(base_points, centroid, height, True, origin=[0, 0])
    # base_points_2, centroid_2, height_2 = box_to_building([3, 0], lx=1, ly=1, height=alpha)
    # building_2 = Building(base_points_2, centroid_2, height_2, False, origin=[0, 0])
    # buildings = [building_1, building_2]
    # name = "configuration_1_alpha" + str(round(alpha, 2))
    # Salome_model(buildings, name).run()
    base_points, centroid, height = box_to_building([0, 0], lx=1, ly=1, height=1)
    building_1 = Building(base_points, centroid, height, True, origin=[0, 0])
    base_points_2, centroid_2, height_2 = box_to_building([4, 0], lx=1, ly=1, height=1)
    building_2 = Building(base_points_2, centroid_2, height_2, False, origin=[0, 0])
    buildings = [building_1, building_2]
    name = "configuration_1_alpha" + str(round(alpha, 2))
    Salome_model(buildings, name).run()


def configuration_2(d):
    """
    Create a configuration with two similar buildings
    :param d: Distance between the two buildin
    :return: Mesh as a .mesh file (GMF format)
    """
    # Boxes creation
    base_points, centroid, height = box_to_building([0, 0], lx=1, ly=1, height=1)
    building_1 = Building(base_points, centroid, height, True, origin=[0, 0])
    base_points_2, centroid_2, height_2 = box_to_building([d, 0], lx=1, ly=1, height=1)
    building_2 = Building(base_points_2, centroid_2, height_2, False, origin=[0, 0])
    buildings = [building_1, building_2]
    name = "configuration_2_d" + str(round(d, 2))
    Salome_model(buildings, name).run()


def configuration_3(w):
    """
    Create a configuration with two buildings. The width of the second building is equal to the with of the
    first building multiplied by w
    :param w: Ratio of the widths
    :return: Mesh as a .mesh file (GMF format)
    """
    base_points, centroid, height = box_to_building([0, 0], lx=1, ly=1, height=1)
    building_1 = Building(base_points, centroid, height, True, origin=[0, 0])
    base_points_2, centroid_2, height_2 = box_to_building([5, 0], lx=w, ly=w, height=1)
    print(centroid_2)
    building_2 = Building(base_points_2, centroid_2, height_2, False, origin=[0, 0])
    buildings = [building_1, building_2]
    print("3", buildings)
    name = "configuration_3_w" + str(round(w, 2))
    Salome_model(buildings, name).run()


def configuration_4(n):
    """
    Create a configuration with n*n similar buildings
    :param n : square_root of the number of building, must be uneven
    :return: Mesh as a .mesh file (GMF format)
    """
    # Boxes creation
    buildings = []
    dx, dy = 1, 1
    lx, ly = 1, 1
    for x in [(k - int(n / 2)) * (dx + lx) for k in range(n)]:
        for y in [(k - int(n / 2)) * (dy + ly) for k in range(n)]:
            base_points, centroid, height = box_to_building([x, y], lx=1, ly=1, height=1)
            if x == 0 and y == 0:
                building = Building(base_points, centroid, height, True, origin=[0, 0])
            else:
                building = Building(base_points, centroid, height, False, origin=[0, 0])
            buildings.append(building)
    print("4", buildings)
    name = "configuration_4_n" + str(round(n, 2))
    Salome_model(buildings, name).run()


def configuration_5(h, n=3):
    """
      Create a configuration with n*n buildings with a singular building in the center
      :param h : Height of the building in the center
      :param n : square_root of the number of building, must be uneven
      :return: Mesh as a .mesh file (GMF format)
      """
    # Boxes creation
    buildings = []
    dx, dy = 1, 1
    lx, ly = 1, 1
    for x in [(k - int(n / 2)) * (dx + lx) for k in range(n)]:
        for y in [(k - int(n / 2)) * (dy + ly) for k in range(n)]:
            base_points, centroid, height = box_to_building([x, y], lx=1, ly=1, height=1)
            if x == 0 and y == 0:
                building = Building(base_points, centroid, height, True, origin=[0, 0])
            else:
                building = Building(base_points, centroid, h, False, origin=[0, 0])
            buildings.append(building)
    name = "configuration_5_h" + str(round(h, 2))
    Salome_model(buildings, name).run()

