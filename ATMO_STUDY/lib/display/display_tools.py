from display_parameters import *
import os


def display_3D_district():
    paraview.simple._DisableFirstRenderCameraReset()
    # create a new 'EnSight Reader'
    bOUNDARY_GROUPScase = EnSightReader(registrationName='BOUNDARY_GROUPS.case',
                                        CaseFileName=str(boundary_groups_path))

    # get active view
    renderView1 = GetActiveViewOrCreate('RenderView')

    # show data in view
    bOUNDARY_GROUPScaseDisplay = Show(bOUNDARY_GROUPScase, renderView1, 'UnstructuredGridRepresentation')

    # reset view to fit data
    renderView1.ResetCamera()

    # update the view to ensure updated data information
    renderView1.Update()

    # Set background color
    set_background_color()

    # set scalar coloring
    ColorBy(bOUNDARY_GROUPScaseDisplay, ('FIELD', 'vtkBlockColors'))

    # show color bar/color legend
    bOUNDARY_GROUPScaseDisplay.SetScalarBarVisibility(renderView1, True)

    # get color transfer function/color map for 'vtkBlockColors'
    vtkBlockColorsLUT = GetColorTransferFunction('vtkBlockColors')
    vtkBlockColorsLUT.InterpretValuesAsCategories = 1
    vtkBlockColorsLUT.AnnotationsInitialized = 1
    vtkBlockColorsLUT.Annotations = ['0', '0', '1', '1', '2', '2', '3', '3', '4', '4', '5', '5', '6', '6', '7', '7',
                                     '8', '8', '9', '9', '10', '10', '11', '11']
    vtkBlockColorsLUT.ActiveAnnotatedValues = ['0', '1', '2', '3', '4', '5', '6', '7', '8']
    vtkBlockColorsLUT.IndexedColors = [1.0, 1.0, 1.0, 1.0, 0.0, 0.0, 0.0, 1.0, 0.0, 0.0, 0.0, 1.0, 1.0, 1.0, 0.0, 1.0,
                                       0.0, 1.0, 0.0, 1.0, 1.0, 0.63, 0.63, 1.0, 0.67, 0.5, 0.33, 1.0, 0.5, 0.75, 0.53,
                                       0.35, 0.7, 1.0, 0.75, 0.5]

    # get opacity transfer function/opacity map for 'vtkBlockColors'
    vtkBlockColorsPWF = GetOpacityTransferFunction('vtkBlockColors')

    # create a new 'Extract Block' for WALLS and ROOF
    extractBlock2 = ExtractBlock(registrationName='ExtractBlock2', Input=bOUNDARY_GROUPScase)

    # Properties modified on extractBlock2
    extractBlock2.BlockIndices = [groups_to_index["ROOF"],
                                  groups_to_index["WALLS"]]

    # show data in view
    extractBlock2Display = Show(extractBlock2, renderView1, 'UnstructuredGridRepresentation')

    # hide data in view
    Hide(bOUNDARY_GROUPScase, renderView1)

    # update the view to ensure updated data information
    renderView1.Update()

    # set scalar coloring
    ColorBy(extractBlock2Display, ('FIELD', 'vtkBlockColors'))

    # show color bar/color legend
    extractBlock2Display.SetScalarBarVisibility(renderView1, True)

    # turn off scalar coloring
    ColorBy(extractBlock2Display, None)

    # Hide the scalar bar for this color map if no visible data is colored by it.
    HideScalarBarIfNotNeeded(vtkBlockColorsLUT, renderView1)

    # change solid color
    extractBlock2Display.AmbientColor = WmR_dark_grey
    extractBlock2Display.DiffuseColor = WmR_dark_grey

    # set active source
    SetActiveSource(bOUNDARY_GROUPScase)

    # create a new 'Extract Block' for STAR WALLS and STAR ROOF
    extractBlock3 = ExtractBlock(registrationName='ExtractBlock3', Input=bOUNDARY_GROUPScase)

    # Properties modified on extractBlock3
    extractBlock3.BlockIndices = [groups_to_index["STAR_WALLS"],
                                  groups_to_index["STAR_ROOF"]]

    # show data in view
    extractBlock3Display = Show(extractBlock3, renderView1, 'UnstructuredGridRepresentation')

    # trace defaults for the display properties.

    # hide data in view
    Hide(bOUNDARY_GROUPScase, renderView1)

    # update the view to ensure updated data information
    renderView1.Update()

    # set scalar coloring
    ColorBy(extractBlock3Display, ('FIELD', 'vtkBlockColors'))

    # show color bar/color legend
    extractBlock3Display.SetScalarBarVisibility(renderView1, True)

    # turn off scalar coloring
    ColorBy(extractBlock3Display, None)

    # Hide the scalar bar for this color map if no visible data is colored by it.
    HideScalarBarIfNotNeeded(vtkBlockColorsLUT, renderView1)

    # change solid color
    extractBlock3Display.AmbientColor = WmR_light_blue
    extractBlock3Display.DiffuseColor = WmR_light_blue

    # create a new 'Extract Block' for GROUND
    extractBlock1 = ExtractBlock(registrationName='ExtractBlock1', Input=bOUNDARY_GROUPScase)

    # Properties modified on extractBlock1
    extractBlock1.BlockIndices = groups_to_index["GROUND"]

    # show data in view
    extractBlock1Display = Show(extractBlock1, renderView1, 'UnstructuredGridRepresentation')

    # hide data in view
    Hide(bOUNDARY_GROUPScase, renderView1)

    # update the view to ensure updated data information
    renderView1.Update()

    # change solid color
    extractBlock1Display.AmbientColor = WmR_light_grey
    extractBlock1Display.DiffuseColor = WmR_light_grey

    # get layout
    layout1 = GetLayout()

    # layout/tab size in pixels
    layout1.SetSize(image_size, image_size)

    # top view
    camera = GetActiveCamera()
    camera.SetFocalPoint(0, 0, 0)
    camera.SetPosition = [0, -1000, 1000]
    # camera.Dolly(5)
    for camera_angle in [0, 90, 180, 270]:
        camera.Roll(camera_angle)
        screenshot_path = Path(district_3D_path, "top_view_{}.png".format(str(camera_angle)))
        SaveScreenshot(str(screenshot_path))

    # zoomed view
    ResetCamera()
    # layout/tab size in pixels
    camera_view_1()
    SaveScreenshot(str(Path(district_3D_path, "zoom_1.png")))
    camera_view_2()
    SaveScreenshot(str(Path(district_3D_path, "zoom_2.png")))
    camera_view_3()
    SaveScreenshot(str(Path(district_3D_path, "zoom_3.png")))
    camera_view_4()
    SaveScreenshot(str(Path(district_3D_path, "zoom_4.png")))

    # create a new 'EnSight Reader'
    rESULTS_FLUID_DOMAINcase = EnSightReader(registrationName='RESULTS_FLUID_DOMAIN.case',
                                             CaseFileName='/home/wind/code/WIND_my_STUDY/RUN_ATMO_STUDY/ATMO_STUDY/CASE_RUN/RESU/ENPC_theta_000/postprocessing/RESULTS_FLUID_DOMAIN.case')
    rESULTS_FLUID_DOMAINcase.CellArrays = ['mpi_rank_id', 'volume_zone_id', 'Velocity', 'Pressure', 'k', 'epsilon',
                                           'Density', 'TurbVisc', 'CourantNb', 'FourierNb', 'total_pressure',
                                           'Z_ground', 'Meteo_pressure', 'Meteo_density', 'Meteo_Temperature',
                                           'Meteo_pot_Temperature', 'Meteo_velocity', 'Meteo_TKE', 'Meteo_epsilon']

    # get animation scene
    animationScene1 = GetAnimationScene()

    # update animation scene based on data timesteps
    animationScene1.UpdateAnimationUsingDataTimeSteps()

    # show data in view
    rESULTS_FLUID_DOMAINcaseDisplay = Show(rESULTS_FLUID_DOMAINcase, renderView1, 'UnstructuredGridRepresentation')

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
    rESULTS_FLUID_DOMAINcaseDisplay.SetScalarBarVisibility(renderView1, True)

    # update the view to ensure updated data information
    renderView1.Update()

    # create a new 'Stream Tracer'
    streamTracer1 = StreamTracer(registrationName='StreamTracer1', Input=rESULTS_FLUID_DOMAINcase,
                                 SeedType='Point Cloud')
    streamTracer1.Vectors = ['CELLS', 'Velocity']
    streamTracer1.MaximumStreamlineLength = 2313.7037353515625

    # # init the 'Line' selected for 'SeedType'
    # streamTracer1.SeedType.Point1 = [-1156.3994140625, -1156.0382080078125, -0.04926089569926262]
    # streamTracer1.SeedType.Point2 = [1157.3043212890625, 1156.6053466796875, 157.3000030517578]

    # show data in view
    streamTracer1Display = Show(streamTracer1, renderView1, 'GeometryRepresentation')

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
    Hide(rESULTS_FLUID_DOMAINcase, renderView1)

    # update the view to ensure updated data information
    renderView1.Update()

    # set scalar coloring
    ColorBy(streamTracer1Display, ('POINTS', 'Velocity', 'Magnitude'))

    # rescale color and/or opacity maps used to include current data range
    streamTracer1Display.RescaleTransferFunctionToDataRange(True, False)

    # show color bar/color legend
    streamTracer1Display.SetScalarBarVisibility(renderView1, True)

    # get color transfer function/color map for 'Velocity'
    velocityLUT = GetColorTransferFunction('Velocity')
    velocityLUT.RGBPoints = [5.831805116674645, 0.231373, 0.298039, 0.752941, 7.2959981620180585, 0.865003, 0.865003,
                             0.865003, 8.760191207361473, 0.705882, 0.0156863, 0.14902]
    velocityLUT.ScalarRangeInitialized = 1.0

    # get opacity transfer function/opacity map for 'Velocity'
    velocityPWF = GetOpacityTransferFunction('Velocity')
    velocityPWF.Points = [5.831805116674645, 0.0, 0.5, 0.0, 8.760191207361473, 1.0, 0.5, 0.0]
    velocityPWF.ScalarRangeInitialized = 1

    # toggle 3D widget visibility (only when running from the GUI)
    Show3DWidgets(proxy=streamTracer1.SeedType)

    # Properties modified on streamTracer1
    streamTracer1.SeedType = 'Point Cloud'
    streamTracer1.SeedType.Center = [0, 0, 0]
    streamTracer1.SeedType.Radius = 250
    streamTracer1.SeedType.NumberOfPoints = 1000
    # update the view to ensure updated data information
    renderView1.Update()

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
    layout1.SetSize(1143, 751)

    # current camera placement for renderView1
    camera_view_1()
    SaveScreenshot(str(Path(stream_path, "stream_view_1.png")), renderView1,
                   ImageResolution=[1000, 1000])

    camera_view_2()
    SaveScreenshot(str(Path(stream_path, "stream_view_2.png")), renderView1,
                   ImageResolution=[1000, 1000])

    camera_view_3()
    SaveScreenshot(str(Path(stream_path, "stream_view_3.png")), renderView1,
                   ImageResolution=[1000, 1000])

    camera_view_4()
    SaveScreenshot(str(Path(stream_path, "stream_view_4.png")), renderView1,
                   ImageResolution=[1000, 1000])

    Delete(renderView1)
    ResetSession()


