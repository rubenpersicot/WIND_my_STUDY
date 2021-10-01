#!/usr/bin/env python
# -*- coding: utf-8 -*-

"""
Module allowing to write all options relative to a computation in the file study_manager_config.xml
"""
from create_parameters import *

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
    """
    Write a new case in the file study_manager_config.xml
    :param compute_state:
    :param case_label:
    :param post_state:
    :param run_id:
    :param status_state:
    param mesh_name:
    """
    study_manager_path = str(Path(ATMO_STUDY_path, "study_manager_config.xml"))
    tree = ET.parse(study_manager_path)
    root = tree.getroot()
    indent(root)
    study = root.find('study')
    case = ET.SubElement(study, 'case',
                         {'compute': compute_state, 'label': case_label, 'post': post_state, 'run_id': run_id,
                          'status': status_state})
    ET.SubElement(case, 'prepro', {'args': '--mesh ' + mesh_name +
                                           ' --param setup.xml' +
                                           ' --iter-num 10   --Lmo '
                                           '+0.000e00 --z0 0.1 --teta 000 --uref 1. --zref '
                                           '10. --T0 20.',
                                   'label': 'prepro.py', 'status': 'on'})
    # ET.SubElement(case, 'prepro', {'args': '--mesh ' + mesh_name +
    #                                        ' --param ' + study_name + '_setup.xml' +
    #                                        ' --iter-num 10   --Lmo '
    #                                        '+0.000e00 --z0 0.1 --teta 000 --uref 1. --zref '
    #                                        '10. --T0 20.',
    #                                'label': 'prepro.py', 'status': 'on'})
    # indent(root)
    tree.write(study_manager_path)
