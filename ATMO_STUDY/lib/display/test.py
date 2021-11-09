# trace generated using paraview version 5.9.1

#### import the simple module from the paraview
from paraview.simple import *
#### disable automatic camera reset on 'Show'
paraview.simple._DisableFirstRenderCameraReset()

# create a new 'EnSight Reader'
bOUNDARY_GROUPScase = EnSightReader(registrationName='BOUNDARY_GROUPS.case', CaseFileName='/home/wind/code/WIND_my_STUDY/RUN_ATMO_STUDY/ATMO_STUDY/CASE_PREPRO/RESU/prepro/postprocessing/BOUNDARY_GROUPS.case')
bOUNDARY_GROUPScase.CellArrays = []
bOUNDARY_GROUPScase.PointArrays = []

# get active view
renderView1 = GetActiveViewOrCreate('RenderView')

# show data in view
bOUNDARY_GROUPScaseDisplay = Show(bOUNDARY_GROUPScase, renderView1, 'UnstructuredGridRepresentation')

# trace defaults for the display properties.
bOUNDARY_GROUPScaseDisplay.Selection = None
bOUNDARY_GROUPScaseDisplay.Representation = 'Surface'
bOUNDARY_GROUPScaseDisplay.ColorArrayName = [None, '']
bOUNDARY_GROUPScaseDisplay.LookupTable = None
bOUNDARY_GROUPScaseDisplay.MapScalars = 1
bOUNDARY_GROUPScaseDisplay.MultiComponentsMapping = 0
bOUNDARY_GROUPScaseDisplay.InterpolateScalarsBeforeMapping = 1
bOUNDARY_GROUPScaseDisplay.Opacity = 1.0
bOUNDARY_GROUPScaseDisplay.PointSize = 2.0
bOUNDARY_GROUPScaseDisplay.LineWidth = 1.0
bOUNDARY_GROUPScaseDisplay.RenderLinesAsTubes = 0
bOUNDARY_GROUPScaseDisplay.RenderPointsAsSpheres = 0
bOUNDARY_GROUPScaseDisplay.Interpolation = 'Gouraud'
bOUNDARY_GROUPScaseDisplay.Specular = 0.0
bOUNDARY_GROUPScaseDisplay.SpecularColor = [1.0, 1.0, 1.0]
bOUNDARY_GROUPScaseDisplay.SpecularPower = 100.0
bOUNDARY_GROUPScaseDisplay.Luminosity = 0.0
bOUNDARY_GROUPScaseDisplay.Ambient = 0.0
bOUNDARY_GROUPScaseDisplay.Diffuse = 1.0
bOUNDARY_GROUPScaseDisplay.Roughness = 0.3
bOUNDARY_GROUPScaseDisplay.Metallic = 0.0
bOUNDARY_GROUPScaseDisplay.EdgeTint = [1.0, 1.0, 1.0]
bOUNDARY_GROUPScaseDisplay.SelectTCoordArray = 'None'
bOUNDARY_GROUPScaseDisplay.SelectNormalArray = 'None'
bOUNDARY_GROUPScaseDisplay.SelectTangentArray = 'None'
bOUNDARY_GROUPScaseDisplay.Texture = None
bOUNDARY_GROUPScaseDisplay.RepeatTextures = 1
bOUNDARY_GROUPScaseDisplay.InterpolateTextures = 0
bOUNDARY_GROUPScaseDisplay.SeamlessU = 0
bOUNDARY_GROUPScaseDisplay.SeamlessV = 0
bOUNDARY_GROUPScaseDisplay.UseMipmapTextures = 0
bOUNDARY_GROUPScaseDisplay.BaseColorTexture = None
bOUNDARY_GROUPScaseDisplay.NormalTexture = None
bOUNDARY_GROUPScaseDisplay.NormalScale = 1.0
bOUNDARY_GROUPScaseDisplay.MaterialTexture = None
bOUNDARY_GROUPScaseDisplay.OcclusionStrength = 1.0
bOUNDARY_GROUPScaseDisplay.EmissiveTexture = None
bOUNDARY_GROUPScaseDisplay.EmissiveFactor = [1.0, 1.0, 1.0]
bOUNDARY_GROUPScaseDisplay.FlipTextures = 0
bOUNDARY_GROUPScaseDisplay.BackfaceRepresentation = 'Follow Frontface'
bOUNDARY_GROUPScaseDisplay.BackfaceAmbientColor = [1.0, 1.0, 1.0]
bOUNDARY_GROUPScaseDisplay.BackfaceOpacity = 1.0
bOUNDARY_GROUPScaseDisplay.Position = [0.0, 0.0, 0.0]
bOUNDARY_GROUPScaseDisplay.Scale = [1.0, 1.0, 1.0]
bOUNDARY_GROUPScaseDisplay.Orientation = [0.0, 0.0, 0.0]
bOUNDARY_GROUPScaseDisplay.Origin = [0.0, 0.0, 0.0]
bOUNDARY_GROUPScaseDisplay.CoordinateShiftScaleMethod = 'Always Auto Shift Scale'
bOUNDARY_GROUPScaseDisplay.Pickable = 1
bOUNDARY_GROUPScaseDisplay.Triangulate = 0
bOUNDARY_GROUPScaseDisplay.UseShaderReplacements = 0
bOUNDARY_GROUPScaseDisplay.ShaderReplacements = ''
bOUNDARY_GROUPScaseDisplay.NonlinearSubdivisionLevel = 1
bOUNDARY_GROUPScaseDisplay.UseDataPartitions = 0
bOUNDARY_GROUPScaseDisplay.OSPRayUseScaleArray = 'All Approximate'
bOUNDARY_GROUPScaseDisplay.OSPRayScaleArray = ''
bOUNDARY_GROUPScaseDisplay.OSPRayScaleFunction = 'PiecewiseFunction'
bOUNDARY_GROUPScaseDisplay.OSPRayMaterial = 'None'
bOUNDARY_GROUPScaseDisplay.Orient = 0
bOUNDARY_GROUPScaseDisplay.OrientationMode = 'Direction'
bOUNDARY_GROUPScaseDisplay.SelectOrientationVectors = 'None'
bOUNDARY_GROUPScaseDisplay.Scaling = 0
bOUNDARY_GROUPScaseDisplay.ScaleMode = 'No Data Scaling Off'
bOUNDARY_GROUPScaseDisplay.ScaleFactor = 623.6292724609375
bOUNDARY_GROUPScaseDisplay.SelectScaleArray = 'None'
bOUNDARY_GROUPScaseDisplay.GlyphType = 'Arrow'
bOUNDARY_GROUPScaseDisplay.UseGlyphTable = 0
bOUNDARY_GROUPScaseDisplay.GlyphTableIndexArray = 'None'
bOUNDARY_GROUPScaseDisplay.UseCompositeGlyphTable = 0
bOUNDARY_GROUPScaseDisplay.UseGlyphCullingAndLOD = 0
bOUNDARY_GROUPScaseDisplay.LODValues = []
bOUNDARY_GROUPScaseDisplay.ColorByLODIndex = 0
bOUNDARY_GROUPScaseDisplay.GaussianRadius = 31.181463623046877
bOUNDARY_GROUPScaseDisplay.ShaderPreset = 'Sphere'
bOUNDARY_GROUPScaseDisplay.CustomTriangleScale = 3
bOUNDARY_GROUPScaseDisplay.CustomShader = """ // This custom shader code define a gaussian blur
 // Please take a look into vtkSMPointGaussianRepresentation.cxx
 // for other custom shader examples
 //VTK::Color::Impl
   float dist2 = dot(offsetVCVSOutput.xy,offsetVCVSOutput.xy);
   float gaussian = exp(-0.5*dist2);
   opacity = opacity*gaussian;
"""
bOUNDARY_GROUPScaseDisplay.Emissive = 0
bOUNDARY_GROUPScaseDisplay.ScaleByArray = 0
bOUNDARY_GROUPScaseDisplay.SetScaleArray = [None, '']
bOUNDARY_GROUPScaseDisplay.ScaleArrayComponent = 0
bOUNDARY_GROUPScaseDisplay.UseScaleFunction = 1
bOUNDARY_GROUPScaseDisplay.ScaleTransferFunction = 'PiecewiseFunction'
bOUNDARY_GROUPScaseDisplay.OpacityByArray = 0
bOUNDARY_GROUPScaseDisplay.OpacityArray = [None, '']
bOUNDARY_GROUPScaseDisplay.OpacityArrayComponent = 0
bOUNDARY_GROUPScaseDisplay.OpacityTransferFunction = 'PiecewiseFunction'
bOUNDARY_GROUPScaseDisplay.DataAxesGrid = 'GridAxesRepresentation'
bOUNDARY_GROUPScaseDisplay.SelectionCellLabelBold = 0
bOUNDARY_GROUPScaseDisplay.SelectionCellLabelColor = [0.0, 1.0, 0.0]
bOUNDARY_GROUPScaseDisplay.SelectionCellLabelFontFamily = 'Arial'
bOUNDARY_GROUPScaseDisplay.SelectionCellLabelFontFile = ''
bOUNDARY_GROUPScaseDisplay.SelectionCellLabelFontSize = 18
bOUNDARY_GROUPScaseDisplay.SelectionCellLabelItalic = 0
bOUNDARY_GROUPScaseDisplay.SelectionCellLabelJustification = 'Left'
bOUNDARY_GROUPScaseDisplay.SelectionCellLabelOpacity = 1.0
bOUNDARY_GROUPScaseDisplay.SelectionCellLabelShadow = 0
bOUNDARY_GROUPScaseDisplay.SelectionPointLabelBold = 0
bOUNDARY_GROUPScaseDisplay.SelectionPointLabelColor = [1.0, 1.0, 0.0]
bOUNDARY_GROUPScaseDisplay.SelectionPointLabelFontFamily = 'Arial'
bOUNDARY_GROUPScaseDisplay.SelectionPointLabelFontFile = ''
bOUNDARY_GROUPScaseDisplay.SelectionPointLabelFontSize = 18
bOUNDARY_GROUPScaseDisplay.SelectionPointLabelItalic = 0
bOUNDARY_GROUPScaseDisplay.SelectionPointLabelJustification = 'Left'
bOUNDARY_GROUPScaseDisplay.SelectionPointLabelOpacity = 1.0
bOUNDARY_GROUPScaseDisplay.SelectionPointLabelShadow = 0
bOUNDARY_GROUPScaseDisplay.PolarAxes = 'PolarAxesRepresentation'
bOUNDARY_GROUPScaseDisplay.ScalarOpacityFunction = None
bOUNDARY_GROUPScaseDisplay.ScalarOpacityUnitDistance = 105.64520558198453
bOUNDARY_GROUPScaseDisplay.UseSeparateOpacityArray = 0
bOUNDARY_GROUPScaseDisplay.OpacityArrayName = [None, '']
bOUNDARY_GROUPScaseDisplay.OpacityComponent = 0
bOUNDARY_GROUPScaseDisplay.ExtractedBlockIndex = 1
bOUNDARY_GROUPScaseDisplay.SelectMapper = 'Projected tetra'
bOUNDARY_GROUPScaseDisplay.SamplingDimensions = [128, 128, 128]
bOUNDARY_GROUPScaseDisplay.UseFloatingPointFrameBuffer = 1

# init the 'PiecewiseFunction' selected for 'OSPRayScaleFunction'
bOUNDARY_GROUPScaseDisplay.OSPRayScaleFunction.Points = [0.0, 0.0, 0.5, 0.0, 1.0, 1.0, 0.5, 0.0]
bOUNDARY_GROUPScaseDisplay.OSPRayScaleFunction.UseLogScale = 0

# init the 'Arrow' selected for 'GlyphType'
bOUNDARY_GROUPScaseDisplay.GlyphType.TipResolution = 6
bOUNDARY_GROUPScaseDisplay.GlyphType.TipRadius = 0.1
bOUNDARY_GROUPScaseDisplay.GlyphType.TipLength = 0.35
bOUNDARY_GROUPScaseDisplay.GlyphType.ShaftResolution = 6
bOUNDARY_GROUPScaseDisplay.GlyphType.ShaftRadius = 0.03
bOUNDARY_GROUPScaseDisplay.GlyphType.Invert = 0

# init the 'PiecewiseFunction' selected for 'ScaleTransferFunction'
bOUNDARY_GROUPScaseDisplay.ScaleTransferFunction.Points = [0.0, 0.0, 0.5, 0.0, 1.0, 1.0, 0.5, 0.0]
bOUNDARY_GROUPScaseDisplay.ScaleTransferFunction.UseLogScale = 0