def display_mesh():
    # trace generated using paraview version 5.9.1
    #### disable automatic camera reset on 'Show'

    # create a new 'EnSight Reader'
    bOUNDARY_GROUPScase = EnSightReader(registrationName='BOUNDARY_GROUPS.case',
                                        CaseFileName=str(boundary_groups_path))

    # get active view
    renderView_mesh = GetActiveViewOrCreate('RenderView')

    # show data in view
    bOUNDARY_GROUPScaseDisplay = Show(bOUNDARY_GROUPScase, renderView_mesh, 'UnstructuredGridRepresentation')

    # trace defaults for the display properties.
    bOUNDARY_GROUPScaseDisplay.Representation = 'Surface'
    bOUNDARY_GROUPScaseDisplay.ColorArrayName = [None, '']
    bOUNDARY_GROUPScaseDisplay.SelectTCoordArray = 'None'
    bOUNDARY_GROUPScaseDisplay.SelectNormalArray = 'None'
    bOUNDARY_GROUPScaseDisplay.SelectTangentArray = 'None'
    bOUNDARY_GROUPScaseDisplay.OSPRayScaleFunction = 'PiecewiseFunction'
    bOUNDARY_GROUPScaseDisplay.SelectOrientationVectors = 'None'
    bOUNDARY_GROUPScaseDisplay.ScaleFactor = 231.37034912109377
    bOUNDARY_GROUPScaseDisplay.SelectScaleArray = 'None'
    bOUNDARY_GROUPScaseDisplay.GlyphType = 'Arrow'
    bOUNDARY_GROUPScaseDisplay.GlyphTableIndexArray = 'None'
    bOUNDARY_GROUPScaseDisplay.GaussianRadius = 11.568517456054687
    bOUNDARY_GROUPScaseDisplay.SetScaleArray = [None, '']
    bOUNDARY_GROUPScaseDisplay.ScaleTransferFunction = 'PiecewiseFunction'
    bOUNDARY_GROUPScaseDisplay.OpacityArray = [None, '']
    bOUNDARY_GROUPScaseDisplay.OpacityTransferFunction = 'PiecewiseFunction'
    bOUNDARY_GROUPScaseDisplay.DataAxesGrid = 'GridAxesRepresentation'
    bOUNDARY_GROUPScaseDisplay.PolarAxes = 'PolarAxesRepresentation'
    bOUNDARY_GROUPScaseDisplay.ScalarOpacityUnitDistance = 67.74338177931894
    bOUNDARY_GROUPScaseDisplay.OpacityArrayName = [None, '']
    bOUNDARY_GROUPScaseDisplay.ExtractedBlockIndex = 1

    # reset view to fit data
    renderView_mesh.ResetCamera()

    # update the view to ensure updated data information
    renderView_mesh.Update()

    # set scalar coloring
    ColorBy(bOUNDARY_GROUPScaseDisplay, ('FIELD', 'vtkBlockColors'))

    # show color bar/color legend
    bOUNDARY_GROUPScaseDisplay.SetScalarBarVisibility(renderView_mesh, True)

    # get color transfer function/color map for 'vtkBlockColors'
    vtkBlockColorsLUT = GetColorTransferFunction('vtkBlockColors')
    vtkBlockColorsLUT.InterpretValuesAsCategories = 1
    vtkBlockColorsLUT.AnnotationsInitialized = 1
    vtkBlockColorsLUT.Annotations = ['0', '0', '1', '1', '2', '2', '3', '3', '4', '4', '5', '5', '6', '6', '7', '7',
                                     '8', '8', '9', '9', '10', '10', '11', '11']
    vtkBlockColorsLUT.ActiveAnnotatedValues = ['0', '1', '2', '3', '4', '5', '6', '7', '8']
    vtkBlockColorsLUT.IndexedColors = [1.0, 1.0, 1.0, 1.0, 0.0, 0.0, 0.0, 1.0, 0.0, 0.0, 0.0, 1.0, 1.0, 1.0, 0.0, 1.0,
                                       0.0, 1.0, 0.0, 1.0, 1.0, 0.63, 0.63, 1.0, 0.67, 0.5, 0.33, 1.0, 0.5, 0.75, 0.53,
                                       0.35, 0.7, 1.0, 0.75, 0.5]

    # get opacity transfer function/opacity map for 'vtkBlockColors'
    vtkBlockColorsPWF = GetOpacityTransferFunction('vtkBlockColors')

    # create a new 'Extract Block'
    extractBlock1 = ExtractBlock(registrationName='ExtractBlock1', Input=bOUNDARY_GROUPScase)

    # Properties modified on extractBlock1
    extractBlock1.BlockIndices = [groups_to_index["GROUND"],
                                                                    groups_to_index["WALLS"],
                                                                    groups_to_index["ROOF"],
                                                                    groups_to_index["STAR_ROOF"],
                                                                    groups_to_index["STAR_WALLS"]]

    # show data in view
    extractBlock1Display = Show(extractBlock1, renderView_mesh, 'UnstructuredGridRepresentation')

    # trace defaults for the display properties.
    extractBlock1Display.Representation = 'Surface'
    extractBlock1Display.ColorArrayName = [None, '']
    extractBlock1Display.SelectTCoordArray = 'None'
    extractBlock1Display.SelectNormalArray = 'None'
    extractBlock1Display.SelectTangentArray = 'None'
    extractBlock1Display.OSPRayScaleFunction = 'PiecewiseFunction'
    extractBlock1Display.SelectOrientationVectors = 'None'
    extractBlock1Display.ScaleFactor = 231.3447021484375
    extractBlock1Display.SelectScaleArray = 'None'
    extractBlock1Display.GlyphType = 'Arrow'
    extractBlock1Display.GlyphTableIndexArray = 'None'
    extractBlock1Display.GaussianRadius = 11.567235107421876
    extractBlock1Display.SetScaleArray = [None, '']
    extractBlock1Display.ScaleTransferFunction = 'PiecewiseFunction'
    extractBlock1Display.OpacityArray = [None, '']
    extractBlock1Display.OpacityTransferFunction = 'PiecewiseFunction'
    extractBlock1Display.DataAxesGrid = 'GridAxesRepresentation'
    extractBlock1Display.PolarAxes = 'PolarAxesRepresentation'
    extractBlock1Display.ScalarOpacityUnitDistance = 71.50152980693429
    extractBlock1Display.OpacityArrayName = [None, '']
    extractBlock1Display.ExtractedBlockIndex = 1

    # hide data in view
    Hide(bOUNDARY_GROUPScase, renderView_mesh)

    # update the view to ensure updated data information
    renderView_mesh.Update()

    # set scalar coloring
    ColorBy(extractBlock1Display, ('FIELD', 'vtkBlockColors'))

    # show color bar/color legend
    extractBlock1Display.SetScalarBarVisibility(renderView_mesh, True)

    # turn off scalar coloring
    ColorBy(extractBlock1Display, None)

    # Hide the scalar bar for this color map if no visible data is colored by it.
    HideScalarBarIfNotNeeded(vtkBlockColorsLUT, renderView_mesh)

    # change representation type
    extractBlock1Display.SetRepresentationType('Surface With Edges')

    # change solid color
    extractBlock1Display.AmbientColor = WmR_light_grey
    extractBlock1Display.DiffuseColor = WmR_light_grey

    # Properties modified on extractBlock1Display
    extractBlock1Display.EdgeColor = WmR_dark_blue

    # get layout
    layout1 = GetLayout()

    # current camera placement for renderView_mesh
    renderView_mesh.CameraPosition = [0.45257568359375, 0.2838134765625, 5307.563179926196]
    renderView_mesh.CameraFocalPoint = [0.45257568359375, 0.2838134765625, 78.62537098675966]
    renderView_mesh.CameraParallelScale = 1637.5519156383086

    # save screenshot
    camera = GetActiveCamera()
    for zooming_factor in np.arange(0, 6, 0.5):
        camera.Dolly(zooming_factor)
        SaveScreenshot(str(Path(mesh_Path, "mesh_zoom_{}.png".format(str(zooming_factor)))), renderView_mesh, ImageResolution=[image_size, image_size] )

    camera_view_1()
    SaveScreenshot(str(Path(mesh_Path, "mesh_view_1.png")), renderView_mesh,
                   ImageResolution=[3000, 3000])
    camera_view_2()
    SaveScreenshot(str(Path(mesh_Path, "mesh_view_2.png")), renderView_mesh,
                   ImageResolution=[3000, 3000])
    camera_view_3()
    SaveScreenshot(str(Path(mesh_Path, "mesh_view_3.png")), renderView_mesh,
                   ImageResolution=[3000, 3000])
    camera_view_4()
    SaveScreenshot(str(Path(mesh_Path, "mesh_view_4.png")), renderView_mesh,
                   ImageResolution=[3000, 3000])

    Delete(renderView_mesh)
    ResetSession()


