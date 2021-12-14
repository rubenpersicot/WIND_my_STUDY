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
from paraview.simple import *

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

# Size
image_size = 1000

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


def set_background_color():
    colorPalette = GetSettingsProxy('ColorPalette')
    colorPalette.Background = white
    # Properties modified on colorPalette
    colorPalette.Text = [0.0, 0.0, 0.0]


def set_color_bar(velocityLUT, renderView1):
    velocityLUTColorBar = GetScalarBar(velocityLUT, renderView1)
    velocityLUTColorBar.Title = 'Velocity'
    velocityLUTColorBar.ComponentTitle = 'Magnitude'
    # Properties modified on velocityLUTColorBar
    velocityLUTColorBar.ComponentTitle = 'Magnitude (m/s)'
    velocityLUTColorBar.TitleColor = [0.0, 0.0, 0.0]
    velocityLUTColorBar.TitleBold = 1
    velocityLUTColorBar.LabelColor = [0.0, 0.0, 0.0]

    # Properties modified on velocityLUTColorBar
    velocityLUTColorBar.ScalarBarThickness = 15

    # Properties modified on velocityLUTColorBar
    velocityLUTColorBar.ScalarBarLength = 0.9

    # Properties modified on velocityLUTColorBar
    velocityLUTColorBar.AutoOrient = 0
    velocityLUTColorBar.Orientation = 'Horizontal'

    # Properties modified on velocityLUTColorBar
    velocityLUTColorBar.TitleJustification = 'Centered'

    # Properties modified on velocityLUTColorBar
    velocityLUTColorBar.WindowLocation = 'LowerCenter'

    # Properties modified on velocityLUTColorBar
    velocityLUTColorBar.TextPosition = 'Ticks left/bottom, annotations right/top'

    # Apply a preset using its name. Note this may not work as expected when presets have duplicate names.
    # velocityLUT.ApplyPreset('Jet', True)
    velocityLUT.RGBPoints = [0, 0.09196462898885047, 0.5776239907727797, 0.3041138023836986,
                             1, 0.3415609381007307, 0.712725874663591, 0.3736255286428297,
                             2, 0.5771626297577857, 0.8186851211072665, 0.40761245674740487,
                             3, 0.7803921568627452, 0.906805074971165, 0.4994232987312573,
                             4, 0.9327950788158401, 0.9717031910803537, 0.6570549788542869,
                             5, 0.9982314494425221, 0.9451749327181853, 0.6570549788542868,
                             6, 0.9946943483275663, 0.8092272202998847, 0.48696655132641287,
                             7, 0.9817762399077278, 0.6073817762399077, 0.34579008073817763,
                             8, 0.9345636293733179, 0.38054594386774315, 0.24121491733948483,
                             9, 0.8239138792772011, 0.16978085351787775, 0.15255670895809306]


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


def flat_view_1():
    camera = GetActiveCamera()
    camera.SetPosition(0, -1000, 200)
    camera.SetFocalPoint(0, 0, 100)
    camera.SetViewUp(0, 0, 1)
    camera.SetParallelScale(1859.919181539235)


def flat_view_2():
    camera = GetActiveCamera()
    camera.SetPosition(0, 1000, 200)
    camera.SetFocalPoint(0, 0, 100)
    camera.SetViewUp(0, 0, 1)
    camera.SetParallelScale(1859.919181539235)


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
                       ImageResolution=[image_size, image_size])
        top_view_2()
        SaveScreenshot(str(Path(path, "top_view_2.png")), render_view,
                       ImageResolution=[image_size, image_size])
        top_view_3()
        SaveScreenshot(str(Path(path, "top_view_3.png")), render_view,
                       ImageResolution=[image_size, image_size])
        top_view_4()
        SaveScreenshot(str(Path(path, "top_view_4.png")), render_view,
                       ImageResolution=[image_size, image_size])
    if flat_bool:
        flat_view_1()
        SaveScreenshot(str(Path(path, "flat_view_1.png")), render_view,
                       ImageResolution=[image_size, image_size])
        flat_view_2()
        SaveScreenshot(str(Path(path, "flat_view_2.png")), render_view,
                       ImageResolution=[image_size, image_size])
        flat_view_3()
        SaveScreenshot(str(Path(path, "flat_view_3.png")), render_view,
                       ImageResolution=[image_size, image_size])
        flat_view_4()
        SaveScreenshot(str(Path(path, "flat_view_4.png")), render_view,
                       ImageResolution=[image_size, image_size])