# init the 'PiecewiseFunction' selected for 'OpacityTransferFunction'
bOUNDARY_GROUPScaseDisplay.OpacityTransferFunction.Points = [0.0, 0.0, 0.5, 0.0, 1.0, 1.0, 0.5, 0.0]
bOUNDARY_GROUPScaseDisplay.OpacityTransferFunction.UseLogScale = 0

# init the 'GridAxesRepresentation' selected for 'DataAxesGrid'
bOUNDARY_GROUPScaseDisplay.DataAxesGrid.XTitle = 'X Axis'
bOUNDARY_GROUPScaseDisplay.DataAxesGrid.YTitle = 'Y Axis'
bOUNDARY_GROUPScaseDisplay.DataAxesGrid.ZTitle = 'Z Axis'
bOUNDARY_GROUPScaseDisplay.DataAxesGrid.XTitleFontFamily = 'Arial'
bOUNDARY_GROUPScaseDisplay.DataAxesGrid.XTitleFontFile = ''
bOUNDARY_GROUPScaseDisplay.DataAxesGrid.XTitleBold = 0
bOUNDARY_GROUPScaseDisplay.DataAxesGrid.XTitleItalic = 0
bOUNDARY_GROUPScaseDisplay.DataAxesGrid.XTitleFontSize = 12
bOUNDARY_GROUPScaseDisplay.DataAxesGrid.XTitleShadow = 0
bOUNDARY_GROUPScaseDisplay.DataAxesGrid.XTitleOpacity = 1.0
bOUNDARY_GROUPScaseDisplay.DataAxesGrid.YTitleFontFamily = 'Arial'
bOUNDARY_GROUPScaseDisplay.DataAxesGrid.YTitleFontFile = ''
bOUNDARY_GROUPScaseDisplay.DataAxesGrid.YTitleBold = 0
bOUNDARY_GROUPScaseDisplay.DataAxesGrid.YTitleItalic = 0
bOUNDARY_GROUPScaseDisplay.DataAxesGrid.YTitleFontSize = 12
bOUNDARY_GROUPScaseDisplay.DataAxesGrid.YTitleShadow = 0
bOUNDARY_GROUPScaseDisplay.DataAxesGrid.YTitleOpacity = 1.0
bOUNDARY_GROUPScaseDisplay.DataAxesGrid.ZTitleFontFamily = 'Arial'
bOUNDARY_GROUPScaseDisplay.DataAxesGrid.ZTitleFontFile = ''
bOUNDARY_GROUPScaseDisplay.DataAxesGrid.ZTitleBold = 0
bOUNDARY_GROUPScaseDisplay.DataAxesGrid.ZTitleItalic = 0
bOUNDARY_GROUPScaseDisplay.DataAxesGrid.ZTitleFontSize = 12
bOUNDARY_GROUPScaseDisplay.DataAxesGrid.ZTitleShadow = 0
bOUNDARY_GROUPScaseDisplay.DataAxesGrid.ZTitleOpacity = 1.0
bOUNDARY_GROUPScaseDisplay.DataAxesGrid.FacesToRender = 63
bOUNDARY_GROUPScaseDisplay.DataAxesGrid.CullBackface = 0
bOUNDARY_GROUPScaseDisplay.DataAxesGrid.CullFrontface = 1
bOUNDARY_GROUPScaseDisplay.DataAxesGrid.ShowGrid = 0
bOUNDARY_GROUPScaseDisplay.DataAxesGrid.ShowEdges = 1
bOUNDARY_GROUPScaseDisplay.DataAxesGrid.ShowTicks = 1
bOUNDARY_GROUPScaseDisplay.DataAxesGrid.LabelUniqueEdgesOnly = 1
bOUNDARY_GROUPScaseDisplay.DataAxesGrid.AxesToLabel = 63
bOUNDARY_GROUPScaseDisplay.DataAxesGrid.XLabelFontFamily = 'Arial'
bOUNDARY_GROUPScaseDisplay.DataAxesGrid.XLabelFontFile = ''
bOUNDARY_GROUPScaseDisplay.DataAxesGrid.XLabelBold = 0
bOUNDARY_GROUPScaseDisplay.DataAxesGrid.XLabelItalic = 0
bOUNDARY_GROUPScaseDisplay.DataAxesGrid.XLabelFontSize = 12
bOUNDARY_GROUPScaseDisplay.DataAxesGrid.XLabelShadow = 0
bOUNDARY_GROUPScaseDisplay.DataAxesGrid.XLabelOpacity = 1.0
bOUNDARY_GROUPScaseDisplay.DataAxesGrid.YLabelFontFamily = 'Arial'
bOUNDARY_GROUPScaseDisplay.DataAxesGrid.YLabelFontFile = ''
bOUNDARY_GROUPScaseDisplay.DataAxesGrid.YLabelBold = 0
bOUNDARY_GROUPScaseDisplay.DataAxesGrid.YLabelItalic = 0
bOUNDARY_GROUPScaseDisplay.DataAxesGrid.YLabelFontSize = 12
bOUNDARY_GROUPScaseDisplay.DataAxesGrid.YLabelShadow = 0
bOUNDARY_GROUPScaseDisplay.DataAxesGrid.YLabelOpacity = 1.0
bOUNDARY_GROUPScaseDisplay.DataAxesGrid.ZLabelFontFamily = 'Arial'
bOUNDARY_GROUPScaseDisplay.DataAxesGrid.ZLabelFontFile = ''
bOUNDARY_GROUPScaseDisplay.DataAxesGrid.ZLabelBold = 0
bOUNDARY_GROUPScaseDisplay.DataAxesGrid.ZLabelItalic = 0
bOUNDARY_GROUPScaseDisplay.DataAxesGrid.ZLabelFontSize = 12
bOUNDARY_GROUPScaseDisplay.DataAxesGrid.ZLabelShadow = 0
bOUNDARY_GROUPScaseDisplay.DataAxesGrid.ZLabelOpacity = 1.0
bOUNDARY_GROUPScaseDisplay.DataAxesGrid.XAxisNotation = 'Mixed'
bOUNDARY_GROUPScaseDisplay.DataAxesGrid.XAxisPrecision = 2
bOUNDARY_GROUPScaseDisplay.DataAxesGrid.XAxisUseCustomLabels = 0
bOUNDARY_GROUPScaseDisplay.DataAxesGrid.XAxisLabels = []
bOUNDARY_GROUPScaseDisplay.DataAxesGrid.YAxisNotation = 'Mixed'
bOUNDARY_GROUPScaseDisplay.DataAxesGrid.YAxisPrecision = 2
bOUNDARY_GROUPScaseDisplay.DataAxesGrid.YAxisUseCustomLabels = 0
bOUNDARY_GROUPScaseDisplay.DataAxesGrid.YAxisLabels = []
bOUNDARY_GROUPScaseDisplay.DataAxesGrid.ZAxisNotation = 'Mixed'
bOUNDARY_GROUPScaseDisplay.DataAxesGrid.ZAxisPrecision = 2
bOUNDARY_GROUPScaseDisplay.DataAxesGrid.ZAxisUseCustomLabels = 0
bOUNDARY_GROUPScaseDisplay.DataAxesGrid.ZAxisLabels = []
bOUNDARY_GROUPScaseDisplay.DataAxesGrid.UseCustomBounds = 0
bOUNDARY_GROUPScaseDisplay.DataAxesGrid.CustomBounds = [0.0, 1.0, 0.0, 1.0, 0.0, 1.0]

