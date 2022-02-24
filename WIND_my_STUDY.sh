#!/usr/bin/bash
salome="/home/wind/SALOME/SALOME-9.6.0-DB10-SRC/salome"
code_saturne="/home/wind/Code_Saturne/7.0.2-catalyst/bin/code_saturne"

NEWLINE=$'\n'
equal_line="========================"
dash_line="-----"
echo "$equal_line WIND_my_STUDY $equal_line ${NEWLINE}"

cd ATMO_STUDY/lib || exit
echo "> $dash_line Extraction of the geometry $dash_line"
cd extract || exit
python3 extract.py
echo "> $dash_line End of extraction $dash_line ${NEWLINE}"

echo "> $dash_line Reconstruction of the geometry and meshing $dash_line"
cd ../create || exit
$salome shp_to_geometry.py
echo "> $dash_line End of reconstruction $dash_line ${NEWLINE}"

echo "> $dash_line Conversion of tetrahedral mesh into hexaedral mesh $dash_line"
cd ../convert || exit
python3 tetra_to_hexa.py
echo "> $dash_line End of conversion of tetrahedral mesh into hexaedral mesh $dash_line ${NEWLINE}"


echo "> $dash_line Conversion of GMF format into MED format $dash_line"
$salome mesh_to_med.py
echo "> $dash_line End of conversion of GMF format into MED format $dash_line ${NEWLINE}"

echo "> $dash_line Preparing computations $dash_line"
cd ../prepare || exit
python3 prepare.py
echo "> $dash_line End of preparations $dash_line ${NEWLINE}"

echo "> $dash_line Simulation of atmospheric flows $dash_line"
cd ../../ || exit
ls
$code_saturne studymanager -f study_manager_config.xml -r
echo "> $dash_line End of simulations $dash_line ${NEWLINE} ${NEWLINE}"

echo "> $dash_line Post processing operations $dash_line"
cd lib/display
python3 display.py

cd ../../../ || exit

mkdir -p ./RUN_ATMO_STUDY/ATMO_STUDY/POST/monitoring
find ./RUN_ATMO_STUDY/ATMO_STUDY/CASE_RUN/RESU -type d -name "monitoring" | while read src
do
   dest=$(dirname "$src" | sed 's:.*/::')
   dest="${dest}_$(basename "$src")"
   log=$(basename "$dest")
   echo $log
   cp -r "$src"  "./RUN_ATMO_STUDY/ATMO_STUDY/POST/monitoring/$dest"
done

echo "Do you want to save results ? (y/n) "
read -t 10 answer_results
if [ "$answer_results" != "${answer_results#[Yy]}" ] || [ "$answer_results" = "" ];then
 now=$(date +"%m_%d_%Y_%H_%M_%S")
 new_RUN_ATMO_STUDY="RUN_ATMO_STUDY_$now"
 rm -rf RUN_ATMO_STUDY/MESH/BDTOPO/
 mv RUN_ATMO_STUDY $new_RUN_ATMO_STUDY
 echo "Results folder has been renamed ${NEWLINE}"
else
  rm -rf RUN_ATMO_STUDY
  echo "Results deleted ${NEWLINE}"
fi
cd ATMO_STUDY/lib || exit
echo "Do you wish to clean working directories ? (y/n) "
read answer_clean
if [ "$answer_clean" != "${answer_clean#[Yy]}" ] ;then
 echo "Working directories cleaned ${NEWLINE}"
 python3 clean.py
else
 echo "Working directories did not get cleaned ${NEWLINE}"
fi

echo "$equal_line WIND_my_STUDY $equal_line ${NEWLINE}"
