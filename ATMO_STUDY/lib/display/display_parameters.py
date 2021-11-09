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

from pathlib import Path
import xml.etree.ElementTree as ET

# Paths
# Working directories
current_path = Path.cwd()
ATMO_STUDY_path = Path(current_path).parents[1]
WIND_STUDY_path = Path(current_path).parents[2]
ATMO_STUDY_2_path = Path(WIND_STUDY_path, "RUN_ATMO_STUDY/ATMO_STUDY")
CASE_PREPRO_path = Path(ATMO_STUDY_2_path, "CASE_PREPRO")
CASE_RUN_path = Path(ATMO_STUDY_2_path, "CASE_RUN")
POST_path = Path(ATMO_STUDY_2_path, "POST")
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




