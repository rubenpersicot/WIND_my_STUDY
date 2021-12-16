#!/usr/bin/env python
# -*- coding: utf-8 -*-

"""
This script enables to prepare simulations.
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
from prepare_setup import *
from prepare_study_manager import add_prepro_case, add_run_case


def prepare():
    # Prepare the file setup.xml
    prepare_setup()
    # Prepare the file study_manager_config.xml
    add_prepro_case(name + ".med")  # prepare preprocessing computation
    for set in sets_of_directions:
        thetas = np.arange(int(set[0]), int(set[1]), int(set[2]))
        for theta in thetas:
            add_run_case(theta)  # prepare simulation computations


if __name__ == "__main__":
    prepare()
