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
lib_path = os.getcwd()
ATMO_STUDY_path = os.path.dirname(lib_path)
MESH_path = os.path.join(ATMO_STUDY_path, "MESH")
mesh_hexa_path = os.path.join(MESH_path, "mesh_hexa/")
mesh_tetra_path = os.path.join(MESH_path, "mesh_tetra/")
geometry_path = os.path.join(MESH_path, "geometry/")
smgr_path = os.path.join(ATMO_STUDY_path, "study_manager_config.xml")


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
    tree = ET.parse(smgr_path)
    root = tree.getroot()
    indent(root)
    study = root.find('study')
    for case in study:
        study.remove(case)
        indent(root)
    tree.write(smgr_path)


# Clean every working directory
if __name__ == "__main__":
    clean_directories([mesh_hexa_path, mesh_tetra_path, geometry_path])
    clean_study_manager()
    clean_study_manager()
