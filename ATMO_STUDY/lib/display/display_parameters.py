#!/usr/bin/env python
# -*- coding: utf-8 -*-

"""
This module gathers the required parameters to perform a post-processing step meant to display study views with style.
"""

# Authorship information
__author__ = "Ruben Persicot"
__credits__ = ["Antoine Brichot, Benoît Cuilhé, Ruben Persicot"]
__license__ = "Not defined"
__version__ = "1.0"
__maintainer__ = "Ruben Persicot"
__email__ = "antoine.brichot@windmyroof.com"
__status__ = "Production"

import numpy as np
from pathlib import Path
import xml.etree.ElementTree as ET
import xmltodict
from paraview.simple import *
from math import cos, sin, pi, sqrt

# Paths
# Working directories
current_path = Path.cwd()
ATMO_STUDY_path = Path(current_path).parents[1]
WIND_STUDY_path = Path(current_path).parents[2]
ATMO_STUDY_2_path = Path(WIND_STUDY_path, "RUN_ATMO_STUDY/ATMO_STUDY")
CASE_PREPRO_path = Path(ATMO_STUDY_2_path, "CASE_PREPRO")
boundary_groups_path = Path(CASE_PREPRO_path, "RESU/prepro/postprocessing/BOUNDARY_GROUPS.case")
CASE_RUN_path = Path(ATMO_STUDY_2_path, "CASE_RUN")
RESU_path = Path(CASE_RUN_path, "RESU")
POST_path = Path(ATMO_STUDY_2_path, "POST")
district_3D_path = Path(POST_path, "3D_District")
mesh_path = Path(POST_path, "mesh")
stream_path = Path(POST_path, "stream")
mesh_stream_path = Path(POST_path, "mesh_stream")
velocity_x_path = Path(POST_path, "x_velocity")
velocity_z_path = Path(POST_path, "z_velocity")
setup_path = Path(WIND_STUDY_path, "SETUP_my_ROOF.xml")

# Collect parameters
# Global parameters
tree = ET.parse(str(setup_path))
root = tree.getroot()
study_name = root.attrib["name"]
computation_mode = root.attrib["computation_mode"]

# Parameters for the display package
tree = ET.parse(str(setup_path))
root = tree.getroot()
name = root.attrib["name"]
package = root.find('display')
package_parameters = package.find('parameters').attrib

# Handling translations
lang = package_parameters["lang"]
# print(lang)
# print(Path(current_path, 'locale', lang + '.xml'))

try:
    with open(Path(current_path, 'locale', lang + '.xml')) as lang_xml:
        lang_dict = xmltodict.parse(lang_xml.read(), xml_attribs=True)['lang_dict']

except FileNotFoundError:
    print("Translation for Display package does not exist.")
    print("Please translate fr.xml to " + lang + " and execute display package again.")
    exit(1)

# Size
image_size = 1000
precision = 3

# Colors
black = [0, 0, 0]
white = [1, 1, 1]
WmR_green = np.array((0, 157, 91)) / 256
WmR_turquoise = np.array((0, 168, 172)) / 256
WmR_light_blue = np.array((0, 148, 192)) / 256
WmR_medium_blue = np.array((0, 167, 211)) / 256
WmR_dark_blue = np.array((37, 89, 165)) / 256
WmR_dark_grey = np.array((78, 91, 92)) / 256
WmR_light_grey = np.array((218, 223, 224)) / 256
WmR_light_grey_2 = np.array((108, 213, 214)) / 256


def import_boundaries():
    # create a new 'EnSight Reader'
    bOUNDARY_GROUPScas = EnSightReader(registrationName='BOUNDARY_GROUPS.case',
                                       CaseFileName=str(boundary_groups_path))

    # get active view
    renderView = GetActiveViewOrCreate('RenderView')

    # show data in view
    Show(bOUNDARY_GROUPScas, renderView, 'UnstructuredGridRepresentation')

    # reset view to fit data
    renderView.ResetCamera()

    # update the view to ensure updated data information
    renderView.Update()

    # hide data in view
    Hide(bOUNDARY_GROUPScas, renderView)

    # update the view to ensure updated data information
    renderView.Update()

    return bOUNDARY_GROUPScas, renderView


