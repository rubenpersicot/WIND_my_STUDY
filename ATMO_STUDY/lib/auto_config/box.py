# Useful modules
import salome
from salome.geom import geomBuilder
from salome.smesh import smeshBuilder


# SALOME initialisation
salome.salome_init()
geompy = geomBuilder.New()
gg = salome.ImportComponentGUI("GEOM")
smesh = smeshBuilder.New()


# Box class
class Box:
    def __init__(self, x, y, z, lx, ly, lz, name="Box"):
        self.x = x
        self.y = y
        self.z = z
        self.lx = lx
        self.ly = ly
        self.lz = lz
        self.name = name

    def vertices(self):
        vertex_0 = geompy.MakeVertex(self.x - self.lx / 2, self.y - self.ly / 2, self.z)
        vertex_1 = geompy.MakeVertex(self.x + self.lx / 2, self.y - self.ly / 2, self.z)
        vertex_2 = geompy.MakeVertex(self.x + self.lx / 2, self.y + self.ly / 2, self.z)
        vertex_3 = geompy.MakeVertex(self.x - self.lx / 2, self.y + self.ly / 2, self.z)
        vertex_4 = geompy.MakeVertex(self.x - self.lx / 2, self.y - self.ly / 2, self.z + self.lz)
        vertex_5 = geompy.MakeVertex(self.x + self.lx / 2, self.y - self.ly / 2, self.z + self.lz)
        vertex_6 = geompy.MakeVertex(self.x + self.lx / 2, self.y + self.ly / 2, self.z + self.lz)
        vertex_7 = geompy.MakeVertex(self.x - self.lx / 2, self.y + self.ly / 2, self.z + self.lz)
        return [vertex_0, vertex_1, vertex_2, vertex_3, vertex_4, vertex_5, vertex_6, vertex_7]

    def edges(self):
        # Edges
        # Bottom edges
        edge_01 = geompy.MakeEdge(self.vertices()[0], self.vertices()[1])
        edge_12 = geompy.MakeEdge(self.vertices()[1], self.vertices()[2])
        edge_23 = geompy.MakeEdge(self.vertices()[2], self.vertices()[3])
        edge_30 = geompy.MakeEdge(self.vertices()[3], self.vertices()[0])
        # Top edges
        edge_45 = geompy.MakeEdge(self.vertices()[4], self.vertices()[5])
        edge_56 = geompy.MakeEdge(self.vertices()[5], self.vertices()[6])
        edge_67 = geompy.MakeEdge(self.vertices()[6], self.vertices()[7])
        edge_74 = geompy.MakeEdge(self.vertices()[7], self.vertices()[4])
        # Vertical edges
        edge_04 = geompy.MakeEdge(self.vertices()[0], self.vertices()[4])
        edge_15 = geompy.MakeEdge(self.vertices()[1], self.vertices()[5])
        edge_26 = geompy.MakeEdge(self.vertices()[2], self.vertices()[6])
        edge_37 = geompy.MakeEdge(self.vertices()[3], self.vertices()[7])
        return [edge_01, edge_12, edge_23, edge_30, edge_45, edge_56, edge_67, edge_74, edge_04, edge_15, edge_26,
                edge_37]

    def walls(self):
        # Faces
        # Walls
        face_X1 = geompy.MakeQuad(self.edges()[3], self.edges()[11], self.edges()[7], self.edges()[8])
        face_X2 = geompy.MakeQuad(self.edges()[1], self.edges()[10], self.edges()[5], self.edges()[9])
        face_Y1 = geompy.MakeQuad(self.edges()[0], self.edges()[9], self.edges()[4], self.edges()[8])
        face_Y2 = geompy.MakeQuad(self.edges()[2], self.edges()[10], self.edges()[6], self.edges()[11])
        return [face_X1, face_X2, face_Y1, face_Y2]

    def walls_centers(self):
        wall_coordinates_1 = geompy.PointCoordinates(geompy.MakeCDG(self.walls()[0]))
        wall_coordinates_2 = geompy.PointCoordinates(geompy.MakeCDG(self.walls()[1]))
        wall_coordinates_3 = geompy.PointCoordinates(geompy.MakeCDG(self.walls()[2]))
        wall_coordinates_4 = geompy.PointCoordinates(geompy.MakeCDG(self.walls()[3]))
        wall_center_1 = geompy.MakeVertex(wall_coordinates_1[0], wall_coordinates_1[1], wall_coordinates_1[2])
        wall_center_2 = geompy.MakeVertex(wall_coordinates_2[0], wall_coordinates_2[1], wall_coordinates_2[2])
        wall_center_3 = geompy.MakeVertex(wall_coordinates_3[0], wall_coordinates_3[1], wall_coordinates_3[2])
        wall_center_4 = geompy.MakeVertex(wall_coordinates_4[0], wall_coordinates_4[1], wall_coordinates_4[2])
        return [wall_center_1, wall_center_2, wall_center_3, wall_center_4]

    def bottom(self):
        face_Z1 = geompy.MakeQuad(self.edges()[0], self.edges()[1], self.edges()[2], self.edges()[3])
        return face_Z1

    def roof(self):
        face_Z2 = geompy.MakeQuad(self.edges()[4], self.edges()[5], self.edges()[6], self.edges()[7])
        return face_Z2

    def roof_center(self):
        roof_coordinates = geompy.PointCoordinates(geompy.MakeCDG(self.roof()))
        return geompy.MakeVertex(roof_coordinates[0], roof_coordinates[1], roof_coordinates[2])

    def create_box(self):
        return geompy.MakeHexa(self.walls()[0], self.walls()[1], self.walls()[2], self.walls()[3], self.bottom(),
                               self.roof())
