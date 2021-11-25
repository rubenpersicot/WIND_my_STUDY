#!/usr/bin/env python
# -*- coding: utf-8 -*-

"""
Module allowing to write all options relative to a computation in the file study_manager_config.xml
"""

from simulate_parameters import *

# Authorship information
__author__ = "Ruben Persicot"
__credits__ = ["Antoine Brichot, Benoît Cuilhé, Ruben Persicot"]
__license__ = "Not defined"
__version__ = "1.0"
__maintainer__ = "Ruben Persicot"
__email__ = "antoine.brichot@windmyroof.com"
__status__ = "Production"
__all__ = "add_case"


# Management of the indentation
def indent(elem, level=0):
    """
    Indent the file study_manager_config.xml
    Reference: https://stackoverflow.com/questions/749796/pretty-printing-xml-in-python
    """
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


def add_prepro_case(mesh_name):
    """
    Add a mesh pre-processing run to the process.

    Parameters
    ----------
    mesh_name: name of the mesh
    """
    study_manager_path = str(Path(ATMO_STUDY_path, "study_manager_config.xml"))
    tree = ET.parse(study_manager_path)
    root = tree.getroot()
    indent(root)
    study = root.find('study')
    case = ET.SubElement(study, 'case',
                         {'compute': "on", 'label': 'CASE_PREPRO', 'post': "on",
                          'run_id': 'prepro',
                          'status': "on"})
    ET.SubElement(case, 'prepro', {'args': '--mesh ' + mesh_name +
                                           ' --param setup.xml' +
                                           " --run-type 'mesh preprocess'" +
                                           ' --uref ' + u_ref +
                                           ' --iter-num ' + iter_num +
                                           ' --time-step ' + init_time_step +
                                           ' --Lmo  +0.000e00'
                                           ' --z0 0.1'
                                           ' --teta 000' +
                                           ' --zref 10.'
                                           ' --T0 20.',
                                   'label': 'prepro.py', 'status': 'on'})
    tree.write(study_manager_path)


def add_run_case(teta):
    """
    Add a standard run to the process.

    Parameters
    ----------
    teta: angle from which the wind enters the domain during the simulation.
    """
    study_manager_path = str(Path(ATMO_STUDY_path, "study_manager_config.xml"))
    tree = ET.parse(study_manager_path)
    root = tree.getroot()
    indent(root)
    study = root.find('study')
    case = ET.SubElement(study, 'case',
                         {'compute': "on", 'label': 'CASE_RUN', 'post': "off", 'run_id': name + "_theta_" + format(teta, "03d"),
                          'status': "on"})
    ET.SubElement(case, 'prepro', {'args': '--mesh mesh_output.csm' +
                                           ' --param setup.xml' +
                                           ' --uref ' + u_ref +
                                           ' --iter-num ' + iter_num +
                                           ' --time-step ' + init_time_step +
                                           ' --max-Courant ' + max_CFL +
                                           ' --Lmo  +0.000e00'
                                           ' --z0 0.1'
                                           ' --teta ' + format(teta, "03d") +
                                           ' --zref 10.'
                                           ' --T0 20.',
                                   'label': 'prepro.py', 'status': 'on'})
    tree.write(study_manager_path)