# init the 'PolarAxesRepresentation' selected for 'PolarAxes'
bOUNDARY_GROUPScaseDisplay.PolarAxes.Visibility = 0
bOUNDARY_GROUPScaseDisplay.PolarAxes.Translation = [0.0, 0.0, 0.0]
bOUNDARY_GROUPScaseDisplay.PolarAxes.Scale = [1.0, 1.0, 1.0]
bOUNDARY_GROUPScaseDisplay.PolarAxes.Orientation = [0.0, 0.0, 0.0]
bOUNDARY_GROUPScaseDisplay.PolarAxes.EnableCustomBounds = [0, 0, 0]
bOUNDARY_GROUPScaseDisplay.PolarAxes.CustomBounds = [0.0, 1.0, 0.0, 1.0, 0.0, 1.0]
bOUNDARY_GROUPScaseDisplay.PolarAxes.EnableCustomRange = 0
bOUNDARY_GROUPScaseDisplay.PolarAxes.CustomRange = [0.0, 1.0]
bOUNDARY_GROUPScaseDisplay.PolarAxes.PolarAxisVisibility = 1
bOUNDARY_GROUPScaseDisplay.PolarAxes.RadialAxesVisibility = 1
bOUNDARY_GROUPScaseDisplay.PolarAxes.DrawRadialGridlines = 1
bOUNDARY_GROUPScaseDisplay.PolarAxes.PolarArcsVisibility = 1
bOUNDARY_GROUPScaseDisplay.PolarAxes.DrawPolarArcsGridlines = 1
bOUNDARY_GROUPScaseDisplay.PolarAxes.NumberOfRadialAxes = 0
bOUNDARY_GROUPScaseDisplay.PolarAxes.AutoSubdividePolarAxis = 1
bOUNDARY_GROUPScaseDisplay.PolarAxes.NumberOfPolarAxis = 0
bOUNDARY_GROUPScaseDisplay.PolarAxes.MinimumRadius = 0.0
bOUNDARY_GROUPScaseDisplay.PolarAxes.MinimumAngle = 0.0
bOUNDARY_GROUPScaseDisplay.PolarAxes.MaximumAngle = 90.0
bOUNDARY_GROUPScaseDisplay.PolarAxes.RadialAxesOriginToPolarAxis = 1
bOUNDARY_GROUPScaseDisplay.PolarAxes.Ratio = 1.0
bOUNDARY_GROUPScaseDisplay.PolarAxes.PolarAxisColor = [1.0, 1.0, 1.0]
bOUNDARY_GROUPScaseDisplay.PolarAxes.PolarArcsColor = [1.0, 1.0, 1.0]
bOUNDARY_GROUPScaseDisplay.PolarAxes.LastRadialAxisColor = [1.0, 1.0, 1.0]
bOUNDARY_GROUPScaseDisplay.PolarAxes.SecondaryPolarArcsColor = [1.0, 1.0, 1.0]
bOUNDARY_GROUPScaseDisplay.PolarAxes.SecondaryRadialAxesColor = [1.0, 1.0, 1.0]
bOUNDARY_GROUPScaseDisplay.PolarAxes.PolarAxisTitleVisibility = 1
bOUNDARY_GROUPScaseDisplay.PolarAxes.PolarAxisTitle = 'Radial Distance'
bOUNDARY_GROUPScaseDisplay.PolarAxes.PolarAxisTitleLocation = 'Bottom'
bOUNDARY_GROUPScaseDisplay.PolarAxes.PolarLabelVisibility = 1
bOUNDARY_GROUPScaseDisplay.PolarAxes.PolarLabelFormat = '%-#6.3g'
bOUNDARY_GROUPScaseDisplay.PolarAxes.PolarLabelExponentLocation = 'Labels'
bOUNDARY_GROUPScaseDisplay.PolarAxes.RadialLabelVisibility = 1
bOUNDARY_GROUPScaseDisplay.PolarAxes.RadialLabelFormat = '%-#3.1f'
bOUNDARY_GROUPScaseDisplay.PolarAxes.RadialLabelLocation = 'Bottom'
bOUNDARY_GROUPScaseDisplay.PolarAxes.RadialUnitsVisibility = 1
bOUNDARY_GROUPScaseDisplay.PolarAxes.ScreenSize = 10.0
bOUNDARY_GROUPScaseDisplay.PolarAxes.PolarAxisTitleOpacity = 1.0
bOUNDARY_GROUPScaseDisplay.PolarAxes.PolarAxisTitleFontFamily = 'Arial'
bOUNDARY_GROUPScaseDisplay.PolarAxes.PolarAxisTitleFontFile = ''
bOUNDARY_GROUPScaseDisplay.PolarAxes.PolarAxisTitleBold = 0
bOUNDARY_GROUPScaseDisplay.PolarAxes.PolarAxisTitleItalic = 0
bOUNDARY_GROUPScaseDisplay.PolarAxes.PolarAxisTitleShadow = 0
bOUNDARY_GROUPScaseDisplay.PolarAxes.PolarAxisTitleFontSize = 12
bOUNDARY_GROUPScaseDisplay.PolarAxes.PolarAxisLabelOpacity = 1.0
bOUNDARY_GROUPScaseDisplay.PolarAxes.PolarAxisLabelFontFamily = 'Arial'
bOUNDARY_GROUPScaseDisplay.PolarAxes.PolarAxisLabelFontFile = ''
bOUNDARY_GROUPScaseDisplay.PolarAxes.PolarAxisLabelBold = 0
bOUNDARY_GROUPScaseDisplay.PolarAxes.PolarAxisLabelItalic = 0
bOUNDARY_GROUPScaseDisplay.PolarAxes.PolarAxisLabelShadow = 0
bOUNDARY_GROUPScaseDisplay.PolarAxes.PolarAxisLabelFontSize = 12
bOUNDARY_GROUPScaseDisplay.PolarAxes.LastRadialAxisTextOpacity = 1.0
bOUNDARY_GROUPScaseDisplay.PolarAxes.LastRadialAxisTextFontFamily = 'Arial'
bOUNDARY_GROUPScaseDisplay.PolarAxes.LastRadialAxisTextFontFile = ''
bOUNDARY_GROUPScaseDisplay.PolarAxes.LastRadialAxisTextBold = 0
bOUNDARY_GROUPScaseDisplay.PolarAxes.LastRadialAxisTextItalic = 0
bOUNDARY_GROUPScaseDisplay.PolarAxes.LastRadialAxisTextShadow = 0
bOUNDARY_GROUPScaseDisplay.PolarAxes.LastRadialAxisTextFontSize = 12
bOUNDARY_GROUPScaseDisplay.PolarAxes.SecondaryRadialAxesTextOpacity = 1.0
bOUNDARY_GROUPScaseDisplay.PolarAxes.SecondaryRadialAxesTextFontFamily = 'Arial'
bOUNDARY_GROUPScaseDisplay.PolarAxes.SecondaryRadialAxesTextFontFile = ''
bOUNDARY_GROUPScaseDisplay.PolarAxes.SecondaryRadialAxesTextBold = 0
bOUNDARY_GROUPScaseDisplay.PolarAxes.SecondaryRadialAxesTextItalic = 0
bOUNDARY_GROUPScaseDisplay.PolarAxes.SecondaryRadialAxesTextShadow = 0
bOUNDARY_GROUPScaseDisplay.PolarAxes.SecondaryRadialAxesTextFontSize = 12
bOUNDARY_GROUPScaseDisplay.PolarAxes.EnableDistanceLOD = 1
bOUNDARY_GROUPScaseDisplay.PolarAxes.DistanceLODThreshold = 0.7
bOUNDARY_GROUPScaseDisplay.PolarAxes.EnableViewAngleLOD = 1
bOUNDARY_GROUPScaseDisplay.PolarAxes.ViewAngleLODThreshold = 0.7
bOUNDARY_GROUPScaseDisplay.PolarAxes.SmallestVisiblePolarAngle = 0.5
bOUNDARY_GROUPScaseDisplay.PolarAxes.PolarTicksVisibility = 1
bOUNDARY_GROUPScaseDisplay.PolarAxes.ArcTicksOriginToPolarAxis = 1
bOUNDARY_GROUPScaseDisplay.PolarAxes.TickLocation = 'Both'
bOUNDARY_GROUPScaseDisplay.PolarAxes.AxisTickVisibility = 1
bOUNDARY_GROUPScaseDisplay.PolarAxes.AxisMinorTickVisibility = 0
bOUNDARY_GROUPScaseDisplay.PolarAxes.ArcTickVisibility = 1
bOUNDARY_GROUPScaseDisplay.PolarAxes.ArcMinorTickVisibility = 0
bOUNDARY_GROUPScaseDisplay.PolarAxes.DeltaAngleMajor = 10.0
bOUNDARY_GROUPScaseDisplay.PolarAxes.DeltaAngleMinor = 5.0
bOUNDARY_GROUPScaseDisplay.PolarAxes.PolarAxisMajorTickSize = 0.0
bOUNDARY_GROUPScaseDisplay.PolarAxes.PolarAxisTickRatioSize = 0.3
bOUNDARY_GROUPScaseDisplay.PolarAxes.PolarAxisMajorTickThickness = 1.0
bOUNDARY_GROUPScaseDisplay.PolarAxes.PolarAxisTickRatioThickness = 0.5
bOUNDARY_GROUPScaseDisplay.PolarAxes.LastRadialAxisMajorTickSize = 0.0
bOUNDARY_GROUPScaseDisplay.PolarAxes.LastRadialAxisTickRatioSize = 0.3
bOUNDARY_GROUPScaseDisplay.PolarAxes.LastRadialAxisMajorTickThickness = 1.0
bOUNDARY_GROUPScaseDisplay.PolarAxes.LastRadialAxisTickRatioThickness = 0.5
bOUNDARY_GROUPScaseDisplay.PolarAxes.ArcMajorTickSize = 0.0
bOUNDARY_GROUPScaseDisplay.PolarAxes.ArcTickRatioSize = 0.3
bOUNDARY_GROUPScaseDisplay.PolarAxes.ArcMajorTickThickness = 1.0
bOUNDARY_GROUPScaseDisplay.PolarAxes.ArcTickRatioThickness = 0.5
bOUNDARY_GROUPScaseDisplay.PolarAxes.Use2DMode = 0
bOUNDARY_GROUPScaseDisplay.PolarAxes.UseLogAxis = 0

# reset view to fit data
renderView1.ResetCamera()

# update the view to ensure updated data information
renderView1.Update()

# set scalar coloring
ColorBy(bOUNDARY_GROUPScaseDisplay, ('FIELD', 'vtkBlockColors'))

# show color bar/color legend
bOUNDARY_GROUPScaseDisplay.SetScalarBarVisibility(renderView1, True)

# get color transfer function/color map for 'vtkBlockColors'
vtkBlockColorsLUT = GetColorTransferFunction('vtkBlockColors')

# get opacity transfer function/opacity map for 'vtkBlockColors'
vtkBlockColorsPWF = GetOpacityTransferFunction('vtkBlockColors')

# create a new 'Extract Block'
extractBlock1 = ExtractBlock(registrationName='ExtractBlock1', Input=bOUNDARY_GROUPScase)
extractBlock1.BlockIndices = []
extractBlock1.PruneOutput = 1
extractBlock1.MaintainStructure = 0

# Properties modified on extractBlock1
extractBlock1.BlockIndices = [6, 5]

# show data in view
extractBlock1Display = Show(extractBlock1, renderView1, 'UnstructuredGridRepresentation')

# trace defaults for the display properties.
extractBlock1Display.Selection = None
extractBlock1Display.Representation = 'Surface'
extractBlock1Display.ColorArrayName = [None, '']
extractBlock1Display.LookupTable = None
extractBlock1Display.MapScalars = 1
extractBlock1Display.MultiComponentsMapping = 0
extractBlock1Display.InterpolateScalarsBeforeMapping = 1
extractBlock1Display.Opacity = 1.0
extractBlock1Display.PointSize = 2.0
extractBlock1Display.LineWidth = 1.0
extractBlock1Display.RenderLinesAsTubes = 0
extractBlock1Display.RenderPointsAsSpheres = 0
extractBlock1Display.Interpolation = 'Gouraud'
extractBlock1Display.Specular = 0.0
extractBlock1Display.SpecularColor = [1.0, 1.0, 1.0]
extractBlock1Display.SpecularPower = 100.0
extractBlock1Display.Luminosity = 0.0
extractBlock1Display.Ambient = 0.0
extractBlock1Display.Diffuse = 1.0
extractBlock1Display.Roughness = 0.3
extractBlock1Display.Metallic = 0.0
extractBlock1Display.EdgeTint = [1.0, 1.0, 1.0]
extractBlock1Display.SelectTCoordArray = 'None'
extractBlock1Display.SelectNormalArray = 'None'
extractBlock1Display.SelectTangentArray = 'None'
extractBlock1Display.Texture = None
extractBlock1Display.RepeatTextures = 1
extractBlock1Display.InterpolateTextures = 0
extractBlock1Display.SeamlessU = 0
extractBlock1Display.SeamlessV = 0
extractBlock1Display.UseMipmapTextures = 0
extractBlock1Display.BaseColorTexture = None
extractBlock1Display.NormalTexture = None
extractBlock1Display.NormalScale = 1.0
extractBlock1Display.MaterialTexture = None
extractBlock1Display.OcclusionStrength = 1.0
extractBlock1Display.EmissiveTexture = None
extractBlock1Display.EmissiveFactor = [1.0, 1.0, 1.0]
extractBlock1Display.FlipTextures = 0
extractBlock1Display.BackfaceRepresentation = 'Follow Frontface'
extractBlock1Display.BackfaceAmbientColor = [1.0, 1.0, 1.0]
extractBlock1Display.BackfaceOpacity = 1.0
extractBlock1Display.Position = [0.0, 0.0, 0.0]
extractBlock1Display.Scale = [1.0, 1.0, 1.0]
extractBlock1Display.Orientation = [0.0, 0.0, 0.0]
extractBlock1Display.Origin = [0.0, 0.0, 0.0]
extractBlock1Display.CoordinateShiftScaleMethod = 'Always Auto Shift Scale'
extractBlock1Display.Pickable = 1
extractBlock1Display.Triangulate = 0
extractBlock1Display.UseShaderReplacements = 0
extractBlock1Display.ShaderReplacements = ''
extractBlock1Display.NonlinearSubdivisionLevel = 1
extractBlock1Display.UseDataPartitions = 0
extractBlock1Display.OSPRayUseScaleArray = 'All Approximate'
extractBlock1Display.OSPRayScaleArray = ''
extractBlock1Display.OSPRayScaleFunction = 'PiecewiseFunction'
extractBlock1Display.OSPRayMaterial = 'None'
extractBlock1Display.Orient = 0
extractBlock1Display.OrientationMode = 'Direction'
extractBlock1Display.SelectOrientationVectors = 'None'
extractBlock1Display.Scaling = 0
extractBlock1Display.ScaleMode = 'No Data Scaling Off'
extractBlock1Display.ScaleFactor = 14.174679183959961
extractBlock1Display.SelectScaleArray = 'None'
extractBlock1Display.GlyphType = 'Arrow'
extractBlock1Display.UseGlyphTable = 0
extractBlock1Display.GlyphTableIndexArray = 'None'
extractBlock1Display.UseCompositeGlyphTable = 0
extractBlock1Display.UseGlyphCullingAndLOD = 0
extractBlock1Display.LODValues = []
extractBlock1Display.ColorByLODIndex = 0
extractBlock1Display.GaussianRadius = 0.7087339591979981
extractBlock1Display.ShaderPreset = 'Sphere'
extractBlock1Display.CustomTriangleScale = 3
extractBlock1Display.CustomShader = """ // This custom shader code define a gaussian blur
 // Please take a look into vtkSMPointGaussianRepresentation.cxx
 // for other custom shader examples
 //VTK::Color::Impl
   float dist2 = dot(offsetVCVSOutput.xy,offsetVCVSOutput.xy);
   float gaussian = exp(-0.5*dist2);
   opacity = opacity*gaussian;
"""
extractBlock1Display.Emissive = 0
extractBlock1Display.ScaleByArray = 0
extractBlock1Display.SetScaleArray = [None, '']
extractBlock1Display.ScaleArrayComponent = 0
extractBlock1Display.UseScaleFunction = 1
extractBlock1Display.ScaleTransferFunction = 'PiecewiseFunction'
extractBlock1Display.OpacityByArray = 0
extractBlock1Display.OpacityArray = [None, '']
extractBlock1Display.OpacityArrayComponent = 0
extractBlock1Display.OpacityTransferFunction = 'PiecewiseFunction'
extractBlock1Display.DataAxesGrid = 'GridAxesRepresentation'
extractBlock1Display.SelectionCellLabelBold = 0
extractBlock1Display.SelectionCellLabelColor = [0.0, 1.0, 0.0]
extractBlock1Display.SelectionCellLabelFontFamily = 'Arial'
extractBlock1Display.SelectionCellLabelFontFile = ''
extractBlock1Display.SelectionCellLabelFontSize = 18
extractBlock1Display.SelectionCellLabelItalic = 0
extractBlock1Display.SelectionCellLabelJustification = 'Left'
extractBlock1Display.SelectionCellLabelOpacity = 1.0
extractBlock1Display.SelectionCellLabelShadow = 0
extractBlock1Display.SelectionPointLabelBold = 0
extractBlock1Display.SelectionPointLabelColor = [1.0, 1.0, 0.0]
extractBlock1Display.SelectionPointLabelFontFamily = 'Arial'
extractBlock1Display.SelectionPointLabelFontFile = ''
extractBlock1Display.SelectionPointLabelFontSize = 18
extractBlock1Display.SelectionPointLabelItalic = 0
extractBlock1Display.SelectionPointLabelJustification = 'Left'
extractBlock1Display.SelectionPointLabelOpacity = 1.0
extractBlock1Display.SelectionPointLabelShadow = 0
extractBlock1Display.PolarAxes = 'PolarAxesRepresentation'
extractBlock1Display.ScalarOpacityFunction = None
extractBlock1Display.ScalarOpacityUnitDistance = 10.49247948145123
extractBlock1Display.UseSeparateOpacityArray = 0
extractBlock1Display.OpacityArrayName = [None, '']
extractBlock1Display.OpacityComponent = 0
extractBlock1Display.ExtractedBlockIndex = 1
extractBlock1Display.SelectMapper = 'Projected tetra'
extractBlock1Display.SamplingDimensions = [128, 128, 128]
extractBlock1Display.UseFloatingPointFrameBuffer = 1

