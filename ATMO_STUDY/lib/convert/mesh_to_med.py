"""
WIND my ROOF
Authors: Ruben Persicot
Date : 07/2021

The aim of this Python script is to automate the conversion of .mesh files in .MED files
"""

# Useful modules
from pathlib import Path
import salome
from salome.geom import geomBuilder
from salome.smesh import smeshBuilder
import SMESH

# Paths
convert_path = Path.cwd()
resources_path = Path(Path(convert_path).parents[1], "MESH")
mesh_tetra_path = Path(resources_path, "mesh_tetra")
mesh_hexa_path = Path(resources_path, "mesh_hexa")
geometry_path = Path(resources_path, "geometry")

# SALOME Initialisation
salome.salome_init()
geompy = geomBuilder.New()
gg = salome.ImportComponentGUI("GEOM")
smesh = smeshBuilder.New()


def convert_mesh_to_med():
    for mesh in mesh_tetra_path.iterdir():
        input_mesh_name = mesh.name
        if input_mesh_name.endswith(".mesh"):
            # Creation of the geometry from the .xao file
            xao_file_name = input_mesh_name[:-5] + ".xao"
            ok, cut, sub_shapes, groups, fields = geompy.ImportXAO(str(Path(geometry_path, xao_file_name)))
            # Creation of the mesh from the .mesh file
            mesh = smesh.CreateMeshesFromGMF(str(Path(mesh_hexa_path, input_mesh_name)))[0]
            filters = []
            # Creation of the mesh-groups using filters defined on the geometry
            group_names = ["IO", "TOP", "GROUND", "ROOF", "WALLS"]  # fix this with import from auto_config.geometry
            for i in range(len(groups)):
                criterion = smesh.GetCriterion(SMESH.FACE, SMESH.FT_BelongToGeom, groups[i])
                criterion.Tolerance = 0.1
                filter = smesh.CreateFilterManager().CreateFilter()
                filter.SetCriteria([criterion])
                filters.append(filter)
            for filter, name in zip(filters, group_names):
                mesh.GroupOnFilter(SMESH.FACE, name, filter)
            # Exportation of the mesh as a .med file
            mesh.ExportMED(str(Path(mesh_hexa_path, input_mesh_name[:-5] + ".med")))
            salome.sg.updateObjBrowser()


if __name__ == "__main__":
    convert_mesh_to_med()
