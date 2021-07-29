#!/usr/bin/env python3
# -*- coding: utf-8 -*-

import os, sys
import argparse
import json  # pour convertir des str en dict
import subprocess

# RB modules import
meteo_path = "/home/wind/Ruben/profil_meteo/"
sys.path.append(meteo_path)
# import trace_meteo
from Pre_Proc import prosat


def process_cmd_line():
    """Processes the passed command line arguments."""
    parser = argparse.ArgumentParser(prog='python prepro.py',
                                     usage="%(prog)s  [options]")
    # prog - the name of the program
    # usage -  The string describing the program usage

    parser.add_argument("-c", "--case", dest="case", type=str,
                        help="Directory of the current case")

    parser.add_argument("-p", "--param", dest="param", type=str,
                        help="Name of the file of parameters (usually 'setup.xml'")

    # Mesh

    parser.add_argument("-mi", "--mesh-input", dest="meshInput", type=str,
                        help="Add mesh_input path name in xml file; If args['meshInput'] = '' : mesh_input=None, i.e. activates 'import mesh'. Else, activate 'mesh input' and the run_type 'mesh preprocess")

    parser.add_argument("-msom", "--mesh-save-on-modify", dest="meshSaveOnModify", type=str,
                        choices=['on', 'off'],
                        help="Activate option 'save mesh if modified by preprocessing'")  # ne fonctionne pas

    parser.add_argument("-rt", "--run-type", dest="runType", type=str,
                        choices=['none', 'mesh preprocess', 'mesh quality', 'standard'],
                        help="Choice of the run type. 'none' for 'mesh import only'")

    parser.add_argument("-m", "--mesh", dest="mesh", type=str,
                        help="Name of the new mesh (must be places in name_study/MESH folder")

    parser.add_argument("-tm", "--turbulence-model", dest="turbulenceModel", type=str,
                        choices=['off',
                                 'mixing_length',
                                 'k-epsilon',
                                 'k-epsilon-PL',
                                 'Rij-epsilon',
                                 'Rij-SSG',
                                 'Rij-EBRSM',
                                 'v2f-BL-v2/k',
                                 'k-omega-SST',
                                 'Spalart-Allmaras',
                                 'LES_Smagorinsky',
                                 'LES_dynamique',
                                 'LES_WALE'],
                        help="Choose the turbulence model")

    # Time settings

    parser.add_argument("-tp", "--time-passing", dest="timePassing", type=int,
                        choices=[0, 1, 2, -1],
                        help="New time step option : -1 = steady, 0 = Constant, 1 = Time varying (adaptative), "
                             "2 = Space and time varying")

    parser.add_argument("-vpa", "--velocity-pressure-algorithm", dest="velocityPressureAlgorithm", type=str,
                        choices=['simple', 'simplec', 'piso'],
                        help="Choice of the Velocity-Pressure algorithm")

    parser.add_argument("-ts", "--time-step", dest="timeStep", type=float,
                        help="New reference time step")

    parser.add_argument("-MC", "--max-Courant", dest="maxCourant", type=float,
                        help="New maximal Courant number (named Maximal CFL number in the GUI)")

    parser.add_argument("-MF", "--max-Fourier", dest="maxFourier", type=float,
                        help="New maximal Fourier number")

    parser.add_argument("-tsmf", "--time-step-min-factor", dest="timeStepMinFactor", type=float,
                        help="New time step minimal factor")

    parser.add_argument("-tsMf", "--time-step-max-factor", dest="timeStepMaxFactor", type=float,
                        help="New time step maximal factor")

    parser.add_argument("-tsv", "--time-step-variation", dest="timeStepVariation", type=float,
                        help="New time step maximal variation")

    parser.add_argument("-tts", "--thermal-time-step", dest="thermalTimeStep", type=str,
                        help="Activate the option 'Limitation by local thermal time step'")

    parser.add_argument("-n", "--iter-num", dest="iterationsNumber", type=int,
                        help="New iteration number (for 'Stopping criterion > Number of time steps')")

    # Time settings > Start/Restart
    # A bien tester

    parser.add_argument("-rp", "--restart-path", dest="restartPath", type=str,
                        help="Restart path if applicable, use '*' for automatic mode")

    parser.add_argument("-rmp", "--restart-mesh-path", dest="restartMeshPath", type=str,
                        help="   Set restart mesh path if applicable")

    parser.add_argument("-ff", "--frozen-field", dest="frozenField", type=str,
                        help="activate 'Calculation on frozen velocity and pressure fields'")

    parser.add_argument("-rr", "--restart-rescue", dest="restartRescue", type=int,
                        help="activate 'frequency of restart checkpoints'")

    parser.add_argument("-rwas", "--restart-with-auxiliary-satus", dest="restartWithAuxiliaryStatus", type=str,
                        help="Input status of reading auxiliary restart file for advanced options.")

    # Numerical parameters

    parser.add_argument("-gr", "--gradient-reconstruction", dest="gradientReconstruction", type=int,
                        choices=[0, 1, 2, 3, 4, 5, 6],
                        help="Choice of the gradient calculation method 0 : Green-Gauss with iterative handling of "
                             "non-orthogonalities 1 : Least squares method over neighboring cells 2 : Least squares "
                             "method over exended cell neighborhood 3 : Least squares method over partial extended cell "
                             "neighborhood 4 : Green-Gauss with least squares gradient face values 5 : Green-Gauss with "
                             "extended neighborhood least squares gradient face values 6 : Green-Gauss with partial "
                             "extended neighborhoodleast squares gradient face values")

    parser.add_argument("-vpc", "--velocity-pressure-coupling", dest="velocityPressureCoupling", type=str,
                        choices=['on', 'off'],
                        help="Activate 'Pseudo-coupled velocity-pressure solver'")

    parser.add_argument("-tg", "--transposed-gradient", dest="transposedGradient", type=str,
                        choices=['on', 'off'],
                        help="Activate 'Handling of transposed gradient and divergence source terms in momentum "
                             "equation'")

    parser.add_argument("-wpe", "--wall-pressure-extrapolation", dest="wallPressureExtrapolation", type=str,
                        choices=['neumann', 'extrapolation'],
                        help="Choice of the type of 'Extrapolation of pressure gradient on domain boundary'")

    parser.add_argument("-pr", "--pressure-relaxation", dest="pressureRelaxation", type=float,
                        help="Value of 'relaxation of pressure increase'")

    # Numerical parameters > Equation parameters > Solvers
    # pour certains entrée sous forme de string convertie en dict

    parser.add_argument("-sc", "--solver-choice", dest="solverChoice", type=str,
                        help="Choice of the solvers : 'multigrid','multigrid_k_cycle','conjugate_gradient',"
                             "'flexible_conjugate_gradient', 'inexact_conjugate_gradient', 'jacobi','bi_cgstab', "
                             "'!bi_cgstab2', 'gmres', 'automatic','gauss_seidel', 'symmetric_gauss_seidel', 'PCR3'")

    parser.add_argument("-pc", "--preconditioning-choice", dest="preconditioningChoice", type=str,
                        help="Preconditionning choice : 'multigrid', 'multigrid_k_cycle','none', 'jacobi','polynomial', "
                             "'automatic'")

    parser.add_argument("-sp", "--solver-precision", dest="solverPrecision",
                        help="Choice of the solvers precision")

    # Numerical parameters > Equation parameters > Solvers
    # pour certains entrée sous forme de string convertie en dict

    parser.add_argument("-s", "--scheme", dest="scheme", type=str,
                        help="Choice of the schemes")

    parser.add_argument("-bf", "--blending-factor", dest="blendingFactor", type=str,
                        help="Value of Blending Factors")

    parser.add_argument("-st", "--slope-test", dest="slopeTest", type=str,
                        help="Activate 'Slope Test'")

    parser.add_argument("-fr", "--flux-reconstruction", dest="fluxReconstruction", type=str,
                        help="Activate flux reconstruction")

    parser.add_argument("-rhsr", "--rhs-reconstruction", dest="rhsReconstruction", type=str,
                        help="Value of 'RHS Sweep Reconstruction'")  # bon type ? choix ?

    # Arguments de meteo.py

    parser.add_argument("-l", "--Lmo", dest="lmo", type=float,
                        help="Monin-Obukhov length scale")

    parser.add_argument("-z", "--z0", dest="z0", type=float,
                        help="Rugosity length scale")

    parser.add_argument("-t", "--teta", dest="teta", type=float,
                        help="Angle of the horizontal wind")

    parser.add_argument("-k", "--zref", dest="zref", type=float,
                        help="Z reference")

    parser.add_argument("-v", "--uref", dest="uref", type=float,
                        help="Velocity at ref")

    parser.add_argument("-T", "--T0", dest="T0", type=float,
                        help="Temperature scale")

    args, unknown = parser.parse_known_args()

    return args


