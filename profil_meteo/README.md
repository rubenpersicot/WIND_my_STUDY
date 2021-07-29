Ce répertoire est un paquetage (package) python.

Exemple de commande :
> Pre_Proc/prosat/meteo_saturne.py --Lmo 50 --z0 0.07 --teta 120 --ustar0 0.5 --T0 28. --corr False --typeprofil MO2

Pour une description des fonctions mises a disposition :
voir le rapport joint dans ce même répertoire (`6125-3020-2017-02890-FR-1.pdf`)

Certains fichiers de la version précédente du préprocesseur ont été modifiés:

 - `./Pre_Proc/utispe/psonic.py` remplace `/data/projets/projets.001/saturnem.006/MSUTIL/trait_data_brut/psonic.py`
 - `./Pre_Proc/utigen/util.py` remplace `/data/projets/projets.001/saturnem.006/MSUTIL/PyLib_EG/util.py`
 - `./Pre_Proc/utigen/windrose.py` remplace `/data/projets/projets.001/saturnem.006/MSUTIL/PyLib_EG/windrose.py`
 - `./Pre_Proc/utigen/statc.py` remplace `/data/projets/projets.001/saturnem.006/MSUTIL/PyLib_EG/statc.py`
 - `./Pre_Proc/utigen/meteo.py` remplace `/data/projets/projets.001/saturnem.006/MSUTIL/PyLib_EG/meteo.py /data/projets/projets.001/saturnem.006/MSUTIL/creer_prof_saturne/meteo.py`
 - `./Pre_Proc/prosat/meteo_saturne.py` remplace `/data/projets/projets.001/saturnem.006/MSUTIL/creer_prof_saturne/meteo_saturne.py`
 - `./Pre_Proc/utispe/psodar_sfas.py` remplace `/data/projets/projets.001/saturnem.006/MSUTIL/trait_data_brut/psodar_sfas.py`
 - `./Pre_Proc/utispe/ignutil.py` remplace `/data/projets/projets.001/saturnem.006/MSUTIL/PyLib_EG/ignutil.py`
 - `./Pre_Proc/prosat/VDI.py` remplace `/data/projets/projets.001/saturnem.006/MSUTIL/creer_prof_saturne/VDI.py`
 - `./Pre_Proc/utispe/psodar.py` remplace `/data/projets/projets.001/saturnem.006/MSUTIL/trait_data_brut/psodar.py`
 - `./Pre_Proc/utispe/pwls.py` remplace `/data/projets/projets.001/saturnem.006/MSUTIL/trait_data_brut/pwls.py`

Les modifs vont de la simple cosmétique (remplacement de fin de ligne 'dos' par fin de ligne 'unix',
suppression des accents dans les commentaires qui ne s'affichent pas correctement dans l'interpréteur python)
a l'ajout de nouvelles fonctionalités comme pour `meteo_saturne.py`.
