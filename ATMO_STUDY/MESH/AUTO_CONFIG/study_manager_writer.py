"""
WIND my ROOF
Authors: Ruben Persicot
Date : 07/2021

The aim of this Python script is to create the study manager. It is an xml file that contains all the required information
to run a calculation."
"""

# Useful module
import os
import xml.etree.ElementTree as ET

# Paths
AUTO_SALOME_PATH = os.getcwd()  # current working directory: AUTO_SALOME
MESH_PATH = os.path.dirname(AUTO_SALOME_PATH)  # parent directory: MESH
ATMO_STUDY_PATH = os.path.dirname(MESH_PATH)  # grand parent directory: ATMO_STUDY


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


def add_case(compute_state, case_label, post_state, run_id, status_state, mesh_name):
    tree = ET.parse(ATMO_STUDY_PATH+'/study_manager_config.xml')
    root = tree.getroot()
    indent(root)
    study = root.find('study')
    case = ET.SubElement(study, 'case',
                         {'compute': compute_state, 'label': case_label, 'post': post_state, 'run_id': run_id, 'status': status_state})
    ET.SubElement(case, 'prepro', {'args': '--mesh ' + mesh_name + ' --param setup.xml   --iter-num 10   --Lmo '
                                                                   '+0.000e00 --z0 0.1 --teta 000 --uref 1. --zref '
                                                                   '10. --T0 20.',
                                   'label': 'prepro.py', 'status': 'on'})
    indent(root)
    tree.write(ATMO_STUDY_PATH+'/study_manager_config.xml')