def import_results(results_path, renderView):
    # create a new 'EnSight Reader'
    bOUNDARY_GROUPScas = EnSightReader(registrationName='BOUNDARY_GROUPS.case',
                                       CaseFileName=results_path)

    # show data in view
    Show(bOUNDARY_GROUPScas, renderView, 'UnstructuredGridRepresentation')

    # reset view to fit data
    renderView.ResetCamera()

    # update the view to ensure updated data information
    renderView.Update()

    # hide data in view
    Hide(bOUNDARY_GROUPScas, renderView)

    # update the view to ensure updated data information
    renderView.Update()

    return bOUNDARY_GROUPScas


def make_clip(inpt, cut_radius):
    # create a new 'Clip'
    clp = Clip(registrationName='Clip1', Input=inpt)
    clp.ClipType = 'Cylinder'
    clp.Scalars = ['POINTS', '']
    clp.ClipType.Center = [0.0, 0.0, 0.0]
    clp.ClipType.Axis = [0.0, 0.0, 1.0]
    original_radius = clp.ClipType.Radius
    clp.ClipType.Radius = cut_radius
    zoom_fact = max(1, original_radius / cut_radius)

    return clp, zoom_fact


def set_background_color():
    colorPalette = GetSettingsProxy('ColorPalette')
    colorPalette.Background = white
    # Properties modified on colorPalette
    colorPalette.Text = [0.0, 0.0, 0.0]


def clean_presets(pre):
    """
    Remove a given colormap preset from Paraview colormap presets list
    @param pre: str
        name of colormap preset to delete
    """
    # get all colormap presets
    presets = GetLookupTableNames()
    instances = []

    # find all preset instances in colormap presets list
    for preset in range(len(presets)):
        if pre == presets[preset]:
            instances.append(preset)

    # reverse list for proper delete
    instances.reverse()

    # remove all instances of colormap preset
    for i in instances:
        servermanager.vtkSMTransferFunctionPresets.GetInstance().RemovePreset(i)


def set_color_bar_speed(LUT, renderView):
    """
    Set up a properly formatted scalar bar for velocity
    @param LUT: Paraview Lookup Table
        LUT to base scalar bar on
    @param renderView: Paraview View
        current view to set up scalar bar in
    """

    # Create scalar bar for given LUT
    LUTColorBar = GetScalarBar(LUT, renderView)

    # Properties modified on LUTColorBar
    LUTColorBar.Title = lang_dict['wind_speed'] + ' (' + lang_dict['speed_units'] + ')'
    # LUTColorBar.ComponentTitle = '- TEST'
    LUTColorBar.TitleColor = [0.0, 0.0, 0.0]
    LUTColorBar.TitleBold = 1
    LUTColorBar.LabelColor = [0.0, 0.0, 0.0]
    LUTColorBar.ScalarBarThickness = 15
    LUTColorBar.ScalarBarLength = 0.5
    LUTColorBar.AutoOrient = 0
    LUTColorBar.Orientation = 'Horizontal'
    LUTColorBar.TitleJustification = 'Centered'
    LUTColorBar.WindowLocation = 'LowerCenter'
    LUTColorBar.TextPosition = 'Ticks left/bottom, annotations right/top'
    LUTColorBar.AutomaticLabelFormat = 0
    LUTColorBar.LabelFormat = '%2.0g'
    LUTColorBar.RangeLabelFormat = '%2.0g'

    # Apply a preset using its name. Note this may not work as expected when presets have duplicate names.
    # The above code will look for presets with duplicates names.
    # Once erased, restore is impossible without going through export with Paraview GUI.
    preset_color = 'RdYlGn_r'
    if preset_color in GetLookupTableNames():
        clean_presets(preset_color)
    ImportPresets(preset_color + '.json')
    LUT.ApplyPreset(preset_color, True)

    return LUTColorBar


