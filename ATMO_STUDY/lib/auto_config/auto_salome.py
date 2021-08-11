#!/usr/bin/env python
# -*- coding: utf-8 -*-

"""
Script used to automate the creation of SALOME models
"""

from configurations import configuration_1, configuration_2, configuration_3, configuration_4, configuration_5

# Authorship information
__author__ = "Ruben Persicot"
__credits__ = ["Antoine Brichot, Benoît Cuilhé, Ruben Persicot"]
__license__ = "Not defined"
__version__ = "1.0"
__maintainer__ = "Ruben Persicot"
__email__ = "antoine.brichot@windmyroof.com"
__status__ = "Production"


if __name__ == "__main__":
    alphas = [1, 2]
    for alpha in alphas:
        configuration_1(alpha)
    # configuration_2(3)
    # configuration_3(3)
    # configuration_4(3)
    # configuration_5(2)
    quit()