def display_velocity_slice_x():
    # trace generated using paraview version 5.9.1
    #### disable automatic camera reset on 'Show'
    paraview.simple._DisableFirstRenderCameraReset()

    simulations_path = [f.path for f in os.scandir(str(RESU_path)) if f.is_dir()]
    for simulation_path in simulations_path:
            theta_suffix = simulation_path[-9:]

            # create a new 'EnSight Reader'
            rESULTS_FLUID_DOMAINcase = EnSightReader(registrationName='RESULTS_FLUID_DOMAIN.case',
                                                     CaseFileName=simulation_path + '/postprocessing/RESULTS_FLUID_DOMAIN.case')

            rESULTS_FLUID_DOMAINcase.CellArrays = ['mpi_rank_id', 'volume_zone_id', 'Velocity', 'Pressure', 'k', 'epsilon',
                                                   'Density', 'TurbVisc', 'CourantNb', 'FourierNb', 'total_pressure',
                                                   'Z_ground', 'Meteo_pressure', 'Meteo_density', 'Meteo_Temperature',
                                                   'Meteo_pot_Temperature', 'Meteo_velocity', 'Meteo_TKE', 'Meteo_epsilon']

            # get animation scene
            animationScene1 = GetAnimationScene()

            # update animation scene based on data timesteps
            animationScene1.UpdateAnimationUsingDataTimeSteps()

            # get active view
            renderView_slice_x = GetActiveViewOrCreate('RenderView')

            # show data in view
            rESULTS_FLUID_DOMAINcaseDisplay = Show(rESULTS_FLUID_DOMAINcase, renderView_slice_x, 'UnstructuredGridRepresentation')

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
            rESULTS_FLUID_DOMAINcaseDisplay.ScaleFactor = 231.37034912109377
            rESULTS_FLUID_DOMAINcaseDisplay.SelectScaleArray = 'mpi_rank_id'
            rESULTS_FLUID_DOMAINcaseDisplay.GlyphType = 'Arrow'
            rESULTS_FLUID_DOMAINcaseDisplay.GlyphTableIndexArray = 'mpi_rank_id'
            rESULTS_FLUID_DOMAINcaseDisplay.GaussianRadius = 11.568517456054687
            rESULTS_FLUID_DOMAINcaseDisplay.SetScaleArray = [None, '']
            rESULTS_FLUID_DOMAINcaseDisplay.ScaleTransferFunction = 'PiecewiseFunction'
            rESULTS_FLUID_DOMAINcaseDisplay.OpacityArray = [None, '']
            rESULTS_FLUID_DOMAINcaseDisplay.OpacityTransferFunction = 'PiecewiseFunction'
            rESULTS_FLUID_DOMAINcaseDisplay.DataAxesGrid = 'GridAxesRepresentation'
            rESULTS_FLUID_DOMAINcaseDisplay.PolarAxes = 'PolarAxesRepresentation'
            rESULTS_FLUID_DOMAINcaseDisplay.ScalarOpacityFunction = mpi_rank_idPWF
            rESULTS_FLUID_DOMAINcaseDisplay.ScalarOpacityUnitDistance = 44.42783184700852
            rESULTS_FLUID_DOMAINcaseDisplay.OpacityArrayName = ['CELLS', 'mpi_rank_id']
            rESULTS_FLUID_DOMAINcaseDisplay.ExtractedBlockIndex = 1

            # reset view to fit data
            renderView_slice_x.ResetCamera()

            # show color bar/color legend
            rESULTS_FLUID_DOMAINcaseDisplay.SetScalarBarVisibility(renderView_slice_x, True)

            # update the view to ensure updated data information
            renderView_slice_x.Update()

            # create a new 'Slice'
            slice1 = Slice(registrationName='Slice1', Input=rESULTS_FLUID_DOMAINcase)
            slice1.SliceType = 'Plane'
            slice1.HyperTreeGridSlicer = 'Plane'
            slice1.SliceOffsetValues = [0.0]

            # init the 'Plane' selected for 'SliceType'
            slice1.SliceType.Origin = [0.45257568359375, 0.2838134765625, 78.62537098675966]

            # init the 'Plane' selected for 'HyperTreeGridSlicer'
            slice1.HyperTreeGridSlicer.Origin = [0.45257568359375, 0.2838134765625, 78.62537098675966]

            # show data in view
            slice1Display = Show(slice1, renderView_slice_x, 'GeometryRepresentation')

            # trace defaults for the display properties.
            slice1Display.Representation = 'Surface'
            slice1Display.ColorArrayName = ['CELLS', 'mpi_rank_id']
            slice1Display.LookupTable = mpi_rank_idLUT
            slice1Display.SelectTCoordArray = 'None'
            slice1Display.SelectNormalArray = 'None'
            slice1Display.SelectTangentArray = 'None'
            slice1Display.OSPRayScaleFunction = 'PiecewiseFunction'
            slice1Display.SelectOrientationVectors = 'Velocity'
            slice1Display.ScaleFactor = 231.19599609375
            slice1Display.SelectScaleArray = 'mpi_rank_id'
            slice1Display.GlyphType = 'Arrow'
            slice1Display.GlyphTableIndexArray = 'mpi_rank_id'
            slice1Display.GaussianRadius = 11.5597998046875
            slice1Display.SetScaleArray = [None, '']
            slice1Display.ScaleTransferFunction = 'PiecewiseFunction'
            slice1Display.OpacityArray = [None, '']
            slice1Display.OpacityTransferFunction = 'PiecewiseFunction'
            slice1Display.DataAxesGrid = 'GridAxesRepresentation'
            slice1Display.PolarAxes = 'PolarAxesRepresentation'

            # hide data in view
            Hide(rESULTS_FLUID_DOMAINcase, renderView_slice_x)

            # show color bar/color legend
            slice1Display.SetScalarBarVisibility(renderView_slice_x, True)

            # update the view to ensure updated data information
            renderView_slice_x.Update()

            # toggle 3D widget visibility (only when running from the GUI)
            Hide3DWidgets(proxy=slice1.SliceType)

            # set scalar coloring
            ColorBy(slice1Display, ('CELLS', 'Velocity', 'Magnitude'))

            # Hide the scalar bar for this color map if no visible data is colored by it.
            HideScalarBarIfNotNeeded(mpi_rank_idLUT, renderView_slice_x)

            # rescale color and/or opacity maps used to include current data range
            slice1Display.RescaleTransferFunctionToDataRange(True, False)

            # show color bar/color legend
            slice1Display.SetScalarBarVisibility(renderView_slice_x, True)

            # get color transfer function/color map for 'Velocity'
            velocityLUT = GetColorTransferFunction('Velocity')
            velocityLUT.RGBPoints = [0.00014068245945973327, 0.231373, 0.298039, 0.752941, 4.8721180662875465, 0.865003,
                                     0.865003, 0.865003, 9.744095450115633, 0.705882, 0.0156863, 0.14902]
            velocityLUT.ScalarRangeInitialized = 1.0

            # get opacity transfer function/opacity map for 'Velocity'
            velocityPWF = GetOpacityTransferFunction('Velocity')
            velocityPWF.Points = [0.00014068245945973327, 0.0, 0.5, 0.0, 9.744095450115633, 1.0, 0.5, 0.0]
            velocityPWF.ScalarRangeInitialized = 1

            # reset view to fit data
            renderView_slice_x.ResetCamera()

            # get layout
            layout1 = GetLayout()

            # current camera placement for renderView_slice_x
            renderView_slice_x.CameraPosition = [2000, 0, 0]
            renderView_slice_x.CameraFocalPoint = [0, 0, 0]
            renderView_slice_x.CameraViewUp = [0.0, 0.0, 1.0]
            renderView_slice_x.CameraParallelScale = 1158.65246643873

            # save screenshot
            SaveScreenshot(str(Path(velocity_x_Path, "velocity_slice_x_{}.png".format(theta_suffix))), renderView_slice_x, ImageResolution=[3000, 3000])

            # set active source
            SetActiveSource(rESULTS_FLUID_DOMAINcase)

            Delete(renderView_slice_x)
            ResetSession()