def set_color_bar_rugosity(LUT, renderView):
    """
    Set up a properly formatted scalar bar for rugosity
    @param LUT: Paraview Lookup Table
        LUT to base scalar bar on
    @param renderView: Paraview View
        current view to set up scalar bar in
    """

    # Create scalar bar for given LUT
    LUTColorBar = GetScalarBar(LUT, renderView)

    # Properties modified on LUTColorBar
    LUTColorBar.Title = lang_dict['rugosity']
    LUTColorBar.ComponentTitle = lang_dict['rugosity_units']
    LUTColorBar.TitleColor = [0.0, 0.0, 0.0]
    LUTColorBar.TitleBold = 1
    LUTColorBar.LabelColor = [0.0, 0.0, 0.0]
    LUTColorBar.ScalarBarThickness = 15
    LUTColorBar.ScalarBarLength = 0.5
    LUTColorBar.AutoOrient = 0
    LUTColorBar.Orientation = 'Horizontal'
    LUTColorBar.TitleJustification = 'Centered'
    LUTColorBar.WindowLocation = 'LowerCenter'
    LUTColorBar.TextPosition = 'Ticks left/bottom, annotations right/top'
    LUTColorBar.UseCustomLabels = 1
    LUTColorBar.AutomaticLabelFormat = 0
    LUTColorBar.LabelFormat = '%2.2g'
    LUTColorBar.RangeLabelFormat = '%2.2g'

    # Label with interesting values for ground rugosity
    LUTColorBar.CustomLabels = [0.0, 0.05, 0.1, 0.3, 0.5, 0.6, 0.75, 1.2]

    # Apply a preset using its name. Note this may not work as expected when presets have duplicate names.
    # The above code will look for presets with duplicates names.
    # Once erased, restore is impossible without going through export with Paraview GUI.
    # If file 'preset_color.json' does not exist in directory, Paraview will use default 'Cool to Warm'.
    preset_color = 'Yellow_15'
    if preset_color in GetLookupTableNames():
        clean_presets(preset_color)
    ImportPresets(preset_color + '.json')
    LUT.ApplyPreset(preset_color, True)


def get_step(bounds):
    """
    Set up a properly formatted scalar bar for rugosity
    @param bounds: List(float)
        LUT to base scalar bar on
    @return xstep: int
        step for X axis
    @return ystep: int
        step for Y axis
    """
    if bounds[1] // 250 >= 10:
        xstep = 500
    elif bounds[1] // 250 >= 6:
        xstep = 250
    elif bounds[1] // 250 >= 4:
        xstep = 200
    else:
        xstep = 100

    if bounds[3] // 250 >= 10:
        ystep = 500
    elif bounds[3] // 250 >= 6:
        ystep = 250
    elif bounds[3] // 250 >= 4:
        ystep = 200
    else:
        ystep = 100

    return xstep, ystep