def main(args):
    # Import des packages Code_Saturne
    from cs_package import package
    from model.XMLengine import Case
    from model.XMLinitialize import XMLinit
    from model.SolutionDomainModel import SolutionDomainModel
    from model.TimeStepModel import TimeStepModel
    from model.NumericalParamEquationModel import NumericalParamEquationModel
    from model.NumericalParamGlobalModel import NumericalParamGlobalModel
    from model.StartRestartModel import StartRestartModel
    from model.TurbulenceModel import TurbulenceModel

    fp = os.path.join(args['case'], "DATA", args['param'])  # fp pour file pointer
    if os.path.isfile(fp):
        try:
            case = Case(package=package(), file_name=fp)
        except:
            print("Parameters file reading error.\n")
            print("This file is not in accordance with XML specifications.")
            sys.exit(1)
    case['xmlfile'] = fp
    case.xmlCleanAllBlank(case.xmlRootNode())
    XMLinit(case).initialize()

    if args['iterationsNumber']:
        t = TimeStepModel(case)
        t.setStopCriterion('iterations', args['iterationsNumber'])

    if args['meshInput']:
        t = SolutionDomainModel(case)
        t.setMeshInput(args['meshInput'])

    if args['meshSaveOnModify']:
        t = SolutionDomainModel(case)
        t.setMeshSaveOnModify(args['meshSaveOnModify'])

    if args['runType']:
        t = SolutionDomainModel(case)
        t.setRunType(args['runType'])

    if args['mesh']:
        s = SolutionDomainModel(case)
        l = s.getMeshList()
        s.delMesh(l[0])
        s.addMesh((args['mesh'], None))

    if args['turbulenceModel']:
        t = TurbulenceModel(case)
        t.setTurbulenceModel(args['turbulenceModel'])

    if args['timePassing']:
        t = TimeStepModel(case)
        t.setTimePassing(args['timePassing'])

    if args['velocityPressureAlgorithm']:
        t = TimeStepModel(case)
        t.setVelocityPressureAlgorithm(args['velocityPressureAlgorithm'])

    if args['timeStep']:
        t = TimeStepModel(case)
        t.setTimeStep(args['timeStep'])

    if args['maxCourant']:
        t = TimeStepModel(case)
        t.setMaxCourant(args['maxCourant'])

    if args['maxFourier']:
        t = TimeStepModel(case)
        t.setMaxFourier(args['maxFourier'])

    if args['timeStepMinFactor']:
        t = TimeStepModel(case)
        t.setTimeStepMinFactor(args['timeStepMinFactor'])

    if args['timeStepMaxFactor']:
        t = TimeStepModel(case)
        t.setTimeStepMaxFactor(args['timeStepMaxFactor'])

    if args['timeStepVariation']:
        t = TimeStepModel(case)
        t.setTimeStepVariation(args['timeStepVariation'])

    if args['thermalTimeStep']:
        t = TimeStepModel(case)
        t.setThermalTimeStep(args['thermalTimeStep'])

    if args['restartPath']:
        t = StartRestartModel(case)
        t.setRestartPath(args['restartPath'])

    if args['restartMeshPath']:
        t = StartRestartModel(case)
        t.setRestartMeshPath(args['restartMeshPath'])

    if args['frozenField']:
        t = StartRestartModel(case)
        t.setFrozenField(args['frozenField'])

    if args['restartWithAuxiliaryStatus']:
        t = StartRestartModel(case)
        t.setRestartWithAuxiliaryStatus(args['restartWithAuxiliaryStatus'])

    if args['restartRescue']:
        t = StartRestartModel(case)
        t.setRestartRescue(args['restartRescue'])

    if args['gradientReconstruction']:
        t = NumericalParamGlobalModel(case)
        t.setGradientReconstruction(args['gradientReconstruction'])

    if args['velocityPressureCoupling']:
        t = NumericalParamGlobalModel(case)
        t.setVelocityPressureCoupling(args['velocityPressureCoupling'])

    if args['transposedGradient']:
        t = NumericalParamGlobalModel(case)
        t.setTransposedGradient(args['transposedGradient'])

    if args['wallPressureExtrapolation']:
        t = NumericalParamGlobalModel(case)
        t.setWallPressureExtrapolation(args['wallPressureExtrapolation'])

    if args['pressureRelaxation']:
        t = NumericalParamGlobalModel(case)
        t.setPressureRelaxation(args['pressureRelaxation'])

    if args['solverChoice']:
        string = args['solverChoice'].replace('!', '\"')
        dico = json.loads(string)
        t = NumericalParamEquationModel(case)
        for key in dico.keys():
            t.setSolverChoice(key, dico[key])

    if args['preconditioningChoice']:
        string = args['preconditioningChoice'].replace('!', '\"')
        dico = json.loads(string)
        t = NumericalParamEquationModel(case)
        for key in dico.keys():
            t.setPreconditioningChoice(key, dico[key])

    if args['solverPrecision']:
        string = args['solverPrecision'].replace('!', '\"')
        dico = json.loads(string)
        t = NumericalParamEquationModel(case)
        for key in dico.keys():
            t.setSolverPrecision(key, dico[key])

    if args['scheme']:
        string = args['scheme'].replace('!', '\"')
        dico = json.loads(string)
        t = NumericalParamEquationModel(case)
        for key in dico.keys():
            t.setScheme(key, dico[key])

    if args['blendingFactor']:
        string = args['blendingFactor'].replace('!', '\"')
        dico = json.loads(string)
        t = NumericalParamEquationModel(case)
        for key in dico.keys():
            t.setBlendingFactor(key, dico[key])

    if args['slopeTest']:
        string = args['slopeTest'].replace('!', '\"')
        dico = json.loads(string)
        t = NumericalParamEquationModel(case)
        for key in dico.keys():
            t.setSlopeTest(key, dico[key])

    if args['fluxReconstruction']:
        string = args['fluxReconstruction'].replace('!', '\"')
        dico = json.loads(string)
        t = NumericalParamEquationModel(case)
        for key in dico.keys():
            t.setFluxReconstruction(key, dico[key])

    if args['rhsReconstruction']:
        string = args['rhsReconstruction'].replace('!', '\"')
        dico = json.loads(string)
        t = NumericalParamEquationModel(case)
        for key in dico.keys():
            t.setRhsReconstruction(key, dico[key])

    if args['runType'] == 'standard':  # si on est en quality on n'utilise pas ces arguments. SI on met pas ce if,
        # quand on se met en quality on est obligé de lui fournir les arguments meteo
        # Ecriture du fichier meteo
        # Save current working directory
        curr_path = os.getcwd()
        # Go to DATA directory of the case
        fp = os.path.join(args['case'], "DATA")
        os.chdir(fp)
        # Create meteo file and plot profiles in a file
        if abs(args['lmo']) < 1e-16:
            args['lmo'] = 1e+10
        else:
            args['lmo'] = 1. / options.lmo
        subprocess.call(str.split(
            meteo_path + "Pre_Proc/prosat/meteo_saturne.py --Lmo " + str(args['lmo']) + " --z0 " + str(
                args['z0']) + " --uref " + str(args['uref']) + " --zref " + str(args['zref']) + " --T0 " + str(
                args['T0']) + " --teta " + str(args['teta']) + " --corr False --typeprofil MO2 --write meteo"),
            env={"PYTHONPATH": meteo_path})

        # subprocess.call(str.split(meteo_path+"trace_meteo.py meteo"))
        # Back to original working directory
        os.chdir(curr_path)

    case.xmlSaveDocument()


if __name__ == '__main__':
    options = vars(process_cmd_line())
    main(args=options)
