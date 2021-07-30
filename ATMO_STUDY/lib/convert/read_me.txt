### CONVERT_HEXA ###

# lib: Directory containing required shared objects 

# meshgems: Directory contain all the dynamic libraries required to use the Meshgem suite. Also contains a key "meshgems_key_10977.h"

# convert_tetra_hexa.py: The aim of this Python script is to automate the conversion of a tetrahedral mesh into a hexahedral mesh using Meshgems documentation. Meshes format is GMF (.mesh)

# convert_mesh_MED.py: The aim of this Python script is to automate the conversion of .mesh files in .MED files

# key.txt: This file is modified by the Python script at each run and contains a key relative to the input mesh

# mg-hexa.exe: Meshgems executable that can convert a surfacic tetrahedral mesh into a volumic hexahedral mesh

# sign_mesh.c: C script, contains required functions to write the key of the input mesh. In order to modify it, open this script in an IDE. Then compile the file using the following command :
"cc -fPIC -I /home/wind/Ruben/WIND_my_STUDY/ATMO_STUDY/lib/convert/ -shared -o sign_mesh.so sign_mesh.c"

# sign_mesh.exe: Executable, not used

# sign_mesh.so: Shared object, allows the use of sign_mesh.c functions in convert.py
