#!/usr/bin/env python
# -*- coding: utf-8 -*-
# -------------------------------------------------------------------------------
#
# -------------------------------------------------------------------------------

# -------------------------------------------------------------------------------
# Standard modules import
# -------------------------------------------------------------------------------

import os, sys
import string
from optparse import OptionParser
import subprocess

# -------------------------------------------------------------------------------
# RB modules import
# -------------------------------------------------------------------------------
MESH_PATH = os.getcwd()
ATMO_STUDY_PATH = os.path.dirname(MESH_PATH)
MAIN_FOLDER_PATH = os.path.dirname(ATMO_STUDY_PATH)
METEO_PATH = MAIN_FOLDER_PATH + "/profil_meteo"
sys.path.append(meteo_path)
from Pre_Proc import prosat
import trace_meteo


# -------------------------------------------------------------------------------

# -------------------------------------------------------------------------------
# Application modules import
# -------------------------------------------------------------------------------

# -------------------------------------------------------------------------------

def process_cmd_line(argv):
    """Processes the passed command line arguments."""
    parser = OptionParser(usage="usage: %prog [options]")

    parser.add_option("-c", "--case", dest="case", type="string",
                      help="Directory of the current case")

    parser.add_option("-p", "--param", dest="param", type="string",
                      help="Name of the file of parameters")

    parser.add_option("-m", "--mesh", dest="mesh", type="string",
                      help="Name of the mesh")

    parser.add_option("-l", "--Lmo", dest="lmo", type="float",
                      help="Monin-Obukhov length scale")

    parser.add_option("-z", "--z0", dest="z0", type="float",
                      help="Rugosity length scale")

    parser.add_option("-t", "--teta", dest="teta", type="float",
                      help="Angle of the horizontal wind")

    parser.add_option("-k", "--zref", dest="zref", type="float",
                      help="Z reference")

    parser.add_option("-v", "--uref", dest="uref", type="float",
                      help="Velocity at ref")

    parser.add_option("-T", "--T0", dest="T0", type="float",
                      help="Temperature scale")

    (options, args) = parser.parse_args(argv)

    return options


# -------------------------------------------------------------------------------

def main(options):
    # Save current working directory
    curr_path = os.getcwd()
    # Go to DATA directory of the case
    fp = os.path.join(options.case, "DATA")
    os.chdir(fp)
    # Create meteo file and plot profiles in a file
    if abs(options.lmo) < 1e-16:
        options.lmo = 1e+10
    else:
        options.lmo = 1. / options.lmo
    subprocess.call(str.split(
        meteo_path + "/Pre_Proc/prosat/meteo_saturne.py --Lmo " + str(options.lmo) + " --z0 " + str(
            options.z0) + " --uref " + str(options.uref) + " --zref " + str(options.zref) + " --T0 " + str(
            options.T0) + " --teta " + str(
            options.teta) + " --corr False --typeprofil MO2 --write meteo --graph profile"),
                    env={"PYTHONPATH": meteo_path})

    subprocess.call(str.split(meteo_path + "/trace_meteo.py meteo"))
    # Back to original working directory
    os.chdir(curr_path)


# -------------------------------------------------------------------------------

if __name__ == '__main__':
    options = process_cmd_line(sys.argv[1:])
    main(options)

# -------------------------------------------------------------------------------