def show_axis(proxy, renderView, tf=True, grid=False):
    """
    Show axes around display, for dimension scale visibility
    @param proxy: Paraview display
        Paraview display to show axes grid for
    @param renderView: Paraview View
        current view to show axes grid in
    @param tf: boolean
        switch for showing axes
    @param grid: boolean
        switch for showing grid
    """
    if tf:
        # Toggle Axes grid visibility and formatting
        renderView.AxesGrid.Visibility = 1
        renderView.AxesGrid.XTitle = '(' + lang_dict['distance_units'] + ')'
        renderView.AxesGrid.YTitle = '(' + lang_dict['distance_units'] + ')'
        renderView.AxesGrid.GridColor = WmR_dark_grey

        # Get bounding box of current display
        bounding_box = proxy.GetDataInformation().DataInformation.GetBounds()

        # Adjust axes limits
        renderView.AxesGrid.UseCustomBounds = 1
        delta = 1
        renderView.AxesGrid.CustomBounds = [(bounding_box[0] // 100 - delta) * 100,
                                            (bounding_box[1] // 100 + delta + 1) * 100,
                                            (bounding_box[2] // 100 - delta) * 100,
                                            (bounding_box[3] // 100 + delta + 1) * 100,
                                            10.0, 10.0]

        # Get most "pretty" steps for X and Y axes
        x_step, y_step = get_step(renderView.AxesGrid.CustomBounds)

        # Adjust X axis labels
        renderView.AxesGrid.XAxisUseCustomLabels = 1
        x_labels = np.arange(0, renderView.AxesGrid.CustomBounds[0], -1 * x_step).tolist()
        x_labels.reverse()
        x_labels.extend(np.arange(x_step, renderView.AxesGrid.CustomBounds[1], x_step).tolist())
        renderView.AxesGrid.XAxisLabels = x_labels

        # Adjust Y axis labels
        renderView.AxesGrid.YAxisUseCustomLabels = 1
        y_labels = np.arange(0, renderView.AxesGrid.CustomBounds[2], -1 * y_step).tolist()
        y_labels.reverse()
        y_labels.extend(np.arange(y_step, renderView.AxesGrid.CustomBounds[3], y_step).tolist())
        renderView.AxesGrid.YAxisLabels = y_labels

        # Adjust font size with precision level
        renderView.AxesGrid.XLabelFontSize = renderView.AxesGrid.XLabelFontSize * precision
        renderView.AxesGrid.YLabelFontSize = renderView.AxesGrid.YLabelFontSize * precision
        renderView.AxesGrid.XTitleFontSize = renderView.AxesGrid.XTitleFontSize * precision
        renderView.AxesGrid.YTitleFontSize = renderView.AxesGrid.YTitleFontSize * precision

        # Uncomment to debug print all methods for AxesGrid
        # print(dir(renderView.AxesGrid))

        # Toggle grid on display
        if grid:
            renderView.AxesGrid.ShowGrid = 1
        else:
            renderView.AxesGrid.ShowGrid = 0

    else:
        renderView.AxesGrid.Visibility = 0


# Dictionary to match boundary groups with their index in Paraview
groups_to_index = {"GROUND": 1, "GROUND_DISTRICT": 2, "IO": 3, "TOP": 4, "no_group": 5}


# Functions to set the camera for each view
def top_view_1():
    camera2 = GetActiveCamera()
    camera2.SetFocalPoint(0, 0, 0)
    camera2.SetPosition(-1000, 0, 1000)
    camera2.SetViewUp(0.46299937644392614, 0.0031857503933427197, 0.8863528802948446)
    camera2.SetParallelScale(4409.646960486348)


def top_view_2():
    camera2 = GetActiveCamera()
    camera2.SetFocalPoint(0, 0, 0)
    camera2.SetPosition(1000, 0, 1000)
    camera2.SetViewUp(0.46299937644392614, 0.0031857503933427197, 0.8863528802948446)
    camera2.SetParallelScale(4409.646960486348)


def top_view_3():
    camera2 = GetActiveCamera()
    camera2.SetFocalPoint(0, 0, 0)
    camera2.SetPosition(0, 1000, 1000)
    camera2.SetViewUp(0.008498154861250176, -0.5674990580869864, 0.8233301891916375)
    camera2.SetParallelScale(4409.646960486348)


def top_view_4():
    camera2 = GetActiveCamera()
    camera2.SetFocalPoint(0, 0, 0)
    camera2.SetPosition(0, -1000, 1000)
    camera2.SetViewUp(0.008498154861250176, -0.5674990580869864, 0.8233301891916375)
    camera2.SetParallelScale(4409.646960486348)


def get_xy(phi1, C=410):

    phi = phi1 % 360
    C1 = sin(phi/180.*pi) * C
    C2 = cos(phi/180.*pi) * C

    return C1, C2


def get_normal(phi1, C=10000):

    phi = phi1 % 360
    C2 = -1 * sin(phi/180.*pi) * C
    C1 = cos(phi/180.*pi) * C

    return C1, C2


def set_camera(angle, cam_distance=400, cam_height=200):

    camera = GetActiveCamera()

    x_cam, y_cam = get_xy(phi1=angle, C=cam_distance)

    camera.SetPosition(x_cam, y_cam, cam_height)
    camera.SetFocalPoint(0.28787137825480763, -22.387419363033754, 18.22948564257673)
    # camera.SetViewUp(-0.0915156787048487, 0.4179047509400331, 0.9038697360200418)
    camera.SetViewUp(0, 0, 0.9038697360200418)
    camera.SetParallelScale(2534.9279401833123)


def flat_view_1():
    camera = GetActiveCamera()
    # camera.SetPosition(0, -1000, 200)
    # camera.SetFocalPoint(0, 0, 100)
    # camera.SetViewUp(0, 0, 1)
    # camera.SetParallelScale(1859.919181539235)
    # camera.SetPosition(85.21013794459043, -423.8855914074233, 195.6418492897589)

    x_cam, y_cam = get_xy(70)

    camera.SetPosition(x_cam, y_cam, 195.6418492897589)
    camera.SetFocalPoint(0.28787137825480763, -22.387419363033754, 18.22948564257673)
    # camera.SetViewUp(-0.0915156787048487, 0.4179047509400331, 0.9038697360200418)
    camera.SetViewUp(0, 0, 0.9038697360200418)
    camera.SetParallelScale(2534.9279401833123)


def flat_view_2():
    camera = GetActiveCamera()
    # camera.SetPosition(0, 1000, 200)
    # camera.SetFocalPoint(0, 0, 100)
    # camera.SetViewUp(0, 0, 1)
    # camera.SetParallelScale(1859.919181539235)
    camera.SetPosition(-292.47731597011824, -335.0115954610764, 195.6418492897589)
    camera.SetFocalPoint(0.28787137825480763, -22.387419363033754, 18.22948564257673)
    camera.SetViewUp(0, 0, 0.9038697360200418)
    camera.SetParallelScale(2534.9279401833123)


def flat_view_3():
    camera2 = GetActiveCamera()
    camera2.SetPosition(1000, 0, 200)
    camera2.SetFocalPoint(0, 0, 100)
    camera2.SetViewUp(0.0, 0.0, 1)
    camera2.SetParallelScale(1859.919181539235)


def flat_view_4():
    camera2 = GetActiveCamera()
    camera2.SetPosition(-1000, 0, 200)
    camera2.SetFocalPoint(0, 0, 100)
    camera2.SetViewUp(0.0, 0.0, 1.0)
    camera2.SetParallelScale(1859.919181539235)


def paparazzi(path, render_view, top_bool=True, flat_bool=True):
    """
    Take a lots of screenshot, just like a paparazzi

    @param path: Path to folder in which to save screenshots
    @param render_view: Paraview's current render view
    @param top_bool: Boolean, indicates whether or not to save views taken from the top
    @param flat_bool: Boolean, indicates whether or not to save views taken from a lower point of view
    """
    if top_bool:
        top_view_1()
        SaveScreenshot(str(Path(path, "top_view_1.png")), render_view,
                       ImageResolution=[image_size * precision, image_size * precision])
        top_view_2()
        SaveScreenshot(str(Path(path, "top_view_2.png")), render_view,
                       ImageResolution=[image_size * precision, image_size * precision])
        top_view_3()
        SaveScreenshot(str(Path(path, "top_view_3.png")), render_view,
                       ImageResolution=[image_size * precision, image_size * precision])
        top_view_4()
        SaveScreenshot(str(Path(path, "top_view_4.png")), render_view,
                       ImageResolution=[image_size * precision, image_size * precision])
    if flat_bool:
        flat_view_1()
        SaveScreenshot(str(Path(path, "flat_view_1.png")), render_view,
                       ImageResolution=[image_size * precision, image_size * precision])
        flat_view_2()
        SaveScreenshot(str(Path(path, "flat_view_2.png")), render_view,
                       ImageResolution=[image_size * precision, image_size * precision])
        flat_view_3()
        SaveScreenshot(str(Path(path, "flat_view_3.png")), render_view,
                       ImageResolution=[image_size * precision, image_size * precision])
        flat_view_4()
        SaveScreenshot(str(Path(path, "flat_view_4.png")), render_view,
                       ImageResolution=[image_size * precision, image_size * precision])


def add_stream(simulation_path, renderView, bool_tube=False):
    """
    Add streams on a given render view
    """
    # create a new 'EnSight Reader'
    rESULTS_FLUID_DOMAINcase = EnSightReader(registrationName='RESULTS_FLUID_DOMAIN.case',
                                             CaseFileName=simulation_path + '/postprocessing/RESULTS_FLUID_DOMAIN.case')
    rESULTS_FLUID_DOMAINcase.CellArrays = ['Velocity']

    # show data in view
    rESULTS_FLUID_DOMAINcaseDisplay = Show(rESULTS_FLUID_DOMAINcase, renderView, 'UnstructuredGridRepresentation')

    # show color bar/color legend
    rESULTS_FLUID_DOMAINcaseDisplay.SetScalarBarVisibility(renderView, True)

    # update the view to ensure updated data information
    renderView.Update()

    # create a new 'Stream Tracer'
    streamTracer1 = StreamTracer(registrationName='StreamTracer1', Input=rESULTS_FLUID_DOMAINcase,
                                 SeedType='Point Cloud')
    streamTracer1.Vectors = ['CELLS', 'Velocity']
    streamTracer1.MaximumStreamlineLength = 2313.7037353515625  # à modifier

    # show data in view
    streamTracer1Display = Show(streamTracer1, renderView, 'GeometryRepresentation')

    # init the 'PiecewiseFunction' selected for 'ScaleTransferFunction'
    streamTracer1Display.ScaleTransferFunction.Points = [0.0, 0.0, 0.5, 0.0, 1.1757813367477812e-38, 1.0, 0.5, 0.0]

    # init the 'PiecewiseFunction' selected for 'OpacityTransferFunction'
    streamTracer1Display.OpacityTransferFunction.Points = [0.0, 0.0, 0.5, 0.0, 1.1757813367477812e-38, 1.0, 0.5, 0.0]

    # hide data in view
    Hide(rESULTS_FLUID_DOMAINcase, renderView)

    # update the view to ensure updated data information
    renderView.Update()

    # set scalar coloring
    ColorBy(streamTracer1Display, ('POINTS', 'Velocity', 'Magnitude'))

    # rescale color and/or opacity maps used to include current data range
    streamTracer1Display.RescaleTransferFunctionToDataRange(True, False)

    # show color bar/color legend
    streamTracer1Display.SetScalarBarVisibility(renderView, True)

    # toggle 3D widget visibility (only when running from the GUI)
    Show3DWidgets(proxy=streamTracer1.SeedType)

    # Properties modified on streamTracer1
    streamTracer1.SeedType = 'Point Cloud'
    streamTracer1.SeedType.Center = [0, -20, -170]
    streamTracer1.SeedType.Radius = 200
    streamTracer1.SeedType.NumberOfPoints = 10000
    # update the view to ensure updated data information
    renderView.Update()

    # toggle 3D widget visibility (only when running from the GUI)
    Hide3DWidgets(proxy=streamTracer1.SeedType)

    # Properties modified on streamTracer1
    streamTracer1.MaximumStreamlineLength = 2082.3333618164065

    # get color transfer function/color map for 'Velocity'
    velocityLUT = GetColorTransferFunction('Velocity')
    set_color_bar_speed(velocityLUT, renderView)
    velocityLUT.RescaleTransferFunction(0.0, 8.0)

    # get opacity transfer function/opacity map for 'Velocity'
    velocityPWF = GetOpacityTransferFunction('Velocity')
    # Rescale transfer function
    velocityPWF.RescaleTransferFunction(0.0, 8.0)

    # Properties modified on streamTracer1Display
    streamTracer1Display.Opacity = 1.0

    # get layout
    layout1 = GetLayout()

    # layout/tab size in pixels
    layout1.SetSize(image_size, image_size)

    if bool_tube:
        # create a new 'Tube'
        tube1 = Tube(registrationName='Tube1', Input=streamTracer1)
        tube1.Scalars = ['POINTS', 'AngularVelocity']
        tube1.Vectors = ['POINTS', 'Normals']
        tube1.Radius = 0.2
        # show data in view
        tube1Display = Show(tube1, renderView, 'GeometryRepresentation')

        # trace defaults for the display properties.
        tube1Display.Representation = 'Surface'
        tube1Display.ColorArrayName = ['POINTS', 'Velocity']
        tube1Display.LookupTable = velocityLUT
        tube1Display.SelectTCoordArray = 'None'
        tube1Display.SelectNormalArray = 'TubeNormals'
        tube1Display.SelectTangentArray = 'None'
        tube1Display.OSPRayScaleArray = 'AngularVelocity'
        tube1Display.OSPRayScaleFunction = 'PiecewiseFunction'
        tube1Display.SelectOrientationVectors = 'Normals'
        tube1Display.ScaleFactor = 518.7187744140625
        tube1Display.SelectScaleArray = 'AngularVelocity'
        tube1Display.GlyphType = 'Arrow'
        tube1Display.GlyphTableIndexArray = 'AngularVelocity'
        tube1Display.GaussianRadius = 25.935938720703124
        tube1Display.SetScaleArray = ['POINTS', 'AngularVelocity']
        tube1Display.ScaleTransferFunction = 'PiecewiseFunction'
        tube1Display.OpacityArray = ['POINTS', 'AngularVelocity']
        tube1Display.OpacityTransferFunction = 'PiecewiseFunction'
        tube1Display.DataAxesGrid = 'GridAxesRepresentation'
        tube1Display.PolarAxes = 'PolarAxesRepresentation'

        # init the 'PiecewiseFunction' selected for 'ScaleTransferFunction'
        tube1Display.ScaleTransferFunction.Points = [0.0, 0.0, 0.5, 0.0, 1.1757813367477812e-38, 1.0, 0.5, 0.0]

        # init the 'PiecewiseFunction' selected for 'OpacityTransferFunction'
        tube1Display.OpacityTransferFunction.Points = [0.0, 0.0, 0.5, 0.0, 1.1757813367477812e-38, 1.0, 0.5, 0.0]

        # hide data in view
        Hide(streamTracer1, renderView)

        # set active source
        SetActiveSource(streamTracer1)

        # update the view to ensure updated data information
        renderView.Update()

        # Rescale transfer function
        velocityLUT.RescaleTransferFunction(0.06259815271446599, 8.276776178249486)

        # Rescale transfer function
        velocityPWF.RescaleTransferFunction(0.06259815271446599, 8.276776178249486)

        # get layout
        layout1 = GetLayout()

        # layout/tab size in pixels
        layout1.SetSize(image_size, image_size)

    Delete(streamTracer1Display)
    del streamTracer1Display
    Delete(streamTracer1)
    del streamTracer1
    Delete(rESULTS_FLUID_DOMAINcaseDisplay)
    del rESULTS_FLUID_DOMAINcaseDisplay
    Delete(rESULTS_FLUID_DOMAINcase)
    del rESULTS_FLUID_DOMAINcase


def ResetSessions():
    pxm = servermanager.ProxyManager()
    pxm.UnRegisterProxies()
    del pxm
    Disconnect()
    Connect()


def add_text(inpt, renderView):
    # create a new 'Annotate Time Filter'
    annotateTimeFilter1 = AnnotateTimeFilter(registrationName='AnnotateTimeFilter1', Input=inpt)

    # Properties modified on annotateTimeFilter1
    annotateTimeFilter1.Format = 'Title'
    # annotateTimeFilter1.Shift = 1.0
    annotateTimeFilter1.Scale = 2.0

    # show data in view
    annotateTimeFilter1Display = Show(annotateTimeFilter1, renderView, 'TextSourceRepresentation')

    # Properties modified on annotateTimeFilter1Display
    annotateTimeFilter1Display.WindowLocation = 'UpperCenter'

    # update the view to ensure updated data information
    renderView.Update()

    return annotateTimeFilter1, annotateTimeFilter1Display
