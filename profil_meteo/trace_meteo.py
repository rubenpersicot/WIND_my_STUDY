#!/usr/bin/env python
# -*- coding: iso-8859-15 -*-

import matplotlib
matplotlib.use('Agg')
import sys
import numpy as np
import pylab as pl

class bcolors:
    WARNING   = "\033[1;31m"
    BLUE  = "\033[1;34m"
    GREEN = "\033[0;32m"
    ENDC = "\033[0;0m"

def lecture_fichier_meteo(filename,repere_commentaire="/",profw=False):
    """
        Lecture d'un fichier meteo
    """
    try:
        with open(filename,"r") as fic:
            lines=fic.readlines()
    except IOError:
        print ("Echec a l'ouverture du fichier meteo")

    # On passe tous les commentaires ainsi que les deux premieres lignes de données (date et position du profil)
    compteur=0
    for iline,line in enumerate(lines):
        if line.lstrip()[0]!=repere_commentaire:
            compteur+=1
        if compteur==2:
            break

    #Coordonnées x,y
    try:
      x,y=np.array(line.split(","),dtype=float)
    except ValueError:
      x,y=np.array(line.split(),dtype=float)

    #Pmer
    iline+=2
    pmer = float(lines[iline])

    #Profils thermiques
    iline+=2
    Nnivt=int(lines[iline])
    iline+=1
    resu=np.array(list(map(str.split,lines[iline:iline+Nnivt])),dtype=float).transpose()
    assert len(resu) in (3,4)
    if len(resu)==4:
      zt,t,h,ng=resu
    else:
      zt,t,h=resu
      ng=np.zeros_like(zt)

    #Profils dynamiques
    iline+=Nnivt+1
    Nnivd=int(lines[iline])
    iline+=1
    if profw:
      zd,u,v,w,k,eps=np.array(list(map(str.split,lines[iline:iline+Nnivd])),dtype=float).transpose()
      return x,y,pmer,zt,t,h,ng,zd,u,v,w,k,eps
    else:
      zd,u,v,k,eps=np.array(list(map(str.split,lines[iline:iline+Nnivd])),dtype=float).transpose()
      return x,y,pmer,zt,t,h,ng,zd,u,v,k,eps

def tracer_profils_meteo(nom,zt,t,tpot,rho,phydro,hum,g,zd,u,v,k,eps,nut,savefig=True):
    fig=pl.figure(figsize=(15,15))

    #u,v
    fig.add_subplot(4,3,1)
    pl.plot(u,zd,'o-b')
    pl.plot(v,zd,'o-g')
    pl.xlabel("Vitesse U-V")
    pl.ylabel("z")
    pl.legend(("U","V"))

    #Amplitude vitesse
    ff=np.sqrt(u**2+v**2)
    fig.add_subplot(4,3,2)
    pl.plot(ff,zd,'o-b')
    pl.xlabel("Norme vitesse")
    pl.ylabel("z")

    #Direction vitesse
    dd=-1*(np.arctan2(v,u)+np.pi/2) # Pour indiquer la provenance et non la direction
    rose=fig.add_subplot(4,3,3,projection='polar')
    pl.plot(dd,zd,'o-b') 
    rose.set_xticks(np.pi/180. * np.linspace(0,  360, 18, endpoint=False))
    #rose.set_xticklabels(['90', '45', '0', '315', '270', '225', '180', '135']) 
    #rose.set_xticklabels(['E', '', 'N', '', 'W', '', 'S', ''])
    pl.xlabel("Provenance vitesse")
    #pl.ylabel("z")
    rose.set_yticklabels([])
    rose.set_theta_zero_location('N')
    rose.set_theta_direction(-1)

    #k
    fig.add_subplot(4,3,4)
    pl.semilogx(k,zd,'o-b')
    pl.xlabel("Turbulence k")
    pl.ylabel("z")

    #epsilon
    fig.add_subplot(4,3,5)
    pl.semilogx(eps,zd,'o-b')
    pl.xlabel("Dissipation epsilon")
    pl.ylabel("z")

    #nut
    fig.add_subplot(4,3,6)
    pl.semilogx(nut,zd,'o-b')
    pl.xlabel("Viscosite turbulente Nut (m2/s)")
    pl.ylabel("z")

    #Temperature absolue
    fig.add_subplot(4,3,7)
    pl.plot(t,zt,'o-b')
    pl.xlabel("Temperature absolue (C)")
    pl.ylabel("z")

    #Temperature potentielle
    fig.add_subplot(4,3,8)
    pl.plot(tpot,zt,'o-b')
    pl.xlabel("Temperature potentielle (K)")
    pl.ylabel("z")

    #Densite
    fig.add_subplot(4,3,9)
    pl.plot(rho,zt,'o-b')
    pl.xlabel("Densite (Kg/m3)")
    pl.ylabel("z")

    #Pression hydrostatique
    fig.add_subplot(4,3,10)
    pl.plot(phydro,zt,'o-b')
    pl.xlabel("Pression hydrostatique (Pa)")
    pl.ylabel("z")

    #Humidite
    fig.add_subplot(4,3,11)
    pl.plot(hum,zt,'o-b')
    pl.xlabel("Humidite (kg/kg)")
    pl.ylabel("z")

    #Nombre de gouttes
    fig.add_subplot(4,3,12)
    pl.plot(g,zt,'o-b')
    pl.xlabel("Nombre de goutes (/m3)")
    pl.ylabel("z")

    #Ecriture de la figure
    if savefig:
        pl.savefig(nom+".png")
    else:
        pl.show()

    #Fermeture figure (memoire)
    pl.close()