# init the 'PiecewiseFunction' selected for 'OSPRayScaleFunction'
extractBlock1Display.OSPRayScaleFunction.Points = [0.0, 0.0, 0.5, 0.0, 1.0, 1.0, 0.5, 0.0]
extractBlock1Display.OSPRayScaleFunction.UseLogScale = 0

# init the 'Arrow' selected for 'GlyphType'
extractBlock1Display.GlyphType.TipResolution = 6
extractBlock1Display.GlyphType.TipRadius = 0.1
extractBlock1Display.GlyphType.TipLength = 0.35
extractBlock1Display.GlyphType.ShaftResolution = 6
extractBlock1Display.GlyphType.ShaftRadius = 0.03
extractBlock1Display.GlyphType.Invert = 0

# init the 'PiecewiseFunction' selected for 'ScaleTransferFunction'
extractBlock1Display.ScaleTransferFunction.Points = [0.0, 0.0, 0.5, 0.0, 1.0, 1.0, 0.5, 0.0]
extractBlock1Display.ScaleTransferFunction.UseLogScale = 0

# init the 'PiecewiseFunction' selected for 'OpacityTransferFunction'
extractBlock1Display.OpacityTransferFunction.Points = [0.0, 0.0, 0.5, 0.0, 1.0, 1.0, 0.5, 0.0]
extractBlock1Display.OpacityTransferFunction.UseLogScale = 0

# init the 'GridAxesRepresentation' selected for 'DataAxesGrid'
extractBlock1Display.DataAxesGrid.XTitle = 'X Axis'
extractBlock1Display.DataAxesGrid.YTitle = 'Y Axis'
extractBlock1Display.DataAxesGrid.ZTitle = 'Z Axis'
extractBlock1Display.DataAxesGrid.XTitleFontFamily = 'Arial'
extractBlock1Display.DataAxesGrid.XTitleFontFile = ''
extractBlock1Display.DataAxesGrid.XTitleBold = 0
extractBlock1Display.DataAxesGrid.XTitleItalic = 0
extractBlock1Display.DataAxesGrid.XTitleFontSize = 12
extractBlock1Display.DataAxesGrid.XTitleShadow = 0
extractBlock1Display.DataAxesGrid.XTitleOpacity = 1.0
extractBlock1Display.DataAxesGrid.YTitleFontFamily = 'Arial'
extractBlock1Display.DataAxesGrid.YTitleFontFile = ''
extractBlock1Display.DataAxesGrid.YTitleBold = 0
extractBlock1Display.DataAxesGrid.YTitleItalic = 0
extractBlock1Display.DataAxesGrid.YTitleFontSize = 12
extractBlock1Display.DataAxesGrid.YTitleShadow = 0
extractBlock1Display.DataAxesGrid.YTitleOpacity = 1.0
extractBlock1Display.DataAxesGrid.ZTitleFontFamily = 'Arial'
extractBlock1Display.DataAxesGrid.ZTitleFontFile = ''
extractBlock1Display.DataAxesGrid.ZTitleBold = 0
extractBlock1Display.DataAxesGrid.ZTitleItalic = 0
extractBlock1Display.DataAxesGrid.ZTitleFontSize = 12
extractBlock1Display.DataAxesGrid.ZTitleShadow = 0
extractBlock1Display.DataAxesGrid.ZTitleOpacity = 1.0
extractBlock1Display.DataAxesGrid.FacesToRender = 63
extractBlock1Display.DataAxesGrid.CullBackface = 0
extractBlock1Display.DataAxesGrid.CullFrontface = 1
extractBlock1Display.DataAxesGrid.ShowGrid = 0
extractBlock1Display.DataAxesGrid.ShowEdges = 1
extractBlock1Display.DataAxesGrid.ShowTicks = 1
extractBlock1Display.DataAxesGrid.LabelUniqueEdgesOnly = 1
extractBlock1Display.DataAxesGrid.AxesToLabel = 63
extractBlock1Display.DataAxesGrid.XLabelFontFamily = 'Arial'
extractBlock1Display.DataAxesGrid.XLabelFontFile = ''
extractBlock1Display.DataAxesGrid.XLabelBold = 0
extractBlock1Display.DataAxesGrid.XLabelItalic = 0
extractBlock1Display.DataAxesGrid.XLabelFontSize = 12
extractBlock1Display.DataAxesGrid.XLabelShadow = 0
extractBlock1Display.DataAxesGrid.XLabelOpacity = 1.0
extractBlock1Display.DataAxesGrid.YLabelFontFamily = 'Arial'
extractBlock1Display.DataAxesGrid.YLabelFontFile = ''
extractBlock1Display.DataAxesGrid.YLabelBold = 0
extractBlock1Display.DataAxesGrid.YLabelItalic = 0
extractBlock1Display.DataAxesGrid.YLabelFontSize = 12
extractBlock1Display.DataAxesGrid.YLabelShadow = 0
extractBlock1Display.DataAxesGrid.YLabelOpacity = 1.0
extractBlock1Display.DataAxesGrid.ZLabelFontFamily = 'Arial'
extractBlock1Display.DataAxesGrid.ZLabelFontFile = ''
extractBlock1Display.DataAxesGrid.ZLabelBold = 0
extractBlock1Display.DataAxesGrid.ZLabelItalic = 0
extractBlock1Display.DataAxesGrid.ZLabelFontSize = 12
extractBlock1Display.DataAxesGrid.ZLabelShadow = 0
extractBlock1Display.DataAxesGrid.ZLabelOpacity = 1.0
extractBlock1Display.DataAxesGrid.XAxisNotation = 'Mixed'
extractBlock1Display.DataAxesGrid.XAxisPrecision = 2
extractBlock1Display.DataAxesGrid.XAxisUseCustomLabels = 0
extractBlock1Display.DataAxesGrid.XAxisLabels = []
extractBlock1Display.DataAxesGrid.YAxisNotation = 'Mixed'
extractBlock1Display.DataAxesGrid.YAxisPrecision = 2
extractBlock1Display.DataAxesGrid.YAxisUseCustomLabels = 0
extractBlock1Display.DataAxesGrid.YAxisLabels = []
extractBlock1Display.DataAxesGrid.ZAxisNotation = 'Mixed'
extractBlock1Display.DataAxesGrid.ZAxisPrecision = 2
extractBlock1Display.DataAxesGrid.ZAxisUseCustomLabels = 0
extractBlock1Display.DataAxesGrid.ZAxisLabels = []
extractBlock1Display.DataAxesGrid.UseCustomBounds = 0
extractBlock1Display.DataAxesGrid.CustomBounds = [0.0, 1.0, 0.0, 1.0, 0.0, 1.0]

# init the 'PolarAxesRepresentation' selected for 'PolarAxes'
extractBlock1Display.PolarAxes.Visibility = 0
extractBlock1Display.PolarAxes.Translation = [0.0, 0.0, 0.0]
extractBlock1Display.PolarAxes.Scale = [1.0, 1.0, 1.0]
extractBlock1Display.PolarAxes.Orientation = [0.0, 0.0, 0.0]
extractBlock1Display.PolarAxes.EnableCustomBounds = [0, 0, 0]
extractBlock1Display.PolarAxes.CustomBounds = [0.0, 1.0, 0.0, 1.0, 0.0, 1.0]
extractBlock1Display.PolarAxes.EnableCustomRange = 0
extractBlock1Display.PolarAxes.CustomRange = [0.0, 1.0]
extractBlock1Display.PolarAxes.PolarAxisVisibility = 1
extractBlock1Display.PolarAxes.RadialAxesVisibility = 1
extractBlock1Display.PolarAxes.DrawRadialGridlines = 1
extractBlock1Display.PolarAxes.PolarArcsVisibility = 1
extractBlock1Display.PolarAxes.DrawPolarArcsGridlines = 1
extractBlock1Display.PolarAxes.NumberOfRadialAxes = 0
extractBlock1Display.PolarAxes.AutoSubdividePolarAxis = 1
extractBlock1Display.PolarAxes.NumberOfPolarAxis = 0
extractBlock1Display.PolarAxes.MinimumRadius = 0.0
extractBlock1Display.PolarAxes.MinimumAngle = 0.0
extractBlock1Display.PolarAxes.MaximumAngle = 90.0
extractBlock1Display.PolarAxes.RadialAxesOriginToPolarAxis = 1
extractBlock1Display.PolarAxes.Ratio = 1.0
extractBlock1Display.PolarAxes.PolarAxisColor = [1.0, 1.0, 1.0]
extractBlock1Display.PolarAxes.PolarArcsColor = [1.0, 1.0, 1.0]
extractBlock1Display.PolarAxes.LastRadialAxisColor = [1.0, 1.0, 1.0]
extractBlock1Display.PolarAxes.SecondaryPolarArcsColor = [1.0, 1.0, 1.0]
extractBlock1Display.PolarAxes.SecondaryRadialAxesColor = [1.0, 1.0, 1.0]
extractBlock1Display.PolarAxes.PolarAxisTitleVisibility = 1
extractBlock1Display.PolarAxes.PolarAxisTitle = 'Radial Distance'
extractBlock1Display.PolarAxes.PolarAxisTitleLocation = 'Bottom'
extractBlock1Display.PolarAxes.PolarLabelVisibility = 1
extractBlock1Display.PolarAxes.PolarLabelFormat = '%-#6.3g'
extractBlock1Display.PolarAxes.PolarLabelExponentLocation = 'Labels'
extractBlock1Display.PolarAxes.RadialLabelVisibility = 1
extractBlock1Display.PolarAxes.RadialLabelFormat = '%-#3.1f'
extractBlock1Display.PolarAxes.RadialLabelLocation = 'Bottom'
extractBlock1Display.PolarAxes.RadialUnitsVisibility = 1
extractBlock1Display.PolarAxes.ScreenSize = 10.0
extractBlock1Display.PolarAxes.PolarAxisTitleOpacity = 1.0
extractBlock1Display.PolarAxes.PolarAxisTitleFontFamily = 'Arial'
extractBlock1Display.PolarAxes.PolarAxisTitleFontFile = ''
extractBlock1Display.PolarAxes.PolarAxisTitleBold = 0
extractBlock1Display.PolarAxes.PolarAxisTitleItalic = 0
extractBlock1Display.PolarAxes.PolarAxisTitleShadow = 0
extractBlock1Display.PolarAxes.PolarAxisTitleFontSize = 12
extractBlock1Display.PolarAxes.PolarAxisLabelOpacity = 1.0
extractBlock1Display.PolarAxes.PolarAxisLabelFontFamily = 'Arial'
extractBlock1Display.PolarAxes.PolarAxisLabelFontFile = ''
extractBlock1Display.PolarAxes.PolarAxisLabelBold = 0
extractBlock1Display.PolarAxes.PolarAxisLabelItalic = 0
extractBlock1Display.PolarAxes.PolarAxisLabelShadow = 0
extractBlock1Display.PolarAxes.PolarAxisLabelFontSize = 12
extractBlock1Display.PolarAxes.LastRadialAxisTextOpacity = 1.0
extractBlock1Display.PolarAxes.LastRadialAxisTextFontFamily = 'Arial'
extractBlock1Display.PolarAxes.LastRadialAxisTextFontFile = ''
extractBlock1Display.PolarAxes.LastRadialAxisTextBold = 0
extractBlock1Display.PolarAxes.LastRadialAxisTextItalic = 0
extractBlock1Display.PolarAxes.LastRadialAxisTextShadow = 0
extractBlock1Display.PolarAxes.LastRadialAxisTextFontSize = 12
extractBlock1Display.PolarAxes.SecondaryRadialAxesTextOpacity = 1.0
extractBlock1Display.PolarAxes.SecondaryRadialAxesTextFontFamily = 'Arial'
extractBlock1Display.PolarAxes.SecondaryRadialAxesTextFontFile = ''
extractBlock1Display.PolarAxes.SecondaryRadialAxesTextBold = 0
extractBlock1Display.PolarAxes.SecondaryRadialAxesTextItalic = 0
extractBlock1Display.PolarAxes.SecondaryRadialAxesTextShadow = 0
extractBlock1Display.PolarAxes.SecondaryRadialAxesTextFontSize = 12
extractBlock1Display.PolarAxes.EnableDistanceLOD = 1
extractBlock1Display.PolarAxes.DistanceLODThreshold = 0.7
extractBlock1Display.PolarAxes.EnableViewAngleLOD = 1
extractBlock1Display.PolarAxes.ViewAngleLODThreshold = 0.7
extractBlock1Display.PolarAxes.SmallestVisiblePolarAngle = 0.5
extractBlock1Display.PolarAxes.PolarTicksVisibility = 1
extractBlock1Display.PolarAxes.ArcTicksOriginToPolarAxis = 1
extractBlock1Display.PolarAxes.TickLocation = 'Both'
extractBlock1Display.PolarAxes.AxisTickVisibility = 1
extractBlock1Display.PolarAxes.AxisMinorTickVisibility = 0
extractBlock1Display.PolarAxes.ArcTickVisibility = 1
extractBlock1Display.PolarAxes.ArcMinorTickVisibility = 0
extractBlock1Display.PolarAxes.DeltaAngleMajor = 10.0
extractBlock1Display.PolarAxes.DeltaAngleMinor = 5.0
extractBlock1Display.PolarAxes.PolarAxisMajorTickSize = 0.0
extractBlock1Display.PolarAxes.PolarAxisTickRatioSize = 0.3
extractBlock1Display.PolarAxes.PolarAxisMajorTickThickness = 1.0
extractBlock1Display.PolarAxes.PolarAxisTickRatioThickness = 0.5
extractBlock1Display.PolarAxes.LastRadialAxisMajorTickSize = 0.0
extractBlock1Display.PolarAxes.LastRadialAxisTickRatioSize = 0.3
extractBlock1Display.PolarAxes.LastRadialAxisMajorTickThickness = 1.0
extractBlock1Display.PolarAxes.LastRadialAxisTickRatioThickness = 0.5
extractBlock1Display.PolarAxes.ArcMajorTickSize = 0.0
extractBlock1Display.PolarAxes.ArcTickRatioSize = 0.3
extractBlock1Display.PolarAxes.ArcMajorTickThickness = 1.0
extractBlock1Display.PolarAxes.ArcTickRatioThickness = 0.5
extractBlock1Display.PolarAxes.Use2DMode = 0
extractBlock1Display.PolarAxes.UseLogAxis = 0

