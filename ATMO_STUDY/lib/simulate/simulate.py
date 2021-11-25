#!/usr/bin/env python
# -*- coding: utf-8 -*-

"""
This script enables to set up simulations.
"""

# Authorship information
__author__ = "Ruben Persicot"
__credits__ = ["Antoine Brichot, Benoît Cuilhé, Ruben Persicot"]
__license__ = "Not defined"
__version__ = "1.0"
__maintainer__ = "Ruben Persicot"
__email__ = "antoine.brichot@windmyroof.com"
__status__ = "Production"

from box import *
from study_manager_writer import add_prepro_case, add_run_case


def simulate():
    # Box management
    box()
    # Simulations management
    add_prepro_case(name + ".med")
    add_run_case(0)
    # for theta in [0, 180]:
    #     add_run_case(theta)


if __name__ == "__main__":
    simulate()
