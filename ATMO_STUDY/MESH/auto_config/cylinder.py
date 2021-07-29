# Useful modules
import salome
from salome.geom import geomBuilder
from salome.smesh import smeshBuilder


# SALOME initialisation
salome.salome_init()
geompy = geomBuilder.New()
gg = salome.ImportComponentGUI("GEOM")
smesh = smeshBuilder.New()


# Cylinder class
class Cylinder:
    def __init__(self, x, y, z, height, radius, name="Cylinder"):
        self.x = x
        self.y = y
        self.z = z
        self.height = height
        self.radius = radius
        self.name = name

    def create_cylinder(self):
        vertex_bot_center = geompy.MakeVertex(self.x, self.y, self.z)
        vertex_top_center = geompy.MakeVertex(self.x, self.y, self.z + 1)
        vector_cylinder = geompy.MakeVector(vertex_bot_center, vertex_top_center)
        return geompy.MakeCylinder(vertex_bot_center, vector_cylinder, self.radius, self.height)

    def add_to_study(self):
        geompy.addToStudy(self.create_cylinder(), self.name)
