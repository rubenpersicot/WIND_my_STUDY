#!/usr/bin/env python
# -*- coding: utf-8 -*-

"""
Add description
"""

# Authorship information
__author__ = "Ruben Persicot"
__credits__ = ["Antoine Brichot, Benoît Cuilhé, Ruben Persicot"]
__license__ = "Not defined"
__version__ = "1.0"
__maintainer__ = "Ruben Persicot"
__email__ = "antoine.brichot@windmyroof.com"
__status__ = "Production"

import sys
import os
import csv
import numpy as np

from qgis.core import QgsApplication, QgsVectorLayer, QgsProject, QgsCoordinateReferenceSystem, QgsPointXY, QgsFeature, \
    QgsGeometry, QgsProperty, QgsDistanceArea, QgsUnitTypes, QgsVectorFileWriter
from qgis.analysis import QgsNativeAlgorithms

#from qgis_params import *

# create a reference to the QgsApplication, setting the
# second argument to False disables the GUI
qgs = QgsApplication([], True)

# load providers
qgs.initQgis()


sys.path.append(qgis_plugins_path)
import processing
from processing.core.Processing import Processing

QgsApplication.setPrefixPath(qgis_prefix_path, True)
Processing.initialize()
QgsApplication.processingRegistry().addProvider(QgsNativeAlgorithms())