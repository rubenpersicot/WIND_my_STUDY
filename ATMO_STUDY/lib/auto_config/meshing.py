#!/usr/bin/env python
# -*- coding: utf-8 -*-

"""
Module defining the meshing function
"""

from pathlib import Path
import salome
from salome.smesh import smeshBuilder
from geometry import Geometry

# Authorship information
__author__ = "Ruben Persicot"
__credits__ = ["Antoine Brichot, Benoît Cuilhé, Ruben Persicot"]
__license__ = "Not defined"
__version__ = "1.0"
__maintainer__ = "Ruben Persicot"
__email__ = "antoine.brichot@windmyroof.com"
__status__ = "Production"
__all__ = "meshing_tetra"

# SALOME initialisation
salome.salome_init()
gg = salome.ImportComponentGUI("GEOM")
smesh = smeshBuilder.New()

# Paths
auto_config_path = Path.cwd()
resources_path = Path(Path(auto_config_path).parents[1], "MESH")
mesh_tetra_path = Path(resources_path, "mesh_tetra")
geometry_path = Path(resources_path, "geometry")


def meshing_tetra(geometry: Geometry):
    """
    Mesh the input geometry
    """
    tetra = smesh.Mesh(geometry.cut, "cut:tetra")
    # Define 3D algorithm and hypothesis
    algo3d = tetra.Tetrahedron(smeshBuilder.FULL_NETGEN)
    params = algo3d.Parameters()
    params.SetMaxSize(50.)
    params.SetMinSize(0.01)
    algo3d.SetFineness(4)
    # Meshing of the groups
    for group in geometry.get_groups():
        tetra.Group(group)
    # Compute the mesh
    tetra.Compute()
    # Export the mesh as GMF file in the WIND_ATMO_STUDY\ATMO_STUDY\MESH\mesh_tetra folder
    gmf_file_path = Path(mesh_tetra_path, geometry.name + ".mesh")
    tetra.ExportGMF(str(gmf_file_path))
