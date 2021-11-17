#!/usr/bin/env python
# -*- coding: utf-8 -*-

"""
This module gathers the required parameters to perform a post-processing step meant to display study views with style.
"""

# Authorship information
__author__ = "Ruben Persicot"
__credits__ = ["Antoine Brichot, Benoît Cuilhé, Ruben Persicot"]
__license__ = "Not defined"
__version__ = "1.0"
__maintainer__ = "Ruben Persicot"
__email__ = "antoine.brichot@windmyroof.com"
__status__ = "Production"

import numpy as np
from pathlib import Path
import xml.etree.ElementTree as ET
from paraview.simple import *

# Paths
# Working directories
current_path = Path.cwd()
ATMO_STUDY_path = Path(current_path).parents[1]
WIND_STUDY_path = Path(current_path).parents[2]
ATMO_STUDY_2_path = Path(WIND_STUDY_path, "RUN_ATMO_STUDY/ATMO_STUDY")
CASE_PREPRO_path = Path(ATMO_STUDY_2_path, "CASE_PREPRO")
boundary_groups_path = Path(CASE_PREPRO_path, "RESU/prepro/postprocessing/BOUNDARY_GROUPS.case")
CASE_RUN_path = Path(ATMO_STUDY_2_path, "CASE_RUN")
RESU_path = Path(CASE_RUN_path, "RESU")
POST_path = Path(ATMO_STUDY_2_path, "POST")
district_3D_path = Path(POST_path, "3D_District")
mesh_Path = Path(POST_path, "mesh")
stream_path = Path(POST_path, "stream")
velocity_x_Path = Path(POST_path, "x_velocity")
velocity_z_Path = Path(POST_path, "z_velocity")
setup_path = Path(WIND_STUDY_path, "WIND_my_SETUP.xml")

# Collect parameters
# Global parameters
tree = ET.parse(str(setup_path))
root = tree.getroot()
study_name = root.attrib["name"]
computation_mode = root.attrib["computation_mode"]

# Parameters for the display package
tree = ET.parse(str(setup_path))
root = tree.getroot()
name = root.attrib["name"]

# Size
image_size = 1000

# Colors
black = [0, 0, 0]
white = [1, 1, 1]
WmR_green = np.array((0, 157, 91)) / 256
WmR_turquoise = np.array((0, 168, 172)) / 256
WmR_light_blue = np.array((0, 148, 192)) / 256
WmR_medium_blue = np.array((0, 167, 211)) / 256
WmR_dark_blue = np.array((37, 89, 165)) / 256
WmR_dark_grey = np.array((78, 91, 92)) / 256
WmR_light_grey = np.array((164, 164, 164)) / 256


def set_background_color():
    colorPalette = GetSettingsProxy('ColorPalette')
    colorPalette.Background = WmR_dark_grey


def camera_view_1():
    camera2 = GetActiveCamera()
    camera2.SetFocalPoint(0, 0, 0)
    camera2.SetPosition(-1000, 0, 1000)
    camera2.SetViewUp(0.46299937644392614, 0.0031857503933427197, 0.8863528802948446)
    camera2.SetParallelScale(4409.646960486348)

def camera_view_2():
    camera2 = GetActiveCamera()
    camera2.SetFocalPoint(0, 0, 0)
    camera2.SetPosition(1000, 0, 1000)
    camera2.SetViewUp(0.46299937644392614, 0.0031857503933427197, 0.8863528802948446)
    camera2.SetParallelScale(4409.646960486348)

def camera_view_3():
    camera2 = GetActiveCamera()
    camera2.SetFocalPoint(0, 0, 0)
    camera2.SetPosition(0, 1000, 1000)
    camera2.SetViewUp(0.008498154861250176, -0.5674990580869864, 0.8233301891916375)
    camera2.SetParallelScale(4409.646960486348)

def camera_view_4():
    camera2 = GetActiveCamera()
    camera2.SetFocalPoint(0, 0, 0)
    camera2.SetPosition(0, -1000, 1000)
    camera2.SetViewUp(0.008498154861250176, -0.5674990580869864, 0.8233301891916375)
    camera2.SetParallelScale(4409.646960486348)


groups_to_index = {"GROUND": 1, "GROUND_DISTRICT": 2, "IO": 3, "ROOF": 4, "STAR_ROOF": 5, "STAR_WALLS": 6, "TOP": 7,
                   "WALLS": 8}
