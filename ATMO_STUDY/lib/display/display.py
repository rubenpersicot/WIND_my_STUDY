from display_tools import *
# import os


if __name__ == "__main__":
    display_3D_district()
    display_mesh()
    display_velocity_slice_x()
    for z in [1, 5, 10, 15, 20]:
        display_velocity_slice_z(z)