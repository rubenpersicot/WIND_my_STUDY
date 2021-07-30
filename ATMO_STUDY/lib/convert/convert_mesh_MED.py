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

# CONVERT_HEXA_PATH = os.getcwd()  # Current working directory
# MESH_PATH = os.path.dirname(CONVERT_HEXA_PATH)  # Parent directory
# MESH_HEXA_PATH = MESH_PATH + "/mesh_hexa"  # Output mesh directory
# GEOMETRY_PATH = MESH_PATH + "/GEOMETRY"
# sys.path.append(MESH_PATH + "/auto_config")

if __name__ == "__main__":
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
            group_names = ["IO", "TOP", "GROUND", "ROOF", "WALLS"]
            for i in range(len(groups)):
                criterion = smesh.GetCriterion(SMESH.FACE, SMESH.FT_BelongToGeom, groups[i])
                criterion.Tolerance = 0.1
                filter = smesh.CreateFilterManager().CreateFilter()
                filter.SetCriteria([criterion])
                filters.append(filter)
            for filter, name in zip(filters, group_names):
                mesh.GroupOnFilter(SMESH.FACE, name, filter)
            # Exportation of the mesh as a .med file
            mesh.ExportMED(str(Path(mesh_hexa_path,input_mesh_name[:-5]+".med")))
            salome.sg.updateObjBrowser()

# if __name__ == "__main__":
#     input_meshes = listdir(MESH_HEXA_PATH)
#     for input_mesh_name in input_meshes:
#         if input_mesh_name.endswith(".mesh"):
#             # Creation of the geometry from the .xao file
#             xao_file_name = input_mesh_name[:-5] + ".xao"
#             ok, cut, sub_shapes, groups, fields = geompy.ImportXAO(GEOMETRY_PATH + "/" + xao_file_name)
#             # Creation of the mesh from the .mesh file
#             mesh = smesh.CreateMeshesFromGMF(MESH_HEXA_PATH + "/" + input_mesh_name)[0]
#             filters = []
#             # Creation of the mesh-groups using filters defined on the geometry
#             group_names = get_group_names()
#             for i in range(len(groups)):
#                 criterion = smesh.GetCriterion(SMESH.FACE, SMESH.FT_BelongToGeom, groups[i])
#                 criterion.Tolerance = 0.1
#                 filter = smesh.CreateFilterManager().CreateFilter()
#                 filter.SetCriteria([criterion])
#                 filters.append(filter)
#             for filter, name in zip(filters, group_names):
#                 mesh.GroupOnFilter(SMESH.FACE, name, filter)
#             # Exportation of the mesh as a .med file
#             mesh.ExportMED(MESH_HEXA_PATH + "/" + input_mesh_name[:-5] + ".med")
#             salome.sg.updateObjBrowser()
#             # Removal of the old mesh
#             os.remove(MESH_HEXA_PATH + "/" + input_mesh_name)
