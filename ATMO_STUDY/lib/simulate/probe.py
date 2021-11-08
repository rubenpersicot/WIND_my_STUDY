import os
import numpy as np
import matplotlib.pyplot as plt
import shapefile
from shapely.geometry import shape, LineString, Point
from simulate_parameters import *


def create_cs_setup():
    f = open(str(cs_setup_path), "r")
    copy = open(str(new_cs_run_setup_path), "wt")
    line = f.read()
    copy.write(str(line))
    f.close()
    copy.close()


def create_post_directory():
    post_study_path = Path(POST_path, name + "_{:%Y_%m_%d_%H_%M_%S}".format(datetime.now()))
    os.mkdir(str(post_study_path))
    return post_study_path


def get_origin(file="centroid_coordinates.shp"):
    """
    Open a shapefile and return its barycenter
    @param file: str
        Name of the shapefile located in WIND_MY_STUDY/ATMO_STUDY/MESH/shapefile/
    @return: List containing the x,y coordinates of the barycenter
    """
    if computation_mode == "study":
        return [0, 0]
    else:
        shapes = shapefile.Reader(str(Path(shapefile_path, file)))
        features = shapes.shapeRecords()
        for feature in features:
            building = feature.shape.__geo_interface__
            shp_geom = shape(building)
            if shp_geom.type == 'Point':
                return [shp_geom.x, shp_geom.y]
            else:
                return "Error: the shapefile describing the centroid of the domain is invalid"


def probes_display(x_coordinates, y_coordinates, v_x, v_y, star_building_number, post_study_path):
    number_of_probes = len(x_coordinates)
    grey_WmR = [133 / 255, 136 / 255, 155 / 255]
    blue_WmR = [74 / 255, 174 / 255, 223 / 255]
    probes_id_full = np.arange(1, number_of_probes, 1)
    probes_id_10 = np.linspace(1, number_of_probes - 5, 10)
    # probes_id_20 = np.linspace(1, number_of_probes - 5, 20)
    representations = {"full": probes_id_full, "sparse(10)": probes_id_10}#, "sparse(20)": probes_id_20}

    for display_mode in representations:
        fig = plt.figure(figsize=(10, 10))
        ax = fig.add_subplot(1, 1, 1)
        ax.plot(x_coordinates, y_coordinates, color=grey_WmR)
        probes_id = representations[display_mode]
        for i in probes_id:
            i = int(i)
            ax.scatter(x_coordinates[i] + v_x[i],
                       y_coordinates[i] + v_y[i],
                       color=blue_WmR,
                       marker="x")
            ax.annotate(str(i),
                        (x_coordinates[i] + v_x[i], y_coordinates[i] + v_y[i]),
                        (x_coordinates[i] + 2 * v_x[i], y_coordinates[i] + 2 * v_y[i]),
                        color=blue_WmR,
                        arrowprops={"arrowstyle": "->"})
        plt.title("Probes location on star building " + str(star_building_number) +
                  " - " + display_mode + " representation")
        plt.axis("equal")
        plt.grid()
        file_path = Path(post_study_path, "star_building_" + str(star_building_number) + "_" + display_mode + ".png")
        plt.savefig(str(file_path))
        # plt.show()


def indent(elem, level=0):
    i = "\n" + level * "  "
    if len(elem):
        if not elem.text or not elem.text.strip():
            elem.text = i + "  "
        if not elem.tail or not elem.tail.strip():
            elem.tail = i
        for elem in elem:
            indent(elem, level + 1)
        if not elem.tail or not elem.tail.strip():
            elem.tail = i
    else:
        if level and (not elem.tail or not elem.tail.strip()):
            elem.tail = i