def calcul_humidite_specifique_saturation(t,p,tkelvi=273.15,Ma=28.97,Mv=18.02):
    """
      Calcul l'humidite specitique a saturation
      t est la temperature absolue en K
      p est la pression en Pa
    """

    # Loi pour la pression de vapeur saturante (Source ???)
    esat = 610.78*np.exp(17.269*(t - tkelvi)/(t - 35.86))

    # Rapport de melange saturant
    rappmel=Mv/Ma*esat/(p-esat)

    # Humidite specifique a saturation
    humspe=rappmel/(1+rappmel)

    return humspe


#######################################################################################################################################
#########################################       CORPS DU PROGRAMME      ###############################################################
#######################################################################################################################################

if __name__=="__main__":

    #Parametres
    gravite=9.81      # m/s2
    Ma=28.97          # g/mol
    Mv=18.02          # g/mol
    Ra=287.            # J/Kg/K Capacite calorique a Pression constante de l'air sec
    Cp=1005.           # J/Kg/K (valeur generalement utilisee dans Saturne atmo)
    Cpv_sur_Cpa=1.866 # Rapport des capacites calorifiques a pression constante de la vapeur et de l'air sec
    Cmu=0.09          # Constante du k-eps (utilise pour le calcul de nut)
    pref=1e5          # Pa : pression de reference dans Saturne atmo pour le calcul de la temperature potentielle
    tkelvi=273.15     # K
    ih2o=0            # 1/0 pour prendre en compte ou non l'effet de l'eau liquide dans le calcul de phydro et tpot
    laplace_saturne=0 #0 : integration bottom to top / 1 : integration top to bottom

    #Verifications
    assert len(sys.argv)>1, bcolors.WARNING + "Au moins un argument (nom du fichier meteo) et eventuellement un autre pour sauver la figure (1) ou non (0)" + bcolors.ENDC
    assert ih2o in (0,1),  bcolors.WARNING + "Valeurs admissibles pour ih2o : 0 ou 1)" + bcolors.ENDC
    assert laplace_saturne in (0,1)

    # Arguments
    filename=sys.argv[1]
    if len(sys.argv)>2:
        savefig=int(sys.argv[2])
    else:
        savefig=True

    # Lecture du fichier meteo
    _,_,pmer,zt,t,h,ng,zd,u,v,k,eps=lecture_fichier_meteo(filename)

    # Calculs
    # Nut
    nut=Cmu*k**2/eps

    # Pression hydrostatique (Integration bottom to top)
    phydro=np.zeros_like(t)
    if laplace_saturne==0: #Integration de Laplace Bottom to top dans Saturne
      phydro[0]=pmer
      for i in range(1,len(phydro)):
        h0=min(h[i-1],calcul_humidite_specifique_saturation(t[i-1]+tkelvi,phydro[i-1],tkelvi=tkelvi,Ma=Ma,Mv=Mv))
        h1=min(h[i]  ,calcul_humidite_specifique_saturation(t[i]  +tkelvi,phydro[i-1],tkelvi=tkelvi,Ma=Ma,Mv=Mv))       #Ici phydro[i-1] car on ne connait pas encore phydro[i]. On pourrait surement faire mieux en iterant...
        hmoy=(h0+h1)/2.
        rappmelmoy=hmoy/(1-hmoy)
        tmoy=(t[i]+t[i-1])/2.+tkelvi
        tvmoy=tmoy*(1+rappmelmoy*Ma/Mv*ih2o)/(1+rappmelmoy*ih2o)
        phydro[i]=phydro[i-1]*np.exp(-gravite*(zt[i]-zt[i-1])/Ra/tvmoy)
    elif laplace_saturne==1: #Integration de Laplace Top to bottom dans Saturne
      phydro[-1]=pmer
      for i in range(len(phydro)-2,-1,-1):
        h0=min(h[i]  ,calcul_humidite_specifique_saturation(t[i]  +tkelvi,phydro[i+1],tkelvi=tkelvi,Ma=Ma,Mv=Mv))     #Ici phydro[i+1] car on ne connait pas encore phydro[i]. On pourrait surement faire mieux en iterant...
        h1=min(h[i+1],calcul_humidite_specifique_saturation(t[i+1]+tkelvi,phydro[i+1],tkelvi=tkelvi,Ma=Ma,Mv=Mv))
        hmoy=(h0+h1)/2.
        rappmelmoy=hmoy/(1-hmoy)
        tmoy=(t[i]+t[i+1])/2.+tkelvi
        tvmoy=tmoy*(1+rappmelmoy*Ma/Mv*ih2o)/(1+rappmelmoy*ih2o)
        phydro[i]=phydro[i+1]*np.exp(gravite*(zt[i+1]-zt[i])/Ra/tvmoy)

    # Temperature potentielle
    #rscp = (Ra/Cp)*(1+(Ma/Mv-Cpv_sur_Cpa)*h*ih2o)                         # Formulation Saturne approximee (en condisant h<<1)
    rscp = (Ra/Cp)*(1+(Ma/Mv-1)*h*ih2o)/(1+(Cpv_sur_Cpa-1)*h*ih2o)         # Formulation exacte
    tpot=(t+tkelvi)*(pref/phydro)**rscp                                    # Formulation exacte

    # Densite
    rho = phydro/(t + tkelvi)/Ra/(1+(Ma/Mv-1)*h*ih2o)

    # Tracer
    tracer_profils_meteo(filename,zt,t,tpot,rho,phydro,h,ng,zd,u,v,k,eps,nut,savefig=savefig)

