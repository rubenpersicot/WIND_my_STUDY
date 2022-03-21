#!/usr/bin/env python
# -*- coding: utf-8 -*-

"""
This file contains several functions to create views with Paraview.
"""

from display_parameters import *
import os

# Authorship information
__author__ = "Ruben Persicot"
__credits__ = ["Antoine Brichot, Benoît Cuilhé, Ruben Persicot"]
__license__ = "Not defined"
__version__ = "1.0"
__maintainer__ = "Antoine Brichot"
__email__ = "antoine.brichot@windmyroof.com"
__status__ = "Production"


def display_3D_district(cut=1000000, standalone=True, showaxis=True, showmesh=False):
    """
    Create 3D visualization of the domain to export as image or to be imported in other visualizations
    @param cut: float
        radius for cylinder cut of the domain
    @param standalone: bool
        when set to True, will export image
        when set to False, will return a render view with 3D domain
    @param showaxis: bool
        toggle axis display on render view (set to False when standalone is used)
    @param showmesh: bool
        toggle mesh representation on surfaces (set to False when standalone is used)
    @return renderView1: Paraview view
    """

    # Create a new 'EnSight Reader'
    bOUNDARY_GROUPScase, renderView1 = import_boundaries()

    # Resize 3D domain to given 'cut' radius
    clip1, zooming_factor = make_clip(bOUNDARY_GROUPScase, cut)

    blocks = ['GROUND', 'no_group']
    colors = [WmR_light_grey, WmR_dark_grey]

    extract_blocks = []
    extract_blocks_displays = []

    for i in range(len(blocks)):

        # create a new 'Extract Block' for WALLS and ROOF
        extract_blocks.append(ExtractBlock(registrationName='ExtractBlock'+str(i+1), Input=clip1))

        # Properties modified on extractBlock2
        extract_blocks[i].BlockIndices = [groups_to_index[blocks[i]]]

        # show data in view
        extract_blocks_displays.append(Show(extract_blocks[i], renderView1, 'UnstructuredGridRepresentation'))

        # change solid color
        extract_blocks_displays[i].AmbientColor = colors[i]
        extract_blocks_displays[i].DiffuseColor = colors[i]

        if showmesh:
            # change representation type
            extract_blocks_displays[i].SetRepresentationType('Surface With Edges')

        # update the view to ensure updated data information
        renderView1.Update()

    # get layout
    layout1 = GetLayout()

    # layout/tab size in pixels
    layout1.SetSize(image_size, image_size)

    # Set background color
    set_background_color()

    # Show axis grid around domain for dimensions scale
    if showaxis:
        show_axis(proxy=clip1, renderView=renderView1, tf=True, grid=True)

    # Hide coordinate system
    renderView1.OrientationAxesVisibility = 0

    # update the view to ensure updated data information
    renderView1.Update()

    # Place camera over domain (height does not matter, will be reset to fit source)
    renderView1.CameraPosition = [0, 0, 10000]
    renderView1.CameraFocalPoint = [0, 0, 0]
    renderView1.CameraParallelScale = 1000
    renderView1.ResetCamera()

    if standalone:

        # Image export of top view
        SaveScreenshot(str(Path(district_3D_path, "full_view.png")), renderView1,
                       ImageResolution=[image_size * precision, image_size * precision])

        # Clear memory
        Delete(layout1)
        del layout1
        for i in range(len(blocks)-1, -1, -1):
            Delete(extract_blocks_displays[i])
            del extract_blocks_displays[i]
            Delete(extract_blocks[i])
            del extract_blocks[i]
        Delete(clip1)
        del clip1
        Delete(bOUNDARY_GROUPScase)
        del bOUNDARY_GROUPScase
        Delete(renderView1)
        del renderView1
        ResetSession()

    else:
        return renderView1, extract_blocks_displays


