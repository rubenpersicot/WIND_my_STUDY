"""
WIND my ROOF
Author: Ruben Persicot
Date : 07/2021

The aim of this Python script is to automate the cleaning of the working environment
"""

# Useful modules
import os
from os import listdir
import xml.etree.ElementTree as ET

# Paths

MESH_PATH = os.getcwd()
ATMO_STUDY_PATH = os.path.dirname(MESH_PATH)
MESH_TETRA_PATH = MESH_PATH + "/MESH_TETRA"
MESH_HEXA_PATH = MESH_PATH + "/mesh_hexa"
GEOMETRY_PATH = MESH_PATH + "/GEOMETRY"


# Management of the indentation
def indent(elem, level=0):
    i = "\n" + level * "  "
    if len(elem):
        if not elem.text or not elem.text.strip():
            elem.text = i + "  "
        if not elem.tail or not elem.tail.strip():
            elem.tail = i
        for elem in elem:
            indent(elem, level + 1)
        if not elem.tail or not elem.tail.strip():
            elem.tail = i
    else:
        if level and (not elem.tail or not elem.tail.strip()):
            elem.tail = i


# Cleaning functions
def clean_directories(paths):
    """
    Delete all files contained in the requested directories

    @param paths: List containing paths to directories
    """
    for path in paths:
        files = listdir(path)
        for file in files:
            os.remove(path + "/" + file)


def clean_study_manager():
    """
    Delete all cases in the study manager
    """
    tree = ET.parse(ATMO_STUDY_PATH + '/study_manager_config.xml')
    root = tree.getroot()
    indent(root)
    study = root.find('study')
    for case in study:
        study.remove(case)
    indent(root)
    tree.write(ATMO_STUDY_PATH + '/study_manager_config.xml')


# Clean every working directory
if __name__ == "__main__":
    clean_directories([MESH_TETRA_PATH, MESH_HEXA_PATH, GEOMETRY_PATH])
    clean_study_manager()
    clean_study_manager()