# hide data in view
Hide(bOUNDARY_GROUPScase, renderView1)

# update the view to ensure updated data information
renderView1.Update()

# set scalar coloring
ColorBy(extractBlock1Display, ('FIELD', 'vtkBlockColors'))

# show color bar/color legend
extractBlock1Display.SetScalarBarVisibility(renderView1, True)

# turn off scalar coloring
ColorBy(extractBlock1Display, None)

# Hide the scalar bar for this color map if no visible data is colored by it.
HideScalarBarIfNotNeeded(vtkBlockColorsLUT, renderView1)

# change solid color
extractBlock1Display.AmbientColor = [1.0, 0.2901960784313726, 0.6352941176470588]
extractBlock1Display.DiffuseColor = [1.0, 0.2901960784313726, 0.6352941176470588]

# set active source
SetActiveSource(bOUNDARY_GROUPScase)

# create a new 'Extract Block'
extractBlock2 = ExtractBlock(registrationName='ExtractBlock2', Input=bOUNDARY_GROUPScase)
extractBlock2.BlockIndices = []
extractBlock2.PruneOutput = 1
extractBlock2.MaintainStructure = 0

# Properties modified on extractBlock2
extractBlock2.BlockIndices = [4, 8]

# show data in view
extractBlock2Display = Show(extractBlock2, renderView1, 'UnstructuredGridRepresentation')

# trace defaults for the display properties.
extractBlock2Display.Selection = None
extractBlock2Display.Representation = 'Surface'
extractBlock2Display.ColorArrayName = [None, '']
extractBlock2Display.LookupTable = None
extractBlock2Display.MapScalars = 1
extractBlock2Display.MultiComponentsMapping = 0
extractBlock2Display.InterpolateScalarsBeforeMapping = 1
extractBlock2Display.Opacity = 1.0
extractBlock2Display.PointSize = 2.0
extractBlock2Display.LineWidth = 1.0
extractBlock2Display.RenderLinesAsTubes = 0
extractBlock2Display.RenderPointsAsSpheres = 0
extractBlock2Display.Interpolation = 'Gouraud'
extractBlock2Display.Specular = 0.0
extractBlock2Display.SpecularColor = [1.0, 1.0, 1.0]
extractBlock2Display.SpecularPower = 100.0
extractBlock2Display.Luminosity = 0.0
extractBlock2Display.Ambient = 0.0
extractBlock2Display.Diffuse = 1.0
extractBlock2Display.Roughness = 0.3
extractBlock2Display.Metallic = 0.0
extractBlock2Display.EdgeTint = [1.0, 1.0, 1.0]
extractBlock2Display.SelectTCoordArray = 'None'
extractBlock2Display.SelectNormalArray = 'None'
extractBlock2Display.SelectTangentArray = 'None'
extractBlock2Display.Texture = None
extractBlock2Display.RepeatTextures = 1
extractBlock2Display.InterpolateTextures = 0
extractBlock2Display.SeamlessU = 0
extractBlock2Display.SeamlessV = 0
extractBlock2Display.UseMipmapTextures = 0
extractBlock2Display.BaseColorTexture = None
extractBlock2Display.NormalTexture = None
extractBlock2Display.NormalScale = 1.0
extractBlock2Display.MaterialTexture = None
extractBlock2Display.OcclusionStrength = 1.0
extractBlock2Display.EmissiveTexture = None
extractBlock2Display.EmissiveFactor = [1.0, 1.0, 1.0]
extractBlock2Display.FlipTextures = 0
extractBlock2Display.BackfaceRepresentation = 'Follow Frontface'
extractBlock2Display.BackfaceAmbientColor = [1.0, 1.0, 1.0]
extractBlock2Display.BackfaceOpacity = 1.0
extractBlock2Display.Position = [0.0, 0.0, 0.0]
extractBlock2Display.Scale = [1.0, 1.0, 1.0]
extractBlock2Display.Orientation = [0.0, 0.0, 0.0]
extractBlock2Display.Origin = [0.0, 0.0, 0.0]
extractBlock2Display.CoordinateShiftScaleMethod = 'Always Auto Shift Scale'
extractBlock2Display.Pickable = 1
extractBlock2Display.Triangulate = 0
extractBlock2Display.UseShaderReplacements = 0
extractBlock2Display.ShaderReplacements = ''
extractBlock2Display.NonlinearSubdivisionLevel = 1
extractBlock2Display.UseDataPartitions = 0
extractBlock2Display.OSPRayUseScaleArray = 'All Approximate'
extractBlock2Display.OSPRayScaleArray = ''
extractBlock2Display.OSPRayScaleFunction = 'PiecewiseFunction'
extractBlock2Display.OSPRayMaterial = 'None'
extractBlock2Display.Orient = 0
extractBlock2Display.OrientationMode = 'Direction'
extractBlock2Display.SelectOrientationVectors = 'None'
extractBlock2Display.Scaling = 0
extractBlock2Display.ScaleMode = 'No Data Scaling Off'
extractBlock2Display.ScaleFactor = 199.71802368164063
extractBlock2Display.SelectScaleArray = 'None'
extractBlock2Display.GlyphType = 'Arrow'
extractBlock2Display.UseGlyphTable = 0
extractBlock2Display.GlyphTableIndexArray = 'None'
extractBlock2Display.UseCompositeGlyphTable = 0
extractBlock2Display.UseGlyphCullingAndLOD = 0
extractBlock2Display.LODValues = []
extractBlock2Display.ColorByLODIndex = 0
extractBlock2Display.GaussianRadius = 9.985901184082032
extractBlock2Display.ShaderPreset = 'Sphere'
extractBlock2Display.CustomTriangleScale = 3
extractBlock2Display.CustomShader = """ // This custom shader code define a gaussian blur
 // Please take a look into vtkSMPointGaussianRepresentation.cxx
 // for other custom shader examples
 //VTK::Color::Impl
   float dist2 = dot(offsetVCVSOutput.xy,offsetVCVSOutput.xy);
   float gaussian = exp(-0.5*dist2);
   opacity = opacity*gaussian;
"""
extractBlock2Display.Emissive = 0
extractBlock2Display.ScaleByArray = 0
extractBlock2Display.SetScaleArray = [None, '']
extractBlock2Display.ScaleArrayComponent = 0
extractBlock2Display.UseScaleFunction = 1
extractBlock2Display.ScaleTransferFunction = 'PiecewiseFunction'
extractBlock2Display.OpacityByArray = 0
extractBlock2Display.OpacityArray = [None, '']
extractBlock2Display.OpacityArrayComponent = 0
extractBlock2Display.OpacityTransferFunction = 'PiecewiseFunction'
extractBlock2Display.DataAxesGrid = 'GridAxesRepresentation'
extractBlock2Display.SelectionCellLabelBold = 0
extractBlock2Display.SelectionCellLabelColor = [0.0, 1.0, 0.0]
extractBlock2Display.SelectionCellLabelFontFamily = 'Arial'
extractBlock2Display.SelectionCellLabelFontFile = ''
extractBlock2Display.SelectionCellLabelFontSize = 18
extractBlock2Display.SelectionCellLabelItalic = 0
extractBlock2Display.SelectionCellLabelJustification = 'Left'
extractBlock2Display.SelectionCellLabelOpacity = 1.0
extractBlock2Display.SelectionCellLabelShadow = 0
extractBlock2Display.SelectionPointLabelBold = 0
extractBlock2Display.SelectionPointLabelColor = [1.0, 1.0, 0.0]
extractBlock2Display.SelectionPointLabelFontFamily = 'Arial'
extractBlock2Display.SelectionPointLabelFontFile = ''
extractBlock2Display.SelectionPointLabelFontSize = 18
extractBlock2Display.SelectionPointLabelItalic = 0
extractBlock2Display.SelectionPointLabelJustification = 'Left'
extractBlock2Display.SelectionPointLabelOpacity = 1.0
extractBlock2Display.SelectionPointLabelShadow = 0
extractBlock2Display.PolarAxes = 'PolarAxesRepresentation'
extractBlock2Display.ScalarOpacityFunction = None
extractBlock2Display.ScalarOpacityUnitDistance = 40.93880235538164
extractBlock2Display.UseSeparateOpacityArray = 0
extractBlock2Display.OpacityArrayName = [None, '']
extractBlock2Display.OpacityComponent = 0
extractBlock2Display.ExtractedBlockIndex = 1
extractBlock2Display.SelectMapper = 'Projected tetra'
extractBlock2Display.SamplingDimensions = [128, 128, 128]
extractBlock2Display.UseFloatingPointFrameBuffer = 1

# init the 'PiecewiseFunction' selected for 'OSPRayScaleFunction'
extractBlock2Display.OSPRayScaleFunction.Points = [0.0, 0.0, 0.5, 0.0, 1.0, 1.0, 0.5, 0.0]
extractBlock2Display.OSPRayScaleFunction.UseLogScale = 0

# init the 'Arrow' selected for 'GlyphType'
extractBlock2Display.GlyphType.TipResolution = 6
extractBlock2Display.GlyphType.TipRadius = 0.1
extractBlock2Display.GlyphType.TipLength = 0.35
extractBlock2Display.GlyphType.ShaftResolution = 6
extractBlock2Display.GlyphType.ShaftRadius = 0.03
extractBlock2Display.GlyphType.Invert = 0