def probes_to_setup(star_building_number, cs_boxes, starting_id):
    cs_tree = ET.parse(str(new_cs_run_setup_path))
    cs_root = cs_tree.getroot()
    solution_domain = cs_root.find("solution_domain")
    volumic_conditions = solution_domain.find("volumic_conditions")
    for id, cs_box in enumerate(cs_boxes):
        zone = ET.SubElement(volumic_conditions, "zone",
                             {"label": "Probe_Star_building_" + str(star_building_number) + "_" + str(id+1),
                              "id": str(starting_id + id + 2),
                              "initialization": "off",
                              "head_losses": "off",
                              "porosity": "off",
                              "momentum_source_term": "off",
                              "thermal_source_term": "off",
                              "scalar_source_term": "off",
                              "groundwater_law": "off",
                              "physical_properties": "off",
                              "solid": "off",
                              "initial_value": "off"})
        zone.text = "box[{0}, {1}, {2}, {3}, {4}, {5}, {6}, {7}, {8}, {9}, {10}, {11}]".format(cs_boxes[id][0],
                                                                                               cs_boxes[id][1],
                                                                                               cs_boxes[id][2],
                                                                                               cs_boxes[id][3],
                                                                                               cs_boxes[id][4],
                                                                                               cs_boxes[id][5],
                                                                                               cs_boxes[id][6],
                                                                                               cs_boxes[id][7],
                                                                                               cs_boxes[id][8],
                                                                                               cs_boxes[id][9],
                                                                                               cs_boxes[id][10],
                                                                                               cs_boxes[id][11])
        indent(volumic_conditions)
        cs_tree.write(str(new_cs_run_setup_path))


def probe():
    # Create a new setup file
    create_cs_setup()

    # Create a directory to save figure
    post_study_path = create_post_directory()

    # Recover the study's origin
    origin = get_origin()

    # Recover the buidings' shape
    shapes = shapefile.Reader(str(Path(shapefile_path, "star_buildings.shp")))
    features = shapes.shapeRecords()
    starting_id = 0
    for star_building_number, feature in enumerate(features):
        building = feature.shape.__geo_interface__
        shp_geom = shape(building)
        coordinates = shp_geom.exterior.coords[:-1]
        line = LineString(coordinates)
        # Required piece of code to close the string
        first_point = shp_geom.exterior.coords[:-1][0]
        last_point = shp_geom.exterior.coords[:-1][-1]
        closure_line = LineString([first_point, last_point])

        distance_delta = 1
        distances = np.arange(0, line.length, distance_delta)
        points = [line.interpolate(distance) for distance in distances] + [line.boundary[1]]
        closure_distance = np.arange(0, closure_line.length, distance_delta)
        closure_points = [closure_line.interpolate(distance) for distance in closure_distance] + [
            closure_line.boundary[1]]
        closure_points.reverse()
        all_points = points[:-1] + closure_points

        # Create Code_Saturne boxes
        # cs_boxes =  [[x1, y1, z1, u1_x, u1_y, u1_z, v1_x, v1_y, v1_z, w1_x, w1_y, w1_z],
        #               ...
        #               [xn, yn, zn, un_x, un_y, un_z, vn_x, vn_y, vn_z, wn_x, wn_y, wn_z]]
        number_of_probes = len(all_points)
        cs_boxes = np.zeros((number_of_probes, 12))
        x_coordinates = np.array([point.x for point in all_points])
        y_coordinates = np.array([point.y for point in all_points])
        u_x = x_coordinates - np.roll(x_coordinates, 1)
        u_y = y_coordinates - np.roll(y_coordinates, 1)
        v_x = np.zeros(number_of_probes)
        v_y = np.zeros(number_of_probes)
        # Loop required to place the probe outside of the building
        for i in range(number_of_probes):
            v_x_i = np.sqrt(1 / (1 + (u_x[i] / (u_y[i] + 0.001)) ** 2))
            v_y_i = -u_x[i] * v_x_i / (u_y[i] + 0.001)
            outter_point = Point(x_coordinates[i] + v_x_i, y_coordinates[i] + v_y_i)
            if shp_geom.contains(outter_point):
                v_x[i] = -v_x_i
                v_y[i] = -v_y_i
            else:
                v_x[i] = v_x_i
                v_y[i] = v_y_i

        cs_boxes[:, 0] = x_coordinates - origin[0]
        cs_boxes[:, 1] = y_coordinates - origin[1]
        cs_boxes[:, 2] = feature.record[18]
        cs_boxes[:, 3] = u_x
        cs_boxes[:, 4] = u_y
        cs_boxes[:, 6] = v_x
        cs_boxes[:, 7] = v_y
        cs_boxes[:, -1] = 2

        # Generate and save figure
        probes_display(x_coordinates, y_coordinates, v_x, v_y, star_building_number + 1, post_study_path)

        #  Write in the new setup file, fill the information relative to each probe
        probes_to_setup(star_building_number + 1, cs_boxes, starting_id)
        starting_id += number_of_probes


if __name__ == "__main__":
    probe()
