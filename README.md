![alt text](https://www.windmyroof.com/wp-content/uploads/2018/06/logo_WMR_couleurs_complet.png)

# WIND_my_STUDY

WIND my STUDY is a software developed by [WIND my ROOF](https://www.windmyroof.com/) for its own usage.
It is used to automate atmospheric studies. 


## Repository architecture 

- ATMO_STUDY: This is the main library of the software.
It mainly contains libraries meant to launch a complete atmospheric simulation.

- MESHGEMS: This folder contains the MeshGem suite. It is used in the automation process
to convert a tetraedric mesh into a hexaedric mesh.

- profil_meteo: This folder mainly contains Python modules from EDF. They are used to model 
the input wind in atmospheric simulations.

- references: This folder contains articles highlighting the best practice guidelines to follow when conducting atmospheric studies. 

- RUN_ATMO_STUDY: This folder contains the results of every computation launched in the 
ATMO_STUDY folder.

## Installation
### 1. Softwares

- [code_saturne](https://www.code-saturne.org/cms/)
```bash
sudo apt-get install code-saturne-data
```

- [Paraview](https://www.paraview.org/download/)
```bash
sudo apt-get install -y paraview
```

- [qgis](https://www.qgis.org/fr/site/forusers/alldownloads.html)
```bash
sudo apt install gnupg software-properties-common

wget -qO - https://qgis.org/downloads/qgis-2021.gpg.key | sudo gpg --no-default-keyring --keyring gnupg-ring:/etc/apt/trusted.gpg.d/qgis-archive.gpg --import
sudo chmod a+r /etc/apt/trusted.gpg.d/qgis-archive.gpg

sudo add-apt-repository "deb https://qgis.org/ubuntu $(lsb_release -c -s) main"

sudo apt install qgis qgis-plugin-grass
```


- [salome](https://www.salome-platform.org/downloads/current-version)

### 2. Python packages

[geopandas](https://geopandas.org/)
```bash
sudo apt-get install python3-geopandas
```

[pathlib](https://ubuntu.pkgs.org/20.04/ubuntu-universe-amd64/python-pathlib2_2.3.5-1ubuntu1_all.deb.html)
```bash
sudo apt-get install -y python-pathlib
```

[shapely](https://ubuntu.pkgs.org/20.04/ubuntu-universe-amd64/python3-shapely_1.7.0-1build1_amd64.deb.html)
```bash
sudo apt-get install python3-shapely
```

### 3. Aliases
Open bashrc 
```bash
gedit ~/.bashrc
```
Copy and paste the following text at the end of the file
```bash
alias salome="/home/wind/Téléchargements/SALOME-9.6.0-UB20.04-SRC/salome"
alias code_saturne="/home/wind/code_saturne/7.0.0/bin/code_saturne"
alias paraview="/home/wind/Paraview-v5.9.1/bin/paraview"
alias mg-hexa="/home/wind/Ruben/WIND_my_STUDY/MESHGEMS/MeshGems-2.13/Products/bin/Linux_64/mg-hexa.exe"
alias pycharm="/home/wind/pycharm-community-2021.1.2/bin/pycharm.sh"

export LD_LIBRARY_PATH="/usr/local/lib:$LD_LIBRARY_PATH:/home/wind/Ruben/WIND_my_STUDY/MESHGEMS/MeshGems-2.13/Products/lib/Linux_64"
export LD_LIBRARY_PATH="/usr/local/lib:$LD_LIBRARY_PATH:/home/wind/Téléchargements/SALOME-9.6.0-UB20.04-SRC/BINARIES-UB20.04/KERNEL/bin/salome/"
export PYTHONPATH="/usr/share/qgis/python/plugins:$PYTHONPATH:/usr/lib/python3/dist-packages"
```

Save and source bashrc
```bash
source ~/.bashrc
```

## Usage 
To be completed 

## Credits
[Antoine Brichot](https://www.linkedin.com/in/antoine-brichot/), [Benoît Cuilhé](https://www.linkedin.com/in/beno%C3%AEt-cuilh%C3%A9-93660510b/), [Ruben Persicot](https://github.com/rubenpersicot), [Martin Ferrand](https://github.com/MartinFerrand)

## License
[To be defined](https://choosealicense.com/)