# init the 'PiecewiseFunction' selected for 'ScaleTransferFunction'
extractBlock2Display.ScaleTransferFunction.Points = [0.0, 0.0, 0.5, 0.0, 1.0, 1.0, 0.5, 0.0]
extractBlock2Display.ScaleTransferFunction.UseLogScale = 0

# init the 'PiecewiseFunction' selected for 'OpacityTransferFunction'
extractBlock2Display.OpacityTransferFunction.Points = [0.0, 0.0, 0.5, 0.0, 1.0, 1.0, 0.5, 0.0]
extractBlock2Display.OpacityTransferFunction.UseLogScale = 0

# init the 'GridAxesRepresentation' selected for 'DataAxesGrid'
extractBlock2Display.DataAxesGrid.XTitle = 'X Axis'
extractBlock2Display.DataAxesGrid.YTitle = 'Y Axis'
extractBlock2Display.DataAxesGrid.ZTitle = 'Z Axis'
extractBlock2Display.DataAxesGrid.XTitleFontFamily = 'Arial'
extractBlock2Display.DataAxesGrid.XTitleFontFile = ''
extractBlock2Display.DataAxesGrid.XTitleBold = 0
extractBlock2Display.DataAxesGrid.XTitleItalic = 0
extractBlock2Display.DataAxesGrid.XTitleFontSize = 12
extractBlock2Display.DataAxesGrid.XTitleShadow = 0
extractBlock2Display.DataAxesGrid.XTitleOpacity = 1.0
extractBlock2Display.DataAxesGrid.YTitleFontFamily = 'Arial'
extractBlock2Display.DataAxesGrid.YTitleFontFile = ''
extractBlock2Display.DataAxesGrid.YTitleBold = 0
extractBlock2Display.DataAxesGrid.YTitleItalic = 0
extractBlock2Display.DataAxesGrid.YTitleFontSize = 12
extractBlock2Display.DataAxesGrid.YTitleShadow = 0
extractBlock2Display.DataAxesGrid.YTitleOpacity = 1.0
extractBlock2Display.DataAxesGrid.ZTitleFontFamily = 'Arial'
extractBlock2Display.DataAxesGrid.ZTitleFontFile = ''
extractBlock2Display.DataAxesGrid.ZTitleBold = 0
extractBlock2Display.DataAxesGrid.ZTitleItalic = 0
extractBlock2Display.DataAxesGrid.ZTitleFontSize = 12
extractBlock2Display.DataAxesGrid.ZTitleShadow = 0
extractBlock2Display.DataAxesGrid.ZTitleOpacity = 1.0
extractBlock2Display.DataAxesGrid.FacesToRender = 63
extractBlock2Display.DataAxesGrid.CullBackface = 0
extractBlock2Display.DataAxesGrid.CullFrontface = 1
extractBlock2Display.DataAxesGrid.ShowGrid = 0
extractBlock2Display.DataAxesGrid.ShowEdges = 1
extractBlock2Display.DataAxesGrid.ShowTicks = 1
extractBlock2Display.DataAxesGrid.LabelUniqueEdgesOnly = 1
extractBlock2Display.DataAxesGrid.AxesToLabel = 63
extractBlock2Display.DataAxesGrid.XLabelFontFamily = 'Arial'
extractBlock2Display.DataAxesGrid.XLabelFontFile = ''
extractBlock2Display.DataAxesGrid.XLabelBold = 0
extractBlock2Display.DataAxesGrid.XLabelItalic = 0
extractBlock2Display.DataAxesGrid.XLabelFontSize = 12
extractBlock2Display.DataAxesGrid.XLabelShadow = 0
extractBlock2Display.DataAxesGrid.XLabelOpacity = 1.0
extractBlock2Display.DataAxesGrid.YLabelFontFamily = 'Arial'
extractBlock2Display.DataAxesGrid.YLabelFontFile = ''
extractBlock2Display.DataAxesGrid.YLabelBold = 0
extractBlock2Display.DataAxesGrid.YLabelItalic = 0
extractBlock2Display.DataAxesGrid.YLabelFontSize = 12
extractBlock2Display.DataAxesGrid.YLabelShadow = 0
extractBlock2Display.DataAxesGrid.YLabelOpacity = 1.0
extractBlock2Display.DataAxesGrid.ZLabelFontFamily = 'Arial'
extractBlock2Display.DataAxesGrid.ZLabelFontFile = ''
extractBlock2Display.DataAxesGrid.ZLabelBold = 0
extractBlock2Display.DataAxesGrid.ZLabelItalic = 0
extractBlock2Display.DataAxesGrid.ZLabelFontSize = 12
extractBlock2Display.DataAxesGrid.ZLabelShadow = 0
extractBlock2Display.DataAxesGrid.ZLabelOpacity = 1.0
extractBlock2Display.DataAxesGrid.XAxisNotation = 'Mixed'
extractBlock2Display.DataAxesGrid.XAxisPrecision = 2
extractBlock2Display.DataAxesGrid.XAxisUseCustomLabels = 0
extractBlock2Display.DataAxesGrid.XAxisLabels = []
extractBlock2Display.DataAxesGrid.YAxisNotation = 'Mixed'
extractBlock2Display.DataAxesGrid.YAxisPrecision = 2
extractBlock2Display.DataAxesGrid.YAxisUseCustomLabels = 0
extractBlock2Display.DataAxesGrid.YAxisLabels = []
extractBlock2Display.DataAxesGrid.ZAxisNotation = 'Mixed'
extractBlock2Display.DataAxesGrid.ZAxisPrecision = 2
extractBlock2Display.DataAxesGrid.ZAxisUseCustomLabels = 0
extractBlock2Display.DataAxesGrid.ZAxisLabels = []
extractBlock2Display.DataAxesGrid.UseCustomBounds = 0
extractBlock2Display.DataAxesGrid.CustomBounds = [0.0, 1.0, 0.0, 1.0, 0.0, 1.0]

# init the 'PolarAxesRepresentation' selected for 'PolarAxes'
extractBlock2Display.PolarAxes.Visibility = 0
extractBlock2Display.PolarAxes.Translation = [0.0, 0.0, 0.0]
extractBlock2Display.PolarAxes.Scale = [1.0, 1.0, 1.0]
extractBlock2Display.PolarAxes.Orientation = [0.0, 0.0, 0.0]
extractBlock2Display.PolarAxes.EnableCustomBounds = [0, 0, 0]
extractBlock2Display.PolarAxes.CustomBounds = [0.0, 1.0, 0.0, 1.0, 0.0, 1.0]
extractBlock2Display.PolarAxes.EnableCustomRange = 0
extractBlock2Display.PolarAxes.CustomRange = [0.0, 1.0]
extractBlock2Display.PolarAxes.PolarAxisVisibility = 1
extractBlock2Display.PolarAxes.RadialAxesVisibility = 1
extractBlock2Display.PolarAxes.DrawRadialGridlines = 1
extractBlock2Display.PolarAxes.PolarArcsVisibility = 1
extractBlock2Display.PolarAxes.DrawPolarArcsGridlines = 1
extractBlock2Display.PolarAxes.NumberOfRadialAxes = 0
extractBlock2Display.PolarAxes.AutoSubdividePolarAxis = 1
extractBlock2Display.PolarAxes.NumberOfPolarAxis = 0
extractBlock2Display.PolarAxes.MinimumRadius = 0.0
extractBlock2Display.PolarAxes.MinimumAngle = 0.0
extractBlock2Display.PolarAxes.MaximumAngle = 90.0
extractBlock2Display.PolarAxes.RadialAxesOriginToPolarAxis = 1
extractBlock2Display.PolarAxes.Ratio = 1.0
extractBlock2Display.PolarAxes.PolarAxisColor = [1.0, 1.0, 1.0]
extractBlock2Display.PolarAxes.PolarArcsColor = [1.0, 1.0, 1.0]
extractBlock2Display.PolarAxes.LastRadialAxisColor = [1.0, 1.0, 1.0]
extractBlock2Display.PolarAxes.SecondaryPolarArcsColor = [1.0, 1.0, 1.0]
extractBlock2Display.PolarAxes.SecondaryRadialAxesColor = [1.0, 1.0, 1.0]
extractBlock2Display.PolarAxes.PolarAxisTitleVisibility = 1
extractBlock2Display.PolarAxes.PolarAxisTitle = 'Radial Distance'
extractBlock2Display.PolarAxes.PolarAxisTitleLocation = 'Bottom'
extractBlock2Display.PolarAxes.PolarLabelVisibility = 1
extractBlock2Display.PolarAxes.PolarLabelFormat = '%-#6.3g'
extractBlock2Display.PolarAxes.PolarLabelExponentLocation = 'Labels'
extractBlock2Display.PolarAxes.RadialLabelVisibility = 1
extractBlock2Display.PolarAxes.RadialLabelFormat = '%-#3.1f'
extractBlock2Display.PolarAxes.RadialLabelLocation = 'Bottom'
extractBlock2Display.PolarAxes.RadialUnitsVisibility = 1
extractBlock2Display.PolarAxes.ScreenSize = 10.0
extractBlock2Display.PolarAxes.PolarAxisTitleOpacity = 1.0
extractBlock2Display.PolarAxes.PolarAxisTitleFontFamily = 'Arial'
extractBlock2Display.PolarAxes.PolarAxisTitleFontFile = ''
extractBlock2Display.PolarAxes.PolarAxisTitleBold = 0
extractBlock2Display.PolarAxes.PolarAxisTitleItalic = 0
extractBlock2Display.PolarAxes.PolarAxisTitleShadow = 0
extractBlock2Display.PolarAxes.PolarAxisTitleFontSize = 12
extractBlock2Display.PolarAxes.PolarAxisLabelOpacity = 1.0
extractBlock2Display.PolarAxes.PolarAxisLabelFontFamily = 'Arial'
extractBlock2Display.PolarAxes.PolarAxisLabelFontFile = ''
extractBlock2Display.PolarAxes.PolarAxisLabelBold = 0
extractBlock2Display.PolarAxes.PolarAxisLabelItalic = 0
extractBlock2Display.PolarAxes.PolarAxisLabelShadow = 0
extractBlock2Display.PolarAxes.PolarAxisLabelFontSize = 12
extractBlock2Display.PolarAxes.LastRadialAxisTextOpacity = 1.0
extractBlock2Display.PolarAxes.LastRadialAxisTextFontFamily = 'Arial'
extractBlock2Display.PolarAxes.LastRadialAxisTextFontFile = ''
extractBlock2Display.PolarAxes.LastRadialAxisTextBold = 0
extractBlock2Display.PolarAxes.LastRadialAxisTextItalic = 0
extractBlock2Display.PolarAxes.LastRadialAxisTextShadow = 0
extractBlock2Display.PolarAxes.LastRadialAxisTextFontSize = 12
extractBlock2Display.PolarAxes.SecondaryRadialAxesTextOpacity = 1.0
extractBlock2Display.PolarAxes.SecondaryRadialAxesTextFontFamily = 'Arial'
extractBlock2Display.PolarAxes.SecondaryRadialAxesTextFontFile = ''
extractBlock2Display.PolarAxes.SecondaryRadialAxesTextBold = 0
extractBlock2Display.PolarAxes.SecondaryRadialAxesTextItalic = 0
extractBlock2Display.PolarAxes.SecondaryRadialAxesTextShadow = 0
extractBlock2Display.PolarAxes.SecondaryRadialAxesTextFontSize = 12
extractBlock2Display.PolarAxes.EnableDistanceLOD = 1
extractBlock2Display.PolarAxes.DistanceLODThreshold = 0.7
extractBlock2Display.PolarAxes.EnableViewAngleLOD = 1
extractBlock2Display.PolarAxes.ViewAngleLODThreshold = 0.7
extractBlock2Display.PolarAxes.SmallestVisiblePolarAngle = 0.5
extractBlock2Display.PolarAxes.PolarTicksVisibility = 1
extractBlock2Display.PolarAxes.ArcTicksOriginToPolarAxis = 1
extractBlock2Display.PolarAxes.TickLocation = 'Both'
extractBlock2Display.PolarAxes.AxisTickVisibility = 1
extractBlock2Display.PolarAxes.AxisMinorTickVisibility = 0
extractBlock2Display.PolarAxes.ArcTickVisibility = 1
extractBlock2Display.PolarAxes.ArcMinorTickVisibility = 0
extractBlock2Display.PolarAxes.DeltaAngleMajor = 10.0
extractBlock2Display.PolarAxes.DeltaAngleMinor = 5.0
extractBlock2Display.PolarAxes.PolarAxisMajorTickSize = 0.0
extractBlock2Display.PolarAxes.PolarAxisTickRatioSize = 0.3
extractBlock2Display.PolarAxes.PolarAxisMajorTickThickness = 1.0
extractBlock2Display.PolarAxes.PolarAxisTickRatioThickness = 0.5
extractBlock2Display.PolarAxes.LastRadialAxisMajorTickSize = 0.0
extractBlock2Display.PolarAxes.LastRadialAxisTickRatioSize = 0.3
extractBlock2Display.PolarAxes.LastRadialAxisMajorTickThickness = 1.0
extractBlock2Display.PolarAxes.LastRadialAxisTickRatioThickness = 0.5
extractBlock2Display.PolarAxes.ArcMajorTickSize = 0.0
extractBlock2Display.PolarAxes.ArcTickRatioSize = 0.3
extractBlock2Display.PolarAxes.ArcMajorTickThickness = 1.0
extractBlock2Display.PolarAxes.ArcTickRatioThickness = 0.5
extractBlock2Display.PolarAxes.Use2DMode = 0
extractBlock2Display.PolarAxes.UseLogAxis = 0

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

