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
    camera2 = GetActiveCamera()
    camera2.SetFocalPoint(0, 0, 0)
    camera2.SetPosition(-1000, 0, 1000)
    camera2.SetViewUp(0.46299937644392614, 0.0031857503933427197, 0.8863528802948446)
    camera2.SetParallelScale(4409.646960486348)
    SaveScreenshot(str(Path(district_3D_path, "zoom_1.png")))
    camera2.SetPosition(1000, 0, 1000)
    SaveScreenshot(str(Path(district_3D_path, "zoom_2.png")))
    camera2.SetViewUp(0.008498154861250176, -0.5674990580869864, 0.8233301891916375)
    camera2.SetPosition(0, 1000, 1000)
    SaveScreenshot(str(Path(district_3D_path, "zoom_3.png")))
    camera2.SetPosition(0, -1000, 1000)
    SaveScreenshot(str(Path(district_3D_path, "zoom_4.png")))


def display_mesh():
    ResetCamera()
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

    # create a new 'Extract Block'
    extractBlock1 = ExtractBlock(registrationName='ExtractBlock1', Input=bOUNDARY_GROUPScase)

    # Properties modified on extractBlock1
    extractBlock1.BlockIndices = [groups_to_index["GROUND"],
                                  groups_to_index["WALLS"],
                                  groups_to_index["ROOF"],
                                  groups_to_index["STAR_ROOF"],
                                  groups_to_index["STAR_WALLS"]]

    # show data in view
    extractBlock1Display = Show(extractBlock1, renderView1, 'UnstructuredGridRepresentation')

    # hide data in view
    Hide(bOUNDARY_GROUPScase, renderView1)

    # update the view to ensure updated data information
    renderView1.Update()

    # set scalar coloring
    ColorBy(extractBlock1Display, ('FIELD', 'vtkBlockColors'))

    # show color bar/color legend
    extractBlock1Display.SetScalarBarVisibility(renderView1, True)

    # change representation type
    extractBlock1Display.SetRepresentationType('Wireframe')

    # turn off scalar coloring
    ColorBy(extractBlock1Display, None)

    # Hide the scalar bar for this color map if no visible data is colored by it.
    HideScalarBarIfNotNeeded(vtkBlockColorsLUT, renderView1)

    # change solid color
    extractBlock1Display.AmbientColor = WmR_dark_blue
    extractBlock1Display.DiffuseColor = WmR_dark_blue

    # reset view to fit data
    renderView1.ResetCamera()

    # get layout
    layout1 = GetLayout()

    # --------------------------------
    # saving layout sizes for layouts

    # layout/tab size in pixels
    layout1.SetSize(image_size, image_size)

    # -----------------------------------
    # saving camera placements for views

    # current camera placement for renderView1
    camera = GetActiveCamera()
    camera.SetFocalPoint(0, 0, 0)
    camera.SetPosition(0, 0, 20000)
    for zooming_factor in np.arange(0, 6, 0.5):
        camera.Dolly(zooming_factor)
        SaveScreenshot(str(Path(mesh_Path, "mesh_zoom_{}.png".format(str(zooming_factor)))))


def display_velocity_slices():
    paraview.simple._DisableFirstRenderCameraReset()

    simulations_path = [f.path for f in os.scandir(str(RESU_path)) if f.is_dir()]
    for simulation_path in simulations_path:
        theta_suffix = simulation_path[-7:]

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

        # Set background color
        set_background_color()

        # get color transfer function/color map for 'mpi_rank_id'
        mpi_rank_idLUT = GetColorTransferFunction('mpi_rank_id')
        mpi_rank_idLUT.RGBPoints = [0.0, 0.231373, 0.298039, 0.752941, 15.0, 0.865003, 0.865003, 0.865003, 30.0,
                                    0.705882,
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
        rESULTS_FLUID_DOMAINcaseDisplay.ScaleFactor = 231.37039794921876
        rESULTS_FLUID_DOMAINcaseDisplay.SelectScaleArray = 'mpi_rank_id'
        rESULTS_FLUID_DOMAINcaseDisplay.GlyphType = 'Arrow'
        rESULTS_FLUID_DOMAINcaseDisplay.GlyphTableIndexArray = 'mpi_rank_id'
        rESULTS_FLUID_DOMAINcaseDisplay.GaussianRadius = 11.568519897460938
        rESULTS_FLUID_DOMAINcaseDisplay.SetScaleArray = [None, '']
        rESULTS_FLUID_DOMAINcaseDisplay.ScaleTransferFunction = 'PiecewiseFunction'
        rESULTS_FLUID_DOMAINcaseDisplay.OpacityArray = [None, '']
        rESULTS_FLUID_DOMAINcaseDisplay.OpacityTransferFunction = 'PiecewiseFunction'
        rESULTS_FLUID_DOMAINcaseDisplay.DataAxesGrid = 'GridAxesRepresentation'
        rESULTS_FLUID_DOMAINcaseDisplay.PolarAxes = 'PolarAxesRepresentation'
        rESULTS_FLUID_DOMAINcaseDisplay.ScalarOpacityFunction = mpi_rank_idPWF
        rESULTS_FLUID_DOMAINcaseDisplay.ScalarOpacityUnitDistance = 44.427282022611095
        rESULTS_FLUID_DOMAINcaseDisplay.OpacityArrayName = ['CELLS', 'mpi_rank_id']
        rESULTS_FLUID_DOMAINcaseDisplay.ExtractedBlockIndex = 1

        # reset view to fit data
        renderView_slice_x.ResetCamera()

        # show color bar/color legend
        rESULTS_FLUID_DOMAINcaseDisplay.SetScalarBarVisibility(renderView_slice_x, True)

        # update the view to ensure updated data information
        renderView_slice_x.Update()
    #
    #     # create a new 'Slice'
    #     slice1 = Slice(registrationName='Slice1', Input=rESULTS_FLUID_DOMAINcase)
    #     slice1.SliceType = 'Plane'
    #     slice1.HyperTreeGridSlicer = 'Plane'
    #     slice1.SliceOffsetValues = [0.0]
    #
    #     # init the 'Plane' selected for 'SliceType'
    #     slice1.SliceType.Origin = [0.45233154296875, 0.2838134765625, 78.62537098117173]
    #
    #     # init the 'Plane' selected for 'HyperTreeGridSlicer'
    #     slice1.HyperTreeGridSlicer.Origin = [0.45233154296875, 0.2838134765625, 78.62537098117173]
    #
    #     # show data in view
    #     slice1Display = Show(slice1, renderView_slice_x, 'GeometryRepresentation')
    #
    #     # trace defaults for the display properties.
    #     slice1Display.Representation = 'Surface'
    #     slice1Display.ColorArrayName = ['CELLS', 'mpi_rank_id']
    #     slice1Display.LookupTable = mpi_rank_idLUT
    #     slice1Display.SelectTCoordArray = 'None'
    #     slice1Display.SelectNormalArray = 'None'
    #     slice1Display.SelectTangentArray = 'None'
    #     slice1Display.OSPRayScaleFunction = 'PiecewiseFunction'
    #     slice1Display.SelectOrientationVectors = 'Velocity'
    #     slice1Display.ScaleFactor = 231.19599609375
    #     slice1Display.SelectScaleArray = 'mpi_rank_id'
    #     slice1Display.GlyphType = 'Arrow'
    #     slice1Display.GlyphTableIndexArray = 'mpi_rank_id'
    #     slice1Display.GaussianRadius = 11.5597998046875
    #     slice1Display.SetScaleArray = [None, '']
    #     slice1Display.ScaleTransferFunction = 'PiecewiseFunction'
    #     slice1Display.OpacityArray = [None, '']
    #     slice1Display.OpacityTransferFunction = 'PiecewiseFunction'
    #     slice1Display.DataAxesGrid = 'GridAxesRepresentation'
    #     slice1Display.PolarAxes = 'PolarAxesRepresentation'
    #
    #     # hide data in view
    #     Hide(rESULTS_FLUID_DOMAINcase, renderView_slice_x)
    #
    #     # show color bar/color legend
    #     slice1Display.SetScalarBarVisibility(renderView_slice_x, True)
    #
    #     # update the view to ensure updated data information
    #     renderView_slice_x.Update()
    #
    #     # set scalar coloring
    #     ColorBy(slice1Display, ('CELLS', 'Velocity', 'Magnitude'))
    #
    #     # Hide the scalar bar for this color map if no visible data is colored by it.
    #     HideScalarBarIfNotNeeded(mpi_rank_idLUT, renderView_slice_x)
    #
    #     # rescale color and/or opacity maps used to include current data range
    #     slice1Display.RescaleTransferFunctionToDataRange(True, False)
    #
    #     # show color bar/color legend
    #     slice1Display.SetScalarBarVisibility(renderView_slice_x, True)
    #
    #     # get color transfer function/color map for 'Velocity'
    #     velocityLUT = GetColorTransferFunction('Velocity')
    #     velocityLUT.RGBPoints = [0.006339933062076686, 0.231373, 0.298039, 0.752941, 4.919053778227419, 0.865003,
    #                              0.865003,
    #                              0.865003, 9.83176762339276, 0.705882, 0.0156863, 0.14902]
    #     velocityLUT.ScalarRangeInitialized = 1.0
    #
    #     # get opacity transfer function/opacity map for 'Velocity'
    #     velocityPWF = GetOpacityTransferFunction('Velocity')
    #     velocityPWF.Points = [0.006339933062076686, 0.0, 0.5, 0.0, 9.83176762339276, 1.0, 0.5, 0.0]
    #     velocityPWF.ScalarRangeInitialized = 1
    #
    #     # toggle 3D widget visibility (only when running from the GUI)
    #     Hide3DWidgets(proxy=slice1.SliceType)
    #
    #     # reset view to fit data
    #     renderView_slice_x.ResetCamera()
    #
    #     # get layout
    #     layout_slice_x = GetLayout()
    #
    #     # layout/tab size in pixels
    #     layout_slice_x.SetSize(image_size, image_size)
    #
    #     # current camera placement for renderView_slice_x
    #     renderView_slice_x.CameraPosition = [2000, 0, 0]
    #     renderView_slice_x.CameraFocalPoint = [0, 0, 0]
    #     renderView_slice_x.CameraViewUp = [0.0, 0.0, 1.0]
    #     renderView_slice_x.CameraParallelScale = 1158.65246643873
    #     SaveScreenshot(str(Path(velocity_x_Path, "velocity_slice_x_{}.png".format(theta_suffix))), renderView_slice_x)

        # create a new 'Slice'
        slice2 = Slice(registrationName='Slice2', Input=rESULTS_FLUID_DOMAINcase)
        slice2.SliceType = 'Plane'
        slice2.HyperTreeGridSlicer = 'Plane'
        slice2.SliceOffsetValues = [0.0]

        # init the 'Plane' selected for 'HyperTreeGridSlicer'
        slice2.HyperTreeGridSlicer.Origin = [0.45233154296875, 0.2838134765625, 78.62537098117173]

        # Properties modified on slice2.SliceType
        slice2.SliceType.Origin = [0.45233154296875, 0.2838134765625, 5.0]
        slice2.SliceType.Normal = [0.0, 0.0, 1.0]

        # get active view
        renderView_slice_z = GetActiveViewOrCreate('RenderView')

        # show data in view
        slice2Display = Show(slice2, renderView_slice_z, 'GeometryRepresentation')

        # trace defaults for the display properties.
        slice2Display.Representation = 'Surface'
        slice2Display.ColorArrayName = ['CELLS', 'mpi_rank_id']
        slice2Display.LookupTable = mpi_rank_idLUT
        slice2Display.SelectTCoordArray = 'None'
        slice2Display.SelectNormalArray = 'None'
        slice2Display.SelectTangentArray = 'None'
        slice2Display.OSPRayScaleFunction = 'PiecewiseFunction'
        slice2Display.SelectOrientationVectors = 'Velocity'
        slice2Display.ScaleFactor = 231.34478759765625
        slice2Display.SelectScaleArray = 'mpi_rank_id'
        slice2Display.GlyphType = 'Arrow'
        slice2Display.GlyphTableIndexArray = 'mpi_rank_id'
        slice2Display.GaussianRadius = 11.567239379882812
        slice2Display.SetScaleArray = [None, '']
        slice2Display.ScaleTransferFunction = 'PiecewiseFunction'
        slice2Display.OpacityArray = [None, '']
        slice2Display.OpacityTransferFunction = 'PiecewiseFunction'
        slice2Display.DataAxesGrid = 'GridAxesRepresentation'
        slice2Display.PolarAxes = 'PolarAxesRepresentation'

        # hide data in view
        Hide(rESULTS_FLUID_DOMAINcase, renderView_slice_z)

        # show color bar/color legend
        slice2Display.SetScalarBarVisibility(renderView_slice_z, True)

        # update the view to ensure updated data information
        renderView_slice_z.Update()

        # toggle 3D widget visibility (only when running from the GUI)
        Hide3DWidgets(proxy=slice2.SliceType)

        # set scalar coloring
        ColorBy(slice2Display, ('CELLS', 'Velocity', 'Magnitude'))

        # Hide the scalar bar for this color map if no visible data is colored by it.
        HideScalarBarIfNotNeeded(mpi_rank_idLUT, renderView_slice_z)

        # rescale color and/or opacity maps used to include current data range
        slice2Display.RescaleTransferFunctionToDataRange(True, False)

        # show color bar/color legend
        slice2Display.SetScalarBarVisibility(renderView_slice_z, True)

        # get color transfer function/color map for 'Velocity'
        velocityLUT = GetColorTransferFunction('Velocity')
        velocityLUT.RGBPoints = [0.006339933062076686, 0.231373, 0.298039, 0.752941, 4.919053778227419, 0.865003,
                                 0.865003, 0.865003, 9.83176762339276, 0.705882, 0.0156863, 0.14902]
        velocityLUT.ScalarRangeInitialized = 1.0

        # get opacity transfer function/opacity map for 'Velocity'
        velocityPWF = GetOpacityTransferFunction('Velocity')
        velocityPWF.Points = [0.006339933062076686, 0.0, 0.5, 0.0, 9.83176762339276, 1.0, 0.5, 0.0]
        velocityPWF.ScalarRangeInitialized = 1

        # reset view to fit data
        renderView_slice_z.ResetCamera()

        # get layout
        layout_slice_z = GetLayout()

        # saving layout sizes for layouts

        # layout/tab size in pixels
        layout_slice_z.SetSize(image_size, image_size)

        # current camera placement for renderView1
        renderView_slice_z.CameraPosition = [0, 0, 6000]
        renderView_slice_z.CameraFocalPoint = [0, 0, 0]
        renderView_slice_z.CameraParallelScale = 1637.3095982106925
        SaveScreenshot(str(Path(velocity_z_Path, "velocity_slice_z_{}.png".format(theta_suffix))), renderView_slice_z)