def add_stream(render_view, bool_tube=False):
    """
    Add streams on a given render view
    """
    # create a new 'EnSight Reader'
    rESULTS_FLUID_DOMAINcase = EnSightReader(registrationName='RESULTS_FLUID_DOMAIN.case',
                                             CaseFileName='/home/wind/code/WIND_my_STUDY/RUN_ATMO_STUDY/ATMO_STUDY'
                                                          '/CASE_RUN/RESU/' + study_name +
                                                          '_theta_000/postprocessing/RESULTS_FLUID_DOMAIN.case')
    rESULTS_FLUID_DOMAINcase.CellArrays = ['mpi_rank_id', 'volume_zone_id', 'Velocity', 'Pressure', 'k', 'epsilon',
                                           'Density', 'TurbVisc', 'CourantNb', 'FourierNb', 'total_pressure',
                                           'Z_ground', 'Meteo_pressure', 'Meteo_density', 'Meteo_Temperature',
                                           'Meteo_pot_Temperature', 'Meteo_velocity', 'Meteo_TKE', 'Meteo_epsilon']

    # get animation scene
    animationScene1 = GetAnimationScene()

    # update animation scene based on data timesteps
    animationScene1.UpdateAnimationUsingDataTimeSteps()

    # show data in view
    rESULTS_FLUID_DOMAINcaseDisplay = Show(rESULTS_FLUID_DOMAINcase, render_view, 'UnstructuredGridRepresentation')

    # get color transfer function/color map for 'mpi_rank_id'
    mpi_rank_idLUT = GetColorTransferFunction('mpi_rank_id')
    mpi_rank_idLUT.RGBPoints = [0.0, 0.231373, 0.298039, 0.752941, 15.0, 0.865003, 0.865003, 0.865003, 30.0, 0.705882,
                                0.0156863, 0.14902]
    mpi_rank_idLUT.ScalarRangeInitialized = 1.0

    # get opacity transfer function/opacity map for 'mpi_rank_id'
    mpi_rank_idPWF = GetOpacityTransferFunction('mpi_rank_id')
    mpi_rank_idPWF.Points = [0.0, 0.0, 0.5, 0.0, 30.0, 1.0, 0.5, 0.0]
    mpi_rank_idPWF.ScalarRangeInitialized = 1

    # trace defaults for the display properties.
    rESULTS_FLUID_DOMAINcaseDisplay.Representation = 'Surface'
    rESULTS_FLUID_DOMAINcaseDisplay.ColorArrayName = ['CELLS', 'mpi_rank_id']
    rESULTS_FLUID_DOMAINcaseDisplay.LookupTable = mpi_rank_idLUT
    rESULTS_FLUID_DOMAINcaseDisplay.SelectTCoordArray = 'None'
    rESULTS_FLUID_DOMAINcaseDisplay.SelectNormalArray = 'None'
    rESULTS_FLUID_DOMAINcaseDisplay.SelectTangentArray = 'None'
    rESULTS_FLUID_DOMAINcaseDisplay.OSPRayScaleFunction = 'PiecewiseFunction'
    rESULTS_FLUID_DOMAINcaseDisplay.SelectOrientationVectors = 'Velocity'
    rESULTS_FLUID_DOMAINcaseDisplay.ScaleFactor = 231.37037353515626
    rESULTS_FLUID_DOMAINcaseDisplay.SelectScaleArray = 'mpi_rank_id'
    rESULTS_FLUID_DOMAINcaseDisplay.GlyphType = 'Arrow'
    rESULTS_FLUID_DOMAINcaseDisplay.GlyphTableIndexArray = 'mpi_rank_id'
    rESULTS_FLUID_DOMAINcaseDisplay.GaussianRadius = 11.568518676757813
    rESULTS_FLUID_DOMAINcaseDisplay.SetScaleArray = [None, '']
    rESULTS_FLUID_DOMAINcaseDisplay.ScaleTransferFunction = 'PiecewiseFunction'
    rESULTS_FLUID_DOMAINcaseDisplay.OpacityArray = [None, '']
    rESULTS_FLUID_DOMAINcaseDisplay.OpacityTransferFunction = 'PiecewiseFunction'
    rESULTS_FLUID_DOMAINcaseDisplay.DataAxesGrid = 'GridAxesRepresentation'
    rESULTS_FLUID_DOMAINcaseDisplay.PolarAxes = 'PolarAxesRepresentation'
    rESULTS_FLUID_DOMAINcaseDisplay.ScalarOpacityFunction = mpi_rank_idPWF
    rESULTS_FLUID_DOMAINcaseDisplay.ScalarOpacityUnitDistance = 44.427275005735765
    rESULTS_FLUID_DOMAINcaseDisplay.OpacityArrayName = ['CELLS', 'mpi_rank_id']
    rESULTS_FLUID_DOMAINcaseDisplay.ExtractedBlockIndex = 1

    # show color bar/color legend
    rESULTS_FLUID_DOMAINcaseDisplay.SetScalarBarVisibility(render_view, True)

    # update the view to ensure updated data information
    render_view.Update()

    # create a new 'Stream Tracer'
    streamTracer1 = StreamTracer(registrationName='StreamTracer1', Input=rESULTS_FLUID_DOMAINcase,
                                 SeedType='Point Cloud')
    streamTracer1.Vectors = ['CELLS', 'Velocity']
    streamTracer1.MaximumStreamlineLength = 2313.7037353515625

    # show data in view
    streamTracer1Display = Show(streamTracer1, render_view, 'GeometryRepresentation')

    # trace defaults for the display properties.
    streamTracer1Display.Representation = 'Surface'
    streamTracer1Display.ColorArrayName = [None, '']
    streamTracer1Display.SelectTCoordArray = 'None'
    streamTracer1Display.SelectNormalArray = 'None'
    streamTracer1Display.SelectTangentArray = 'None'
    streamTracer1Display.OSPRayScaleArray = 'AngularVelocity'
    streamTracer1Display.OSPRayScaleFunction = 'PiecewiseFunction'
    streamTracer1Display.SelectOrientationVectors = 'Normals'
    streamTracer1Display.ScaleFactor = 231.13876953125
    streamTracer1Display.SelectScaleArray = 'AngularVelocity'
    streamTracer1Display.GlyphType = 'Arrow'
    streamTracer1Display.GlyphTableIndexArray = 'AngularVelocity'
    streamTracer1Display.GaussianRadius = 11.5569384765625
    streamTracer1Display.SetScaleArray = ['POINTS', 'AngularVelocity']
    streamTracer1Display.ScaleTransferFunction = 'PiecewiseFunction'
    streamTracer1Display.OpacityArray = ['POINTS', 'AngularVelocity']
    streamTracer1Display.OpacityTransferFunction = 'PiecewiseFunction'
    streamTracer1Display.DataAxesGrid = 'GridAxesRepresentation'
    streamTracer1Display.PolarAxes = 'PolarAxesRepresentation'

    # init the 'PiecewiseFunction' selected for 'ScaleTransferFunction'
    streamTracer1Display.ScaleTransferFunction.Points = [0.0, 0.0, 0.5, 0.0, 1.1757813367477812e-38, 1.0, 0.5, 0.0]

    # init the 'PiecewiseFunction' selected for 'OpacityTransferFunction'
    streamTracer1Display.OpacityTransferFunction.Points = [0.0, 0.0, 0.5, 0.0, 1.1757813367477812e-38, 1.0, 0.5, 0.0]

    # hide data in view
    Hide(rESULTS_FLUID_DOMAINcase, render_view)

    # update the view to ensure updated data information
    render_view.Update()

    # set scalar coloring
    ColorBy(streamTracer1Display, ('POINTS', 'Velocity', 'Magnitude'))

    # rescale color and/or opacity maps used to include current data range
    streamTracer1Display.RescaleTransferFunctionToDataRange(True, False)

    # show color bar/color legend
    streamTracer1Display.SetScalarBarVisibility(render_view, True)

    # get color transfer function/color map for 'Velocity'
    velocityLUT = GetColorTransferFunction('Velocity')
    velocityLUT.RGBPoints = [5.831805116674645, 0.231373, 0.298039, 0.752941, 7.2959981620180585, 0.865003, 0.865003,
                             0.865003, 8.760191207361473, 0.705882, 0.0156863, 0.14902]
    velocityLUT.ScalarRangeInitialized = 1.0
    set_color_bar(velocityLUT, render_view)

    # get opacity transfer function/opacity map for 'Velocity'
    velocityPWF = GetOpacityTransferFunction('Velocity')
    velocityPWF.Points = [5.831805116674645, 0.0, 0.5, 0.0, 8.760191207361473, 1.0, 0.5, 0.0]
    velocityPWF.ScalarRangeInitialized = 1

    # toggle 3D widget visibility (only when running from the GUI)
    Show3DWidgets(proxy=streamTracer1.SeedType)

    # Properties modified on streamTracer1
    streamTracer1.SeedType = 'Point Cloud'
    streamTracer1.SeedType.Center = [0, 0, -100]
    streamTracer1.SeedType.Radius = 250
    streamTracer1.SeedType.NumberOfPoints = 500
    # update the view to ensure updated data information
    render_view.Update()

    # Rescale transfer function
    velocityLUT.RescaleTransferFunction(0.03903792307354749, 8.973426229261388)

    # Rescale transfer function
    velocityPWF.RescaleTransferFunction(0.03903792307354749, 8.973426229261388)

    # toggle 3D widget visibility (only when running from the GUI)
    Hide3DWidgets(proxy=streamTracer1.SeedType)

    # Properties modified on streamTracer1
    streamTracer1.MaximumStreamlineLength = 2082.3333618164065

    # Rescale transfer function
    velocityLUT.RescaleTransferFunction(0.03903792307354749, 9.189043010466058)

    # Rescale transfer function
    velocityPWF.RescaleTransferFunction(0.03903792307354749, 9.189043010466058)

    # Properties modified on streamTracer1Display
    streamTracer1Display.Opacity = 0.5

    # get layout
    layout1 = GetLayout()

    # layout/tab size in pixels
    layout1.SetSize(image_size, image_size)

    if bool_tube == True:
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