# set active source
SetActiveSource(bOUNDARY_GROUPScase)

# create a new 'Extract Block'
extractBlock3 = ExtractBlock(registrationName='ExtractBlock3', Input=bOUNDARY_GROUPScase)
extractBlock3.BlockIndices = []
extractBlock3.PruneOutput = 1
extractBlock3.MaintainStructure = 0

# Properties modified on extractBlock3
extractBlock3.BlockIndices = [1]

# show data in view
extractBlock3Display = Show(extractBlock3, renderView1, 'UnstructuredGridRepresentation')

# trace defaults for the display properties.
extractBlock3Display.Selection = None
extractBlock3Display.Representation = 'Surface'
extractBlock3Display.ColorArrayName = [None, '']
extractBlock3Display.LookupTable = None
extractBlock3Display.MapScalars = 1
extractBlock3Display.MultiComponentsMapping = 0
extractBlock3Display.InterpolateScalarsBeforeMapping = 1
extractBlock3Display.Opacity = 1.0
extractBlock3Display.PointSize = 2.0
extractBlock3Display.LineWidth = 1.0
extractBlock3Display.RenderLinesAsTubes = 0
extractBlock3Display.RenderPointsAsSpheres = 0
extractBlock3Display.Interpolation = 'Gouraud'
extractBlock3Display.Specular = 0.0
extractBlock3Display.SpecularColor = [1.0, 1.0, 1.0]
extractBlock3Display.SpecularPower = 100.0
extractBlock3Display.Luminosity = 0.0
extractBlock3Display.Ambient = 0.0
extractBlock3Display.Diffuse = 1.0
extractBlock3Display.Roughness = 0.3
extractBlock3Display.Metallic = 0.0
extractBlock3Display.EdgeTint = [1.0, 1.0, 1.0]
extractBlock3Display.SelectTCoordArray = 'None'
extractBlock3Display.SelectNormalArray = 'None'
extractBlock3Display.SelectTangentArray = 'None'
extractBlock3Display.Texture = None
extractBlock3Display.RepeatTextures = 1
extractBlock3Display.InterpolateTextures = 0
extractBlock3Display.SeamlessU = 0
extractBlock3Display.SeamlessV = 0
extractBlock3Display.UseMipmapTextures = 0
extractBlock3Display.BaseColorTexture = None
extractBlock3Display.NormalTexture = None
extractBlock3Display.NormalScale = 1.0
extractBlock3Display.MaterialTexture = None
extractBlock3Display.OcclusionStrength = 1.0
extractBlock3Display.EmissiveTexture = None
extractBlock3Display.EmissiveFactor = [1.0, 1.0, 1.0]
extractBlock3Display.FlipTextures = 0
extractBlock3Display.BackfaceRepresentation = 'Follow Frontface'
extractBlock3Display.BackfaceAmbientColor = [1.0, 1.0, 1.0]
extractBlock3Display.BackfaceOpacity = 1.0
extractBlock3Display.Position = [0.0, 0.0, 0.0]
extractBlock3Display.Scale = [1.0, 1.0, 1.0]
extractBlock3Display.Orientation = [0.0, 0.0, 0.0]
extractBlock3Display.Origin = [0.0, 0.0, 0.0]
extractBlock3Display.CoordinateShiftScaleMethod = 'Always Auto Shift Scale'
extractBlock3Display.Pickable = 1
extractBlock3Display.Triangulate = 0
extractBlock3Display.UseShaderReplacements = 0
extractBlock3Display.ShaderReplacements = ''
extractBlock3Display.NonlinearSubdivisionLevel = 1
extractBlock3Display.UseDataPartitions = 0
extractBlock3Display.OSPRayUseScaleArray = 'All Approximate'
extractBlock3Display.OSPRayScaleArray = ''
extractBlock3Display.OSPRayScaleFunction = 'PiecewiseFunction'
extractBlock3Display.OSPRayMaterial = 'None'
extractBlock3Display.Orient = 0
extractBlock3Display.OrientationMode = 'Direction'
extractBlock3Display.SelectOrientationVectors = 'None'
extractBlock3Display.Scaling = 0
extractBlock3Display.ScaleMode = 'No Data Scaling Off'
extractBlock3Display.ScaleFactor = 623.470947265625
extractBlock3Display.SelectScaleArray = 'None'
extractBlock3Display.GlyphType = 'Arrow'
extractBlock3Display.UseGlyphTable = 0
extractBlock3Display.GlyphTableIndexArray = 'None'
extractBlock3Display.UseCompositeGlyphTable = 0
extractBlock3Display.UseGlyphCullingAndLOD = 0
extractBlock3Display.LODValues = []
extractBlock3Display.ColorByLODIndex = 0
extractBlock3Display.GaussianRadius = 31.17354736328125
extractBlock3Display.ShaderPreset = 'Sphere'
extractBlock3Display.CustomTriangleScale = 3
extractBlock3Display.CustomShader = """ // This custom shader code define a gaussian blur
 // Please take a look into vtkSMPointGaussianRepresentation.cxx
 // for other custom shader examples
 //VTK::Color::Impl
   float dist2 = dot(offsetVCVSOutput.xy,offsetVCVSOutput.xy);
   float gaussian = exp(-0.5*dist2);
   opacity = opacity*gaussian;
"""
extractBlock3Display.Emissive = 0
extractBlock3Display.ScaleByArray = 0
extractBlock3Display.SetScaleArray = [None, '']
extractBlock3Display.ScaleArrayComponent = 0
extractBlock3Display.UseScaleFunction = 1
extractBlock3Display.ScaleTransferFunction = 'PiecewiseFunction'
extractBlock3Display.OpacityByArray = 0
extractBlock3Display.OpacityArray = [None, '']
extractBlock3Display.OpacityArrayComponent = 0
extractBlock3Display.OpacityTransferFunction = 'PiecewiseFunction'
extractBlock3Display.DataAxesGrid = 'GridAxesRepresentation'
extractBlock3Display.SelectionCellLabelBold = 0
extractBlock3Display.SelectionCellLabelColor = [0.0, 1.0, 0.0]
extractBlock3Display.SelectionCellLabelFontFamily = 'Arial'
extractBlock3Display.SelectionCellLabelFontFile = ''
extractBlock3Display.SelectionCellLabelFontSize = 18
extractBlock3Display.SelectionCellLabelItalic = 0
extractBlock3Display.SelectionCellLabelJustification = 'Left'
extractBlock3Display.SelectionCellLabelOpacity = 1.0
extractBlock3Display.SelectionCellLabelShadow = 0
extractBlock3Display.SelectionPointLabelBold = 0
extractBlock3Display.SelectionPointLabelColor = [1.0, 1.0, 0.0]
extractBlock3Display.SelectionPointLabelFontFamily = 'Arial'
extractBlock3Display.SelectionPointLabelFontFile = ''
extractBlock3Display.SelectionPointLabelFontSize = 18
extractBlock3Display.SelectionPointLabelItalic = 0
extractBlock3Display.SelectionPointLabelJustification = 'Left'
extractBlock3Display.SelectionPointLabelOpacity = 1.0
extractBlock3Display.SelectionPointLabelShadow = 0
extractBlock3Display.PolarAxes = 'PolarAxesRepresentation'
extractBlock3Display.ScalarOpacityFunction = None
extractBlock3Display.ScalarOpacityUnitDistance = 177.9656587626102
extractBlock3Display.UseSeparateOpacityArray = 0
extractBlock3Display.OpacityArrayName = [None, '']
extractBlock3Display.OpacityComponent = 0
extractBlock3Display.ExtractedBlockIndex = 1
extractBlock3Display.SelectMapper = 'Projected tetra'
extractBlock3Display.SamplingDimensions = [128, 128, 128]
extractBlock3Display.UseFloatingPointFrameBuffer = 1

# init the 'PiecewiseFunction' selected for 'OSPRayScaleFunction'
extractBlock3Display.OSPRayScaleFunction.Points = [0.0, 0.0, 0.5, 0.0, 1.0, 1.0, 0.5, 0.0]
extractBlock3Display.OSPRayScaleFunction.UseLogScale = 0

# init the 'Arrow' selected for 'GlyphType'
extractBlock3Display.GlyphType.TipResolution = 6
extractBlock3Display.GlyphType.TipRadius = 0.1
extractBlock3Display.GlyphType.TipLength = 0.35
extractBlock3Display.GlyphType.ShaftResolution = 6
extractBlock3Display.GlyphType.ShaftRadius = 0.03
extractBlock3Display.GlyphType.Invert = 0

# init the 'PiecewiseFunction' selected for 'ScaleTransferFunction'
extractBlock3Display.ScaleTransferFunction.Points = [0.0, 0.0, 0.5, 0.0, 1.0, 1.0, 0.5, 0.0]
extractBlock3Display.ScaleTransferFunction.UseLogScale = 0

# init the 'PiecewiseFunction' selected for 'OpacityTransferFunction'
extractBlock3Display.OpacityTransferFunction.Points = [0.0, 0.0, 0.5, 0.0, 1.0, 1.0, 0.5, 0.0]
extractBlock3Display.OpacityTransferFunction.UseLogScale = 0

