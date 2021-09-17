#!/usr/bin/bash
salome="/home/wind/Téléchargements/SALOME-9.6.0-UB20.04-SRC/salome"
code_saturne="/home/wind/code_saturne/7.0.0/bin/code_saturne"

#echo "Do you want to remove the RUN_ATMO_STUDY folder(y/n) ?"
#read answer_RUN
#if [ "$answer_RUN" != "${answer_RUN#[Yy]}"] ;then
# rm -rf RUN_ATMO_STUDY
# echo "The folder RUN_ATMO_STUDY folder has been removed"
#else
#  now=$(date +"%m_%d_%Y_%M_%S")
#  new_RUN_ATMO_STUDY="RUN_ATMO_STUDY_$now"
#  mv RUN_ATMO_STUDY $new_RUN_ATMO_STUDY
# echo "The folder RUN_ATMO_STUDY has not been renamed"
#fi

cd ATMO_STUDY/lib || exit
cd extract || exit
python3 extract.py
cd ../create || exit
$salome shp_to_geometry.py
cd ../convert || exit
python3 tetra_to_hexa.py
$salome mesh_to_med.py
cd ../../
$code_saturne studymanager -f study_manager_config.xml -r
echo "Do you wish to clean working directories (y/n) "
read answer1
if [ "$answer1" != "${answer1#[Yy]}" ] ;then
 echo "Cleaning working directories"
 cd lib
 python3 clean.py
else
 echo "Working directories did not get cleaned"
fi