def display_velocity_slice_z(z_slice):
    simulations_path = [f.path for f in os.scandir(str(RESU_path)) if f.is_dir()]
    for simulation_path in simulations_path:
        theta_suffix = simulation_path[-9:]
        paraview.simple._DisableFirstRenderCameraReset()

        # create a new 'EnSight Reader'
        rESULTS_FLUID_DOMAINcase = EnSightReader(registrationName='RESULTS_FLUID_DOMAIN.case',
                                                 CaseFileName=simulation_path + '/postprocessing/RESULTS_FLUID_DOMAIN.case')

        rESULTS_FLUID_DOMAINcase.CellArrays = ['mpi_rank_id', 'volume_zone_id', 'Velocity', 'Pressure', 'k', 'epsilon',
                                               'Density', 'TurbVisc', 'CourantNb', 'FourierNb', 'total_pressure',
                                               'Z_ground', 'Meteo_pressure', 'Meteo_density', 'Meteo_Temperature',
                                               'Meteo_pot_Temperature', 'Meteo_velocity', 'Meteo_TKE', 'Meteo_epsilon']

        # get animation scene
        animationScene1 = GetAnimationScene()

        # update animation scene based on data timesteps
        animationScene1.UpdateAnimationUsingDataTimeSteps()

        # get active view
        renderView1 = GetActiveViewOrCreate('RenderView')

        # show data in view
        rESULTS_FLUID_DOMAINcaseDisplay = Show(rESULTS_FLUID_DOMAINcase, renderView1, 'UnstructuredGridRepresentation')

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

        # reset view to fit data
        renderView1.ResetCamera()

        # show color bar/color legend
        rESULTS_FLUID_DOMAINcaseDisplay.SetScalarBarVisibility(renderView1, True)

        # update the view to ensure updated data information
        renderView1.Update()

        # create a new 'Slice'
        slice1 = Slice(registrationName='Slice1', Input=rESULTS_FLUID_DOMAINcase)
        slice1.SliceType = 'Plane'
        slice1.HyperTreeGridSlicer = 'Plane'
        slice1.SliceOffsetValues = [0.0]

        # init the 'Plane' selected for 'SliceType'
        slice1.SliceType.Origin = [0.45245361328125, 0.2835693359375, 78.62537107802927]

        # init the 'Plane' selected for 'HyperTreeGridSlicer'
        slice1.HyperTreeGridSlicer.Origin = [0.45245361328125, 0.2835693359375, 78.62537107802927]

        # Properties modified on slice1.SliceType
        slice1.SliceType.Origin = [0.0, 0.0, z_slice]
        slice1.SliceType.Normal = [0.0, 0.0, 1.0]

        # show data in view
        slice1Display = Show(slice1, renderView1, 'GeometryRepresentation')

        # trace defaults for the display properties.
        slice1Display.Representation = 'Surface'
        slice1Display.ColorArrayName = ['CELLS', 'mpi_rank_id']
        slice1Display.LookupTable = mpi_rank_idLUT
        slice1Display.SelectTCoordArray = 'None'
        slice1Display.SelectNormalArray = 'None'
        slice1Display.SelectTangentArray = 'None'
        slice1Display.OSPRayScaleFunction = 'PiecewiseFunction'
        slice1Display.SelectOrientationVectors = 'Velocity'
        slice1Display.ScaleFactor = 231.34477539062502
        slice1Display.SelectScaleArray = 'mpi_rank_id'
        slice1Display.GlyphType = 'Arrow'
        slice1Display.GlyphTableIndexArray = 'mpi_rank_id'
        slice1Display.GaussianRadius = 11.56723876953125
        slice1Display.SetScaleArray = [None, '']
        slice1Display.ScaleTransferFunction = 'PiecewiseFunction'
        slice1Display.OpacityArray = [None, '']
        slice1Display.OpacityTransferFunction = 'PiecewiseFunction'
        slice1Display.DataAxesGrid = 'GridAxesRepresentation'
        slice1Display.PolarAxes = 'PolarAxesRepresentation'

        # hide data in view
        Hide(rESULTS_FLUID_DOMAINcase, renderView1)

        # show color bar/color legend
        slice1Display.SetScalarBarVisibility(renderView1, True)

        # update the view to ensure updated data information
        renderView1.Update()

        # toggle 3D widget visibility (only when running from the GUI)
        Hide3DWidgets(proxy=slice1.SliceType)

        # set scalar coloring
        ColorBy(slice1Display, ('CELLS', 'Velocity', 'Magnitude'))

        # Hide the scalar bar for this color map if no visible data is colored by it.
        HideScalarBarIfNotNeeded(mpi_rank_idLUT, renderView1)

        # rescale color and/or opacity maps used to include current data range
        slice1Display.RescaleTransferFunctionToDataRange(True, False)

        # show color bar/color legend
        slice1Display.SetScalarBarVisibility(renderView1, True)

        # get color transfer function/color map for 'Velocity'
        velocityLUT = GetColorTransferFunction('Velocity')
        velocityLUT.RGBPoints = [0.00022660721151630472, 0.231373, 0.298039, 0.752941, 4.872022804296156, 0.865003,
                                 0.865003, 0.865003, 9.743819001380796, 0.705882, 0.0156863, 0.14902]
        velocityLUT.ScalarRangeInitialized = 1.0

        # get opacity transfer function/opacity map for 'Velocity'
        velocityPWF = GetOpacityTransferFunction('Velocity')
        velocityPWF.Points = [0.00022660721151630472, 0.0, 0.5, 0.0, 9.743819001380796, 1.0, 0.5, 0.0]
        velocityPWF.ScalarRangeInitialized = 1

        # get layout
        layout1 = GetLayout()

        # layout/tab size in pixels
        layout1.SetSize(1143, 751)

        # current camera placement for renderView1
        renderView1.CameraPosition = [0.45245361328125, 0.2835693359375, 6405.639786989577]
        renderView1.CameraFocalPoint = [0.45245361328125, 0.2835693359375, 78.62537107802927]
        renderView1.CameraParallelScale = 1637.5518294761098

        # save screenshot
        SaveScreenshot(str(Path(velocity_z_Path, "velocity_slice_z_{}_z{}.png".format(theta_suffix, z_slice))), renderView1,
                       ImageResolution=[3000, 3000])

        Delete(renderView1)
        ResetSession()