def display_mesh(cut=1000000, showaxis=True):
    """
    Create 3D visualization of the domain to export as image or to be imported in other visualizations
    @param cut: float
        radius for cylinder cut of the domain
    @param showaxis: bool
        toggle axis display on render view (set to False when standalone is used)
    @return renderView1: Paraview view
    """

    # Create a new 'EnSight Reader'
    bOUNDARY_GROUPScase, renderView1 = import_boundaries()

    # Resize 3D domain to given 'cut' radius
    clip1, zooming_factor = make_clip(bOUNDARY_GROUPScase, cut)

    blocks = ['GROUND', 'no_group']
    colors = [WmR_light_grey, WmR_dark_grey]

    extract_blocks = []
    extract_blocks_displays = []

    for i in range(len(blocks)):
        # # set active source
        # SetActiveSource(clip1)

        # create a new 'Extract Block' for WALLS and ROOF
        extract_blocks.append(ExtractBlock(registrationName='ExtractBlock'+str(i+1), Input=clip1))

        # Properties modified on extractBlock2
        extract_blocks[i].BlockIndices = [groups_to_index[blocks[i]]]

        # show data in view
        extract_blocks_displays.append(Show(extract_blocks[i], renderView1, 'UnstructuredGridRepresentation'))

        # change solid color
        extract_blocks_displays[i].AmbientColor = colors[i]
        extract_blocks_displays[i].DiffuseColor = colors[i]

        # change representation type
        extract_blocks_displays[i].SetRepresentationType('Surface With Edges')

        # update the view to ensure updated data information
        renderView1.Update()

    # get layout
    layout1 = GetLayout()

    # layout/tab size in pixels
    layout1.SetSize(image_size, image_size)

    # Set background color
    set_background_color()

    # Show axis grid around domain for dimensions scale
    if showaxis:
        show_axis(proxy=clip1, renderView=renderView1, tf=True, grid=True)

    # Hide coordinate system
    renderView1.OrientationAxesVisibility = 0

    # update the view to ensure updated data information
    renderView1.Update()

    # Place camera over domain (height does not matter, will be reset to fit source)
    renderView1.CameraPosition = [0, 0, 10000]
    renderView1.CameraFocalPoint = [0, 0, 0]
    renderView1.CameraParallelScale = 1000
    renderView1.ResetCamera()

    # top view
    SaveScreenshot(str(Path(mesh_path, "full_mesh.png")), renderView1,
                   ImageResolution=[image_size * precision, image_size * precision])
    show_axis(proxy=clip1, renderView=renderView1, tf=False, grid=False)
    camera = GetActiveCamera()
    for zooming_factor in range(5):
        camera.Dolly(2)
        SaveScreenshot(str(Path(mesh_path, "full_mesh_zoom_{}x.png".format(str(2*(zooming_factor+1))))),
                       renderView1, ImageResolution=[image_size * precision, image_size * precision])

    renderView1.ResetCamera()

    # Image exports with multiple camera angles
    # Here we turn +/- 30° around wind incidence to show all exposed faces
    for angle in range(0, 360, 20):
        set_camera(angle=angle)
        SaveScreenshot(str(Path(mesh_path, "mesh_{}deg.png".format(angle))), renderView1,
                       ImageResolution=[image_size * precision, image_size * precision])

    # paparazzi(district_3D_path, renderView1)

    Delete(layout1)
    del layout1
    for i in range(len(blocks)-1, -1, -1):
        Delete(extract_blocks_displays[i])
        del extract_blocks_displays[i]
        Delete(extract_blocks[i])
        del extract_blocks[i]
    Delete(clip1)
    del clip1
    Delete(bOUNDARY_GROUPScase)
    del bOUNDARY_GROUPScase
    Delete(renderView1)
    del renderView1
    ResetSession()