# init the 'GridAxesRepresentation' selected for 'DataAxesGrid'
extractBlock3Display.DataAxesGrid.XTitle = 'X Axis'
extractBlock3Display.DataAxesGrid.YTitle = 'Y Axis'
extractBlock3Display.DataAxesGrid.ZTitle = 'Z Axis'
extractBlock3Display.DataAxesGrid.XTitleFontFamily = 'Arial'
extractBlock3Display.DataAxesGrid.XTitleFontFile = ''
extractBlock3Display.DataAxesGrid.XTitleBold = 0
extractBlock3Display.DataAxesGrid.XTitleItalic = 0
extractBlock3Display.DataAxesGrid.XTitleFontSize = 12
extractBlock3Display.DataAxesGrid.XTitleShadow = 0
extractBlock3Display.DataAxesGrid.XTitleOpacity = 1.0
extractBlock3Display.DataAxesGrid.YTitleFontFamily = 'Arial'
extractBlock3Display.DataAxesGrid.YTitleFontFile = ''
extractBlock3Display.DataAxesGrid.YTitleBold = 0
extractBlock3Display.DataAxesGrid.YTitleItalic = 0
extractBlock3Display.DataAxesGrid.YTitleFontSize = 12
extractBlock3Display.DataAxesGrid.YTitleShadow = 0
extractBlock3Display.DataAxesGrid.YTitleOpacity = 1.0
extractBlock3Display.DataAxesGrid.ZTitleFontFamily = 'Arial'
extractBlock3Display.DataAxesGrid.ZTitleFontFile = ''
extractBlock3Display.DataAxesGrid.ZTitleBold = 0
extractBlock3Display.DataAxesGrid.ZTitleItalic = 0
extractBlock3Display.DataAxesGrid.ZTitleFontSize = 12
extractBlock3Display.DataAxesGrid.ZTitleShadow = 0
extractBlock3Display.DataAxesGrid.ZTitleOpacity = 1.0
extractBlock3Display.DataAxesGrid.FacesToRender = 63
extractBlock3Display.DataAxesGrid.CullBackface = 0
extractBlock3Display.DataAxesGrid.CullFrontface = 1
extractBlock3Display.DataAxesGrid.ShowGrid = 0
extractBlock3Display.DataAxesGrid.ShowEdges = 1
extractBlock3Display.DataAxesGrid.ShowTicks = 1
extractBlock3Display.DataAxesGrid.LabelUniqueEdgesOnly = 1
extractBlock3Display.DataAxesGrid.AxesToLabel = 63
extractBlock3Display.DataAxesGrid.XLabelFontFamily = 'Arial'
extractBlock3Display.DataAxesGrid.XLabelFontFile = ''
extractBlock3Display.DataAxesGrid.XLabelBold = 0
extractBlock3Display.DataAxesGrid.XLabelItalic = 0
extractBlock3Display.DataAxesGrid.XLabelFontSize = 12
extractBlock3Display.DataAxesGrid.XLabelShadow = 0
extractBlock3Display.DataAxesGrid.XLabelOpacity = 1.0
extractBlock3Display.DataAxesGrid.YLabelFontFamily = 'Arial'
extractBlock3Display.DataAxesGrid.YLabelFontFile = ''
extractBlock3Display.DataAxesGrid.YLabelBold = 0
extractBlock3Display.DataAxesGrid.YLabelItalic = 0
extractBlock3Display.DataAxesGrid.YLabelFontSize = 12
extractBlock3Display.DataAxesGrid.YLabelShadow = 0
extractBlock3Display.DataAxesGrid.YLabelOpacity = 1.0
extractBlock3Display.DataAxesGrid.ZLabelFontFamily = 'Arial'
extractBlock3Display.DataAxesGrid.ZLabelFontFile = ''
extractBlock3Display.DataAxesGrid.ZLabelBold = 0
extractBlock3Display.DataAxesGrid.ZLabelItalic = 0
extractBlock3Display.DataAxesGrid.ZLabelFontSize = 12
extractBlock3Display.DataAxesGrid.ZLabelShadow = 0
extractBlock3Display.DataAxesGrid.ZLabelOpacity = 1.0
extractBlock3Display.DataAxesGrid.XAxisNotation = 'Mixed'
extractBlock3Display.DataAxesGrid.XAxisPrecision = 2
extractBlock3Display.DataAxesGrid.XAxisUseCustomLabels = 0
extractBlock3Display.DataAxesGrid.XAxisLabels = []
extractBlock3Display.DataAxesGrid.YAxisNotation = 'Mixed'
extractBlock3Display.DataAxesGrid.YAxisPrecision = 2
extractBlock3Display.DataAxesGrid.YAxisUseCustomLabels = 0
extractBlock3Display.DataAxesGrid.YAxisLabels = []
extractBlock3Display.DataAxesGrid.ZAxisNotation = 'Mixed'
extractBlock3Display.DataAxesGrid.ZAxisPrecision = 2
extractBlock3Display.DataAxesGrid.ZAxisUseCustomLabels = 0
extractBlock3Display.DataAxesGrid.ZAxisLabels = []
extractBlock3Display.DataAxesGrid.UseCustomBounds = 0
extractBlock3Display.DataAxesGrid.CustomBounds = [0.0, 1.0, 0.0, 1.0, 0.0, 1.0]

# init the 'PolarAxesRepresentation' selected for 'PolarAxes'
extractBlock3Display.PolarAxes.Visibility = 0
extractBlock3Display.PolarAxes.Translation = [0.0, 0.0, 0.0]
extractBlock3Display.PolarAxes.Scale = [1.0, 1.0, 1.0]
extractBlock3Display.PolarAxes.Orientation = [0.0, 0.0, 0.0]
extractBlock3Display.PolarAxes.EnableCustomBounds = [0, 0, 0]
extractBlock3Display.PolarAxes.CustomBounds = [0.0, 1.0, 0.0, 1.0, 0.0, 1.0]
extractBlock3Display.PolarAxes.EnableCustomRange = 0
extractBlock3Display.PolarAxes.CustomRange = [0.0, 1.0]
extractBlock3Display.PolarAxes.PolarAxisVisibility = 1
extractBlock3Display.PolarAxes.RadialAxesVisibility = 1
extractBlock3Display.PolarAxes.DrawRadialGridlines = 1
extractBlock3Display.PolarAxes.PolarArcsVisibility = 1
extractBlock3Display.PolarAxes.DrawPolarArcsGridlines = 1
extractBlock3Display.PolarAxes.NumberOfRadialAxes = 0
extractBlock3Display.PolarAxes.AutoSubdividePolarAxis = 1
extractBlock3Display.PolarAxes.NumberOfPolarAxis = 0
extractBlock3Display.PolarAxes.MinimumRadius = 0.0
extractBlock3Display.PolarAxes.MinimumAngle = 0.0
extractBlock3Display.PolarAxes.MaximumAngle = 90.0
extractBlock3Display.PolarAxes.RadialAxesOriginToPolarAxis = 1
extractBlock3Display.PolarAxes.Ratio = 1.0
extractBlock3Display.PolarAxes.PolarAxisColor = [1.0, 1.0, 1.0]
extractBlock3Display.PolarAxes.PolarArcsColor = [1.0, 1.0, 1.0]
extractBlock3Display.PolarAxes.LastRadialAxisColor = [1.0, 1.0, 1.0]
extractBlock3Display.PolarAxes.SecondaryPolarArcsColor = [1.0, 1.0, 1.0]
extractBlock3Display.PolarAxes.SecondaryRadialAxesColor = [1.0, 1.0, 1.0]
extractBlock3Display.PolarAxes.PolarAxisTitleVisibility = 1
extractBlock3Display.PolarAxes.PolarAxisTitle = 'Radial Distance'
extractBlock3Display.PolarAxes.PolarAxisTitleLocation = 'Bottom'
extractBlock3Display.PolarAxes.PolarLabelVisibility = 1
extractBlock3Display.PolarAxes.PolarLabelFormat = '%-#6.3g'
extractBlock3Display.PolarAxes.PolarLabelExponentLocation = 'Labels'
extractBlock3Display.PolarAxes.RadialLabelVisibility = 1
extractBlock3Display.PolarAxes.RadialLabelFormat = '%-#3.1f'
extractBlock3Display.PolarAxes.RadialLabelLocation = 'Bottom'
extractBlock3Display.PolarAxes.RadialUnitsVisibility = 1
extractBlock3Display.PolarAxes.ScreenSize = 10.0
extractBlock3Display.PolarAxes.PolarAxisTitleOpacity = 1.0
extractBlock3Display.PolarAxes.PolarAxisTitleFontFamily = 'Arial'
extractBlock3Display.PolarAxes.PolarAxisTitleFontFile = ''
extractBlock3Display.PolarAxes.PolarAxisTitleBold = 0
extractBlock3Display.PolarAxes.PolarAxisTitleItalic = 0
extractBlock3Display.PolarAxes.PolarAxisTitleShadow = 0
extractBlock3Display.PolarAxes.PolarAxisTitleFontSize = 12
extractBlock3Display.PolarAxes.PolarAxisLabelOpacity = 1.0
extractBlock3Display.PolarAxes.PolarAxisLabelFontFamily = 'Arial'
extractBlock3Display.PolarAxes.PolarAxisLabelFontFile = ''
extractBlock3Display.PolarAxes.PolarAxisLabelBold = 0
extractBlock3Display.PolarAxes.PolarAxisLabelItalic = 0
extractBlock3Display.PolarAxes.PolarAxisLabelShadow = 0
extractBlock3Display.PolarAxes.PolarAxisLabelFontSize = 12
extractBlock3Display.PolarAxes.LastRadialAxisTextOpacity = 1.0
extractBlock3Display.PolarAxes.LastRadialAxisTextFontFamily = 'Arial'
extractBlock3Display.PolarAxes.LastRadialAxisTextFontFile = ''
extractBlock3Display.PolarAxes.LastRadialAxisTextBold = 0
extractBlock3Display.PolarAxes.LastRadialAxisTextItalic = 0
extractBlock3Display.PolarAxes.LastRadialAxisTextShadow = 0
extractBlock3Display.PolarAxes.LastRadialAxisTextFontSize = 12
extractBlock3Display.PolarAxes.SecondaryRadialAxesTextOpacity = 1.0
extractBlock3Display.PolarAxes.SecondaryRadialAxesTextFontFamily = 'Arial'
extractBlock3Display.PolarAxes.SecondaryRadialAxesTextFontFile = ''
extractBlock3Display.PolarAxes.SecondaryRadialAxesTextBold = 0
extractBlock3Display.PolarAxes.SecondaryRadialAxesTextItalic = 0
extractBlock3Display.PolarAxes.SecondaryRadialAxesTextShadow = 0
extractBlock3Display.PolarAxes.SecondaryRadialAxesTextFontSize = 12
extractBlock3Display.PolarAxes.EnableDistanceLOD = 1
extractBlock3Display.PolarAxes.DistanceLODThreshold = 0.7
extractBlock3Display.PolarAxes.EnableViewAngleLOD = 1
extractBlock3Display.PolarAxes.ViewAngleLODThreshold = 0.7
extractBlock3Display.PolarAxes.SmallestVisiblePolarAngle = 0.5
extractBlock3Display.PolarAxes.PolarTicksVisibility = 1
extractBlock3Display.PolarAxes.ArcTicksOriginToPolarAxis = 1
extractBlock3Display.PolarAxes.TickLocation = 'Both'
extractBlock3Display.PolarAxes.AxisTickVisibility = 1
extractBlock3Display.PolarAxes.AxisMinorTickVisibility = 0
extractBlock3Display.PolarAxes.ArcTickVisibility = 1
extractBlock3Display.PolarAxes.ArcMinorTickVisibility = 0
extractBlock3Display.PolarAxes.DeltaAngleMajor = 10.0
extractBlock3Display.PolarAxes.DeltaAngleMinor = 5.0
extractBlock3Display.PolarAxes.PolarAxisMajorTickSize = 0.0
extractBlock3Display.PolarAxes.PolarAxisTickRatioSize = 0.3
extractBlock3Display.PolarAxes.PolarAxisMajorTickThickness = 1.0
extractBlock3Display.PolarAxes.PolarAxisTickRatioThickness = 0.5
extractBlock3Display.PolarAxes.LastRadialAxisMajorTickSize = 0.0
extractBlock3Display.PolarAxes.LastRadialAxisTickRatioSize = 0.3
extractBlock3Display.PolarAxes.LastRadialAxisMajorTickThickness = 1.0
extractBlock3Display.PolarAxes.LastRadialAxisTickRatioThickness = 0.5
extractBlock3Display.PolarAxes.ArcMajorTickSize = 0.0
extractBlock3Display.PolarAxes.ArcTickRatioSize = 0.3
extractBlock3Display.PolarAxes.ArcMajorTickThickness = 1.0
extractBlock3Display.PolarAxes.ArcTickRatioThickness = 0.5
extractBlock3Display.PolarAxes.Use2DMode = 0
extractBlock3Display.PolarAxes.UseLogAxis = 0

# hide data in view
Hide(bOUNDARY_GROUPScase, renderView1)

# update the view to ensure updated data information
renderView1.Update()

# change solid color
extractBlock3Display.AmbientColor = [0.0, 0.6666666666666666, 1.0]
extractBlock3Display.DiffuseColor = [0.0, 0.6666666666666666, 1.0]

# change representation type
extractBlock3Display.SetRepresentationType('Surface With Edges')

# set active source
SetActiveSource(extractBlock2)

# change representation type
extractBlock2Display.SetRepresentationType('Surface With Edges')

# set active source
SetActiveSource(extractBlock1)

# change representation type
extractBlock1Display.SetRepresentationType('Surface With Edges')

# reset view to fit data
renderView1.ResetCamera()

# reset view to fit data
renderView1.ResetCamera()

# reset view to fit data
renderView1.ResetCamera()

# reset view to fit data
renderView1.ResetCamera()

#================================================================
# addendum: following script captures some of the application
# state to faithfully reproduce the visualization during playback
#================================================================

# get layout
layout1 = GetLayout()

#--------------------------------
# saving layout sizes for layouts

# layout/tab size in pixels
layout1.SetSize(1312, 811)

#-----------------------------------
# saving camera placements for views

# current camera placement for renderView1
renderView1.CameraPosition = [-2.916259765625, 0.187744140625, 996.0445410608995]
renderView1.CameraFocalPoint = [-2.916259765625, 0.187744140625, 20.17544230632484]
renderView1.CameraParallelScale = 4407.256748523944

#--------------------------------------------
# uncomment the following to render all views
RenderAllViews()
# alternatively, if you want to write images, you can use SaveScreenshot(...).
SaveScreenshot("/home/wind/Bureau/testpv.png", renderView1)