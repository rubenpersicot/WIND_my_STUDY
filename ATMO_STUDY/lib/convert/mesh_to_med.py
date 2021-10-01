#!/usr/bin/env python
# -*- coding: utf-8 -*-

"""
This script converts a mesh file under the .mesh format into a mesh file under the .med format
"""

import salome
from salome.geom import geomBuilder
from salome.smesh import smeshBuilder
import SMESH

from convert_parameters import *

GROUP_NAMES = ["IO", "TOP", "GROUND", "ROOF", "STAR_ROOF", "WALLS", "STAR_WALLS"]

# Authorship information
__author__ = "Ruben Persicot"
__credits__ = ["Antoine Brichot, Benoît Cuilhé, Ruben Persicot"]
__license__ = "Not defined"
__version__ = "1.0"
__maintainer__ = "Ruben Persicot"
__email__ = "antoine.brichot@windmyroof.com"
__status__ = "Production"

# SALOME Initialisation
salome.salome_init()
geompy = geomBuilder.New()
gg = salome.ImportComponentGUI("GEOM")
smesh = smeshBuilder.New()


def convert_mesh_to_med_standard():
    for mesh in mesh_tetra_path.iterdir():
        input_mesh_name = mesh.name
        # if input_mesh_name == study_name + ".mesh":
        if input_mesh_name.endswith(".mesh"):
            # Creation of the geometry from the .xao file
            xao_file_name = input_mesh_name[:-5] + ".xao"
            ok, cut, sub_shapes, groups, fields = geompy.ImportXAO(str(Path(geometry_path, xao_file_name)))
            # Creation of the mesh from the .mesh file
            print(input_mesh_name)
            mesh = smesh.CreateMeshesFromGMF(str(Path(mesh_hexa_path, input_mesh_name)))[0]
            filters = []
            # Creation of the mesh-groups using filters defined on the geometry
            group_names = GROUP_NAMES  # fix this with import from construct.geometry
            for i, name in enumerate(group_names):
                criterion = smesh.GetCriterion(SMESH.FACE, SMESH.FT_BelongToGeom, groups[i])
                criterion.Tolerance = float(package_parameters[name + "_tolerance"])
                filter = smesh.CreateFilterManager().CreateFilter()
                filter.SetCriteria([criterion])
                filters.append(filter)
            for filter_mesh, name in zip(filters, group_names):
                mesh.GroupOnFilter(SMESH.FACE, name, filter_mesh)
            # Exportation of the mesh as a .med file
            mesh.ExportMED(str(Path(mesh_hexa_path, input_mesh_name[:-5] + ".med")))
            salome.sg.updateObjBrowser()
    # exit()


def convert_mesh_to_med_study():
    for mesh in mesh_tetra_path.iterdir():
        input_mesh_name = mesh.name
        if input_mesh_name.endswith(".mesh"):
            # Creation of the geometry from the .xao file
            xao_file_name = input_mesh_name[:-5] + ".xao"
            ok, cut, sub_shapes, groups, fields = geompy.ImportXAO(str(Path(geometry_path, xao_file_name)))
            # Creation of the mesh from the .mesh file
            print(input_mesh_name)
            mesh = smesh.CreateMeshesFromGMF(str(Path(mesh_hexa_path, input_mesh_name)))[0]
            filters = []
            # Creation of the mesh-groups using filters defined on the geometry
            group_names = GROUP_NAMES  # fix this with import from construct.geometry
            for i, name in enumerate(group_names):
                criterion = smesh.GetCriterion(SMESH.FACE, SMESH.FT_BelongToGeom, groups[i])
                if name == "IO":
                    criterion.Tolerance = 1.5
                else:
                    criterion.Tolerance = 0.1
                filter = smesh.CreateFilterManager().CreateFilter()
                filter.SetCriteria([criterion])
                filters.append(filter)
            for filter_mesh, name in zip(filters, group_names):
                mesh.GroupOnFilter(SMESH.FACE, name, filter_mesh)
            # Exportation of the mesh as a .med file
            mesh.ExportMED(str(Path(mesh_hexa_path, input_mesh_name[:-5] + ".med")))
            salome.sg.updateObjBrowser()
    # exit()


if __name__ == "__main__":
    if computation_mode == "standard":
        convert_mesh_to_med_standard()
    if computation_mode == "study":
        convert_mesh_to_med_study()
