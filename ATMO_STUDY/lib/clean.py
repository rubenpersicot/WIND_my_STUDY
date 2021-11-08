#!/usr/bin/env python
# -*- coding: utf-8 -*-

"""
Script used to delete and modify files after the computation of a case
"""

import os
from os import listdir
import xml.etree.ElementTree as ET
import shutil

# Authorship information
__author__ = "Ruben Persicot"
__credits__ = ["Antoine Brichot, Benoît Cuilhé, Ruben Persicot"]
__license__ = "Not defined"
__version__ = "1.0"
__maintainer__ = "Ruben Persicot"
__email__ = "antoine.brichot@windmyroof.com"
__status__ = "Production"

# Paths
lib_path = os.getcwd()
ATMO_STUDY_path = os.path.dirname(lib_path)
POST_path = os.path.join(ATMO_STUDY_path, "POST")
MESH_path = os.path.join(ATMO_STUDY_path, "MESH")
mesh_hexa_path = os.path.join(MESH_path, "mesh_hexa/")
mesh_tetra_path = os.path.join(MESH_path, "mesh_tetra/")
geometry_path = os.path.join(MESH_path, "geometry/")
shapefile_path = os.path.join(MESH_path, "shapefile/")
smgr_path = os.path.join(ATMO_STUDY_path, "study_manager_config.xml")
temp_database_path = os.path.join(MESH_path, "BDTOPO/temp_database/")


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


def clean_directories(paths):
    for folder in paths:
        for filename in os.listdir(folder):
            file_path = os.path.join(folder, filename)
            try:
                if os.path.isfile(file_path) or os.path.islink(file_path):
                    os.unlink(file_path)
                elif os.path.isdir(file_path):
                    shutil.rmtree(file_path)
            except Exception as e:
                print('Failed to delete %s. Reason: %s' % (file_path, e))


# # Cleaning functions
# def clean_directories(paths):
#     """
#     Delete all files contained in the requested directories
#     :param paths: List containing paths to directories
#     """
#     # clean directories containing files
#     for path in paths:
#         files = listdir(path)
#         for file in files:
#             os.remove(path + "/" + file)
#
#     # clean directories containing subdirectories
#     subfolders = [f.path for f in os.scandir(POST_path) if f.is_dir()]
#     for subfolder in subfolders:
#         shutil.rmtree(subfolder)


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


if __name__ == "__main__":
    """Clean every working directory and update the study manager """
    clean_directories([mesh_hexa_path, mesh_tetra_path, geometry_path, shapefile_path, temp_database_path])
    clean_study_manager()
    clean_study_manager()
    clean_study_manager()
