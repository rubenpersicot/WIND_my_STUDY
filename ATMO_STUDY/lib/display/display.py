#!/usr/bin/env python
# -*- coding: utf-8 -*-

"""
Main script frow the display package, create several views from the study and save them in the folder POST.
(WIND_my_STUDY/RUN_ATMO_STUDY/ATMO_STUDY/POST)
"""

from display_tools import *

# Authorship information
__author__ = "Ruben Persicot"
__credits__ = ["Antoine Brichot, Benoît Cuilhé, Ruben Persicot"]
__license__ = "Not defined"
__version__ = "1.0"
__maintainer__ = "Antoine Brichot"
__email__ = "antoine.brichot@windmyroof.com"
__status__ = "Production"

if __name__ == "__main__":

    cut_radius = 750

    display_3D_district(cut=cut_radius)
    display_mesh(cut=cut_radius*100)
    display_velocity_slice_x(cut=cut_radius)
    display_rugosity(cut=cut_radius*100)
    display_velocity_slice_z(cut=cut_radius)
    display_streams(cut=cut_radius*100)