def display_velocity_slice_x(cut=1000000):
    """
    Create velocity maps of the domain along vertical slice in the flow direction
    @param cut: float
        radius for cylinder cut of the domain
    """

    # Initialize buildings representation and create render view
    renderView1, extract_blocks_displays = display_3D_district(cut, standalone=False, showaxis=False)

    # Iterate over all simulation results
    simulations_path = [f.path for f in os.scandir(str(RESU_path)) if f.is_dir()]

    for simulation_path in simulations_path:

        # Get incidence of wind for current simulation
        theta_suffix = simulation_path[-9:]
        print(theta_suffix)
        theta = float(simulation_path[-3:])

        # Import fluid dynamics results
        results_pth = simulation_path + '/postprocessing/RESULTS_FLUID_DOMAIN.case'
        rESULTS_FLUID_DOMAINcase = import_results(results_path=results_pth, renderView=renderView1)

        # Resize fluid domain to given 'cut' radius
        clip2, zoom_factor = make_clip(rESULTS_FLUID_DOMAINcase, cut)

        # Create a new vertical 'Slice'
        slice1 = Slice(registrationName='Slice1', Input=clip2)
        slice1.SliceType = 'Plane'
        slice1.SliceType.Origin = [0.0, 0.0, 45.0]
        x, y = get_normal(theta)
        slice1.SliceType.Normal = [x, y, 0.0]

        # Create a new 'Cell Data to Point Data' for smooth plotting
        cellDatatoPointData1 = CellDatatoPointData(registrationName='CellDatatoPointData1',
                                                   Input=slice1)
        cellDatatoPointData1.CellDataArraytoprocess = rESULTS_FLUID_DOMAINcase.CellArrays

        # Create display for plane and modify properties
        cellDatatoPointData1Display = Show(cellDatatoPointData1, renderView1, 'GeometryRepresentation')
        HideAll(renderView1)
        cellDatatoPointData1Display = Show(cellDatatoPointData1, renderView1, 'GeometryRepresentation')

        # Set scalar coloring
        ColorBy(cellDatatoPointData1Display, ('POINTS', 'Velocity', 'Magnitude'))

        # Set background color
        set_background_color()

        # Show color bar
        cellDatatoPointData1Display.SetScalarBarVisibility(renderView1, True)

        # Get color transfer function for 'Velocity'
        velocityLUT = GetColorTransferFunction('Velocity')

        # Initialize color bar properly for velocity
        velocityLUTColorBar = set_color_bar_speed(velocityLUT, renderView1)
        velocityLUT.RescaleTransferFunction(0.0, 8.0)

        # Format color bar for vertical slice
        velocityLUTColorBar.TitleColor = [0.0, 0.0, 0.0]
        velocityLUTColorBar.LabelColor = [0.0, 0.0, 0.0]
        velocityLUTColorBar.TitleBold = 1
        velocityLUTColorBar.LabelBold = 1
        velocityLUTColorBar.TitleFontSize = 12
        velocityLUTColorBar.LabelFontSize = 10

        # Get opacity transfer function for 'Velocity'
        velocityPWF = GetOpacityTransferFunction('Velocity')
        velocityPWF.RescaleTransferFunction(0.0, 8.0)

        # Hide coordinate system
        renderView1.OrientationAxesVisibility = 0

        # update the view to ensure updated data information
        renderView1.Update()

        # Get layout
        layout1 = GetLayout()

        # Layout size in pixels
        layout1.SetSize(image_size, image_size//3)

        # Place camera over domain (height does not matter, will be reset to fit source)
        renderView1.CameraPosition = [x, y, 45]
        renderView1.CameraFocalPoint = [0, 0, 45]
        renderView1.CameraParallelScale = 1000
        renderView1.CameraViewUp = [0.0, 0.0, 1.0]
        renderView1.ResetCamera()

        # Adapt zoom level
        camera = GetActiveCamera()
        zoom = 3.0
        camera.Dolly(zoom)

        # Format color bar for velocity map at given height
        velocityLUTColorBar.ComponentTitle = '\n\n' + lang_dict['incidence'] + ' = {:.0f}°'.format(theta)

        # Image export for full domain
        SaveScreenshot(str(Path(velocity_x_path, "slice_x_{}.png".format(theta_suffix))), renderView1,
                       ImageResolution=[image_size * precision, image_size * precision // 3])

        # Clear temporary sources and displays
        Delete(cellDatatoPointData1Display)
        del cellDatatoPointData1Display
        Delete(cellDatatoPointData1)
        del cellDatatoPointData1
        Delete(slice1)
        del slice1
        Delete(clip2)
        del clip2
        Delete(rESULTS_FLUID_DOMAINcase)
        del rESULTS_FLUID_DOMAINcase

    # Clear memory
    for x in GetSources().values():
        Delete(x[0])
    ResetSessions()


def display_velocity_slice_z(cut=1000000.0):
    """
    Create velocity maps of th domain along Z axis on different heights

    Args:
        cut (float): radius for cylinder cut of the domain

    Returns:
        None

    """

    # Initialize buildings representation and create render view
    renderView1, extract_blocks_displays = display_3D_district(cut, standalone=False, showaxis=False)

    # Iterate over all simulation results
    simulations_path = [f.path for f in os.scandir(str(RESU_path)) if f.is_dir()]

    for simulation_path in simulations_path:

        # Get incidence of wind for current simulation
        theta_suffix = simulation_path[-9:]
        print(theta_suffix)
        theta = float(simulation_path[-3:])

        # Import fluid dynamics results
        results_pth = simulation_path + '/postprocessing/RESULTS_FLUID_DOMAIN.case'
        rESULTS_FLUID_DOMAINcase = import_results(results_path=results_pth, renderView=renderView1)

        # Resize fluid domain to given 'cut' radius
        clip2, zoom_factor = make_clip(rESULTS_FLUID_DOMAINcase, cut)

        # Create a new 'Slice' along Z axis
        slice1 = Slice(registrationName='Slice1', Input=clip2)
        slice1.SliceType = 'Plane'
        slice1.SliceType.Origin = [0.0, 0.0, 10.0]
        slice1.SliceType.Normal = [0.0, 0.0, 1.0]

        # Create a new 'Cell Data to Point Data' for smooth plotting
        cellDatatoPointData1 = CellDatatoPointData(registrationName='CellDatatoPointData1',
                                                   Input=slice1)
        cellDatatoPointData1.CellDataArraytoprocess = rESULTS_FLUID_DOMAINcase.CellArrays

        # Create display for plane and modify properties
        cellDatatoPointData1Display = Show(cellDatatoPointData1, renderView1, 'GeometryRepresentation')

        # Set scalar coloring
        ColorBy(cellDatatoPointData1Display, ('POINTS', 'Velocity', 'Magnitude'))

        # Set background color
        set_background_color()

        # Show color bar
        cellDatatoPointData1Display.SetScalarBarVisibility(renderView1, True)

        # Get color transfer function for 'Velocity'
        velocityLUT = GetColorTransferFunction('Velocity')

        # Initialize color bar properly for velocity
        velocityLUTColorBar = set_color_bar_speed(velocityLUT, renderView1)
        velocityLUT.RescaleTransferFunction(0.0, 8.0)

        # Format color bar for horizontal slice
        velocityLUTColorBar.TitleBold = 1
        velocityLUTColorBar.LabelBold = 1
        velocityLUTColorBar.TitleFontSize = 18
        velocityLUTColorBar.LabelFontSize = 16

        # Get opacity transfer function for 'Velocity'
        velocityPWF = GetOpacityTransferFunction('Velocity')
        velocityPWF.RescaleTransferFunction(0.0, 8.0)

        # Hide coordinate system
        renderView1.OrientationAxesVisibility = 0

        # update the view to ensure updated data information
        renderView1.Update()

        # Get layout
        layout1 = GetLayout()

        # Layout size in pixels
        layout1.SetSize(image_size, image_size)

        # Place camera over domain (height does not matter, will be reset to fit source)
        renderView1.CameraPosition = [0, 0, 10000]
        renderView1.CameraFocalPoint = [0, 0, 0]
        renderView1.CameraParallelScale = 1000
        renderView1.ResetCamera()

        zs = [5, 10, 15, 20, 25, 30, 35]

        # Iterate over different heights (to be completed to fit building's height)
        for z in zs:

            # Adjust slice height
            slice1.SliceType.Origin = [0.0, 0.0, z]

            # Format color bar for velocity map at given height
            velocityLUTColorBar.ComponentTitle = '\n\n' + lang_dict['incidence'] + ' = {:.0f}°'.format(theta) +\
                                                 '\n' + lang_dict['elevation'] + ' = {:.0f}m'.format(z)

            # update the view to ensure updated data information
            renderView1.Update()
            renderView1.ResetCamera()

            # Make sure zoom is set to 1x
            camera = GetActiveCamera()
            camera.Dolly(1)

            # Put title and labels in black for better readability when unzoomed
            velocityLUTColorBar.TitleColor = [0.0, 0.0, 0.0]
            velocityLUTColorBar.LabelColor = [0.0, 0.0, 0.0]

            # Image export for full domain
            SaveScreenshot(str(Path(velocity_z_path, "slice_z_{}_z{}.png".format(theta_suffix, z))), renderView1,
                           ImageResolution=[image_size * precision, image_size * precision])

            # Put title and labels in white for better readability when zoomed
            velocityLUTColorBar.TitleColor = [1.0, 1.0, 1.0]
            velocityLUTColorBar.LabelColor = [1.0, 1.0, 1.0]

            # Image export for different zoom levels
            for zooming_factor in np.arange(1.5, 3, 0.5):
                camera.Dolly(zooming_factor)
                SaveScreenshot(str(Path(velocity_z_path,
                                        "slice_z_{}_z{}_zoom_{}.png".format(theta_suffix, z, str(zooming_factor)))),
                               renderView1,
                               ImageResolution=[image_size * precision, image_size * precision])

        # Clear temporary sources and displays
        Delete(cellDatatoPointData1Display)
        del cellDatatoPointData1Display
        Delete(cellDatatoPointData1)
        del cellDatatoPointData1
        Delete(slice1)
        del slice1
        Delete(clip2)
        del clip2
        Delete(rESULTS_FLUID_DOMAINcase)
        del rESULTS_FLUID_DOMAINcase

    # Clear memory
    for x in GetSources().values():
        Delete(x[0])
    ResetSessions()


def display_rugosity(cut=1000000.0):
    """
    Create a ground rugosity map

    Args:
        cut (float): radius for cylinder cut of the domain

    Returns:
        None

    """

    # Initialize buildings representation and create render view
    renderView1, extract_blocks_displays = display_3D_district(cut, standalone=False, showaxis=False)

    # Get first result folder since rugosity is the same for every simulation
    simulation_path = [f.path for f in os.scandir(str(RESU_path)) if f.is_dir()][0]

    # Import simulation result on boundaries
    rESULTS_BOUNDARYcase = EnSightReader(registrationName='RESULTS_BOUNDARY.case',
                                         CaseFileName=simulation_path + '/postprocessing/RESULTS_BOUNDARY.case')
    # rESULTS_BOUNDARYcase.CellArrays = ['boundary_zone_id', 'CLC_roughness']
    rESULTS_BOUNDARYcase.CellArrays = ['mpi_rank_id', 'boundary_zone_id', 'gdalroughness', 'roughness_zone',
                                       'gdalroughness_ext', 'roughness_zone_ext', 'CLC_roughness', 'Yplus', 'Stress']

    # Resize fluid domain to given 'cut' radius
    clip2, zoom_factor = make_clip(rESULTS_BOUNDARYcase, cut)

    # Create a new 'Threshold' for filtering only 'GROUND' (id=4) boundary
    threshold1 = Threshold(registrationName='Threshold1', Input=clip2)
    threshold1.Scalars = ['CELLS', 'boundary_zone_id']
    threshold1.ThresholdRange = [4.0, 4.0]

    # Create view for threshold
    threshold1Display = Show(threshold1, renderView1, 'UnstructuredGridRepresentation')

    # Hide(rESULTS_BOUNDARYcaseDisplay, renderView1)

    # Set scalar coloring
    ColorBy(threshold1Display, ('CELLS', 'CLC_roughness'))

    # Show color bar
    threshold1Display.SetScalarBarVisibility(renderView1, True)

    # Get color transfer function for 'CLC_roughness'
    cLC_roughnessLUT = GetColorTransferFunction('CLC_roughness')

    # Initialize color bar properly for rugosity
    set_color_bar_rugosity(LUT=cLC_roughnessLUT, renderView=renderView1)
    cLC_roughnessLUT.RescaleTransferFunction(0.0, 1.2)

    # Get opacity transfer function for 'CLC_roughness'
    cLC_roughnessPWF = GetOpacityTransferFunction('CLC_roughness')
    cLC_roughnessPWF.Points = [0, 1.0, 0.5, 0.0, 1.2, 1.0, 0.5, 0.0]

    # Set background color
    set_background_color()

    # Show axis grid around domain for dimensions scale
    show_axis(proxy=threshold1, renderView=renderView1, tf=True, grid=True)

    # Hide coordinate system
    renderView1.OrientationAxesVisibility = 0

    # Get layout
    layout1 = GetLayout()

    # Layout size in pixels
    layout1.SetSize(image_size, image_size)

    # Place camera over domain (height does not matter, will be reset to fit source)
    renderView1.CameraPosition = [0, 0, 10000]
    renderView1.CameraFocalPoint = [0, 0, 0]
    renderView1.CameraParallelScale = 1000
    renderView1.ResetCamera()

    # Update the view to ensure updated data information
    renderView1.Update()

    # Image export
    SaveScreenshot(str(Path(POST_path, "rugosity_map.png")), renderView1,
                   ImageResolution=[image_size * precision, image_size * precision])

    # Clear memory
    for x in GetSources().values():
        Delete(x[0])
    ResetSessions()


def display_streams(cut=1000000.0):
    """
    Create velocity streamlines representations around the star building

    Args:
        cut (float): radius for cylinder cut of the domain

    Returns:
        None

    """

    # Initialize buildings representation and create render view
    renderView1, extract_blocks_displays = display_3D_district(cut, standalone=False, showmesh=True)

    # Iterate over all simulation results
    simulations_path = [f.path for f in os.scandir(str(RESU_path)) if f.is_dir()]

    for simulation_path in simulations_path:

        # Get incidence of wind for current simulation
        theta_suffix = simulation_path[-9:]
        print(theta_suffix)
        theta = float(simulation_path[-3:])

        # Import fluid dynamics results
        results_pth = simulation_path + '/postprocessing/RESULTS_FLUID_DOMAIN.case'
        rESULTS_FLUID_DOMAINcase = import_results(results_path=results_pth, renderView=renderView1)

        # Resize fluid domain to given 'cut' radius
        clip2, zoom_factor = make_clip(rESULTS_FLUID_DOMAINcase, cut)

        # Create a new 'Stream Tracer'
        streamTracer1 = StreamTracer(registrationName='StreamTracer1', Input=clip2, SeedType='Point Cloud')
        streamTracer1.Vectors = ['CELLS', 'Velocity']
        streamTracer1.SeedType.Center = [0, -20, -170]
        streamTracer1.SeedType.Radius = 200
        streamTracer1.SeedType.NumberOfPoints = 15000
        streamTracer1.MaximumStreamlineLength = 3000

        # Create display for streamlines and modify properties
        streamTracer1Display = Show(streamTracer1, renderView1, 'GeometryRepresentation')
        streamTracer1Display.Opacity = 1.0
        streamTracer1Display.LineWidth = 3.0

        # Set scalar coloring
        ColorBy(streamTracer1Display, ('POINTS', 'Velocity', 'Magnitude'))

        # Show color bar
        streamTracer1Display.SetScalarBarVisibility(renderView1, True)

        # Get color transfer function for 'Velocity'
        velocityLUT = GetColorTransferFunction('Velocity')

        # Initialize color bar properly for velocity
        velocityLUTColorBar = set_color_bar_speed(velocityLUT, renderView1)
        velocityLUT.RescaleTransferFunction(0.0, 8.0)

        # Format color bar for streamlines
        velocityLUTColorBar.ComponentTitle = '\n\n' + lang_dict['incidence'] + ' = {:.0f}°'.format(theta)
        velocityLUTColorBar.TitleColor = [1.0, 1.0, 1.0]
        velocityLUTColorBar.LabelColor = [1.0, 1.0, 1.0]
        velocityLUTColorBar.TitleBold = 1
        velocityLUTColorBar.LabelBold = 1
        velocityLUTColorBar.TitleFontSize = 18
        velocityLUTColorBar.LabelFontSize = 16

        # Get opacity transfer function for 'Velocity'
        velocityPWF = GetOpacityTransferFunction('Velocity')
        velocityPWF.RescaleTransferFunction(0.0, 8.0)

        # Update the view to ensure updated data information
        renderView1.Update()

        # Get layout
        layout1 = GetLayout()

        # Layout size in pixels
        layout1.SetSize(image_size, image_size)

        # Image exports with multiple camera angles
        # Here we turn +/- 30° around wind incidence to show all exposed faces
        list_angles = [theta-30, theta, theta+30]
        for i in range(len(list_angles)):
            set_camera(angle=list_angles[i])
            for block in extract_blocks_displays:
                block.SetRepresentationType('Surface')
            SaveScreenshot(str(Path(stream_path, "stream_{}_{}.png".format(theta_suffix, i))), renderView1,
                           ImageResolution=[image_size * precision, image_size * precision])

            for block in extract_blocks_displays:
                block.SetRepresentationType('Surface With Edges')
            SaveScreenshot(str(Path(mesh_stream_path, "mesh_stream_{}_{}.png".format(theta_suffix, i))), renderView1,
                           ImageResolution=[image_size * precision, image_size * precision])

        # Clear temporary sources and displays
        Delete(streamTracer1Display)
        del streamTracer1Display
        Delete(streamTracer1)
        del streamTracer1
        Delete(clip2)
        del clip2
        Delete(rESULTS_FLUID_DOMAINcase)
        del rESULTS_FLUID_DOMAINcase

    # Clear memory
    for x in GetSources().values():
        Delete(x[0])
    ResetSessions()
