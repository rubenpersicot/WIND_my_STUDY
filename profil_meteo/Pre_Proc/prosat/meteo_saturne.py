#!/usr/bin/env python2
# -*- coding: utf-8-*-
#
import matplotlib
matplotlib.use('Agg')
"""
Ensemble de fonctions utiles a la manipulation des fichiers de condition
d'entree meteorologique de Code_Saturne.
Il est ainsi possible de lire, ecrire et tracer les profils verticaux inscrits
dans ce fichier.

Auteur E. GILBERT    5/2006-2013
Modification 2/2013 : prise en compte remarque D. Wendum
    en particulier generation de la fonction main autorisant un lancement direct
    depuis la ligne de commande
Modification 27/5 correction Bug zmin-zmax
Modification format sortie z0 14/2/2014
Modification prise en compte de 'asol' 7/6/2016

Copyright EDF R&D 2013

Ce programme est fourni et diffuse "en l'etat" dans l'espoir qu'il sera
utile, mais sans aucune garantie expresse ou tacite de quelque nature
que ce soit.
"""
__author__ = "Eric GILBERT"
__version__ = "$Revision: 1.0 $"
__date__ = "$Date: 2012/10/15 10:00:00 $"
__copyright__ = "Copyright (c) EDF SA 2012"
__license__ = "Non definie"
__all__=[ 'prof_saturne_VDI','prof_saturne_mo','prof_saturne_mo2',
        'prof_saturne_log', 'grille_vert',
        'Fic_meteo_saturne']
#__all__=[ 'read_meteo','write_meteo','prof_saturne_VDI','prof_saturne_mo','prof_saturne_mo2',
#        'prof_saturne_log', 'graph_prof_saturne','grille_vert',
#        'Fic_meteo_saturne']
#===============================================================
import os,sys
import datetime
import itertools
import pylab as PL    # pour pouvoir tracer les courbes de verification
from math import radians, pi,sin,cos,sqrt,log
import numpy as N
#
# Modules du package
#
import VDI as vdi
meteo_path="/home/wind/Ruben/profil_meteo/"
sys.path.append(meteo_path)
from Pre_Proc.utigen import meteo
import universal_functions
#print "meteo_saturne.py imported modules from following files:"
#print "VDI:",vdi.__file__
#print "meteo.py:",meteo.__file__
#print "universal_functions.py:",universal_functions.__file__
import tke_louis
#print "tke_louis.py:",tke_louis.__file__

def bisection(f,a,b,tol=1e-2,nitmax=1e6):
  c = (a+b)/2.0
  it=0
  while (b-a)/2.0 > tol and it<=nitmax:
    it+=1
    if f(c) == 0:
      return it,c
    if f(a)*f(c) < 0:
      b = c
    else :
      a = c
    c = (a+b)/2.0

  return it,c

#===============================================================

def grille_vert(zmin=0.,zmax=1000.,asol=0.,pas=1.):
    """
    Determination d'une grille verticale reguliere par paliers
    en [m] altitude
    zmin et zmax = hauteurs limites du maillage
    asol : altitude du sol,qu'on rajoute en dernier a la grille
           apres tt autres operations de generation.
    """
#    z1=N.arange(0,10.,1.)
#    z2=N.arange(0,20.,2.)
#    z3=N.arange(0,50.,5.)
#    z4=N.arange(0,100.1,10.)
#    z=N.concatenate([z1,z2,z3,z4])
#    z=N.concatenate([z,10*z,100*z])
#    z=N.array(list(set(z)))
#    z.sort()
#    z=z[z<=zmax]
#    z=z[z>=zmin]

    z=N.arange(zmin,zmax+pas,pas)

    z=z+asol
    return z
#########################################################################

def prof_saturne_VDI (kwargs,corr=True,):
    """
    Determination des profils necessaire a Code_Saturne selon la VDI modifiee
    Si corr = True alors, en stable le profil vertical du vent et de la
    temperature sont prolonges par un profil neutre raccorde en z=hlim
    Pour la temperature (T), le vent et la turbulence
    Nota: la direction du vent est constante sur la verticale
    """
    # Determination des caracteristiques du profil
    ustar0 = kwargs.uref**2./ vdi.prof_u(kwargs.uref,kwargs.zref, \
                                    kwargs.Lmo,kwargs.z0)
    kwargs.ustar0 = ustar0
    if kwargs.hlim <= 0: # non definie
        kwargs.hlim = vdi.hlim(ustar0,kwargs.Lmo,kwargs.f)
    kwargs.T = vdi.prof_T(kwargs.T0,ustar0, kwargs.zTH + kwargs.z0,\
                        kwargs.Lmo, kwargs.z0)
    # La vitesse horizontale
    kwargs.uh = vdi.prof_u(ustar0,kwargs.zU + kwargs.z0, \
                        kwargs.Lmo, kwargs.z0)
    # la TKE et Epsilon
    wstar = vdi.Wstar(ustar0, kwargs.hlim, kwargs.Lmo)  #
    kwargs.wstar0 = wstar
    #issu d'une evaluation de Cmu a partir des equations de la VDI
    Cmu_ref =  0.03    #0.033 Duynkerk !
    cor_cmu = sqrt(kwargs.Cmu)/sqrt(Cmu_ref) #coefficient de correction
    # L'Energie cinetique turbulente
    kwargs.ect = vdi.tke(ustar0,wstar,kwargs.zU+kwargs.z0, \
                        kwargs.hlim,kwargs.Lmo) / cor_cmu
    # La dissipation
    kwargs.eps = vdi.dissiptke(ustar0, kwargs.zU+kwargs.z0, \
                        kwargs.hlim, wstar,kwargs.Lmo)

    # Quelques corrections possibles en haut en cas stable et instable ...
    if  corr :
        # Determination du point de jonction
        izhautU = N.searchsorted(kwargs.zU,kwargs.hlim)
        izhautU = min(izhautU,len(kwargs.zU)-1)
        izhautT = N.searchsorted(kwargs.zTH,kwargs.hlim)
        izhautT = min(izhautT,len(kwargs.zTH)-1)
        T0_hlim = kwargs.T[izhautT]

        if kwargs.Lmo > 0. : #Cas stable
            Lmo_N  = 999999.  # Valeur de Lmo au-dessus de la couche limite
            ustar_hlim =  kwargs.uh[izhautU]**2./vdi.prof_u(kwargs.uh[izhautU],\
                    kwargs.zU[izhautU],Lmo_N,kwargs.z0)
            # Modification des valeurs au-dessus de la couche limite
            #   uniquement pour U et T pas pour TKE et EPS
            lb=N.searchsorted(kwargs.zU,kwargs.hlim)
            for i in range(lb,len(kwargs.zU)):
                kwargs.uh[i] = vdi.prof_u(ustar_hlim, \
                        kwargs.zU[i]+kwargs.z0, Lmo_N, kwargs.z0)
            lb=N.searchsorted(kwargs.zTH,kwargs.hlim)
            for i in range(lb,len(kwargs.zTH)):
                kwargs.T[i] = vdi.prof_T(T0_hlim, ustar_hlim, \
                        kwargs.zTH[i]+ kwargs.z0 - kwargs.hlim,Lmo_N, kwargs.z0)

        else: #Cas instable
            Lmo_N  = 999999 # Valeur de Lmo au-dessus de la couche limite
            ustar_hlim =  kwargs.uh[izhautU]**2./vdi.prof_u(kwargs.uh[izhautU],\
                    kwargs.zU[izhautU],Lmo_N,kwargs.z0)
            # Modification des valeurs au-dessus de la couche limite
            #   pour toutes les variables
            lb=N.searchsorted(kwargs.zU,kwargs.hlim)
            for i in range(lb,len(kwargs.zU)) :
                kwargs.uh[i] = vdi.prof_u(ustar_hlim, \
                        kwargs.zU[i]+kwargs.z0,Lmo_N,kwargs.z0)
            lb=N.searchsorted(kwargs.zTH,kwargs.hlim)
            for i in range(lb,len(kwargs.zTH)) :
                kwargs.T[i] = vdi.prof_T(T0_hlim,ustar_hlim, \
                        kwargs.zTH[i]+ kwargs.z0 - kwargs.hlim,Lmo_N,kwargs.z0)
            # Recherche d'un ustar de continuite pour la TKE
            ustke, a = ustar_hlim, kwargs.ect[izhautU]
            while (vdi.tke(ustke,0.,kwargs.hlim+kwargs.z0,kwargs.hlim, Lmo_N)/cor_cmu < a) :
                ustke += 0.001
            # Recherche d'un ustar de continuite pour la dissipation
            usdissip, a = ustar_hlim, kwargs.eps[izhautU]
            while (vdi.dissiptke(usdissip, kwargs.hlim + kwargs.z0,kwargs.hlim, 0.,Lmo_N) < a):
                usdissip += 0.001
            print "meteo_saturne.prof_saturne_VDI: Ustar(s) de correction en instable:",\
                        ustar_hlim, ustke,usdissip
            lb=N.searchsorted(kwargs.zU,kwargs.hlim)
            for i in range(lb,len(kwargs.zU)):
                kwargs.ect[i] = vdi.tke(ustke, 0., kwargs.zU[i]+ kwargs.z0,\
                         kwargs.hlim, Lmo_N)/cor_cmu
                kwargs.eps[i] = vdi.dissiptke(usdissip, kwargs.zU[i]+kwargs.z0, \
                            kwargs.hlim, 0.,Lmo_N)

    # Determination des composantes  u et v
    kwargs.u,kwargs.v = meteo.ddff2uv(kwargs.teta, kwargs.uh)
    # Viscosite turbulente
    kwargs.nut = kwargs.Cmu * N.power(kwargs.ect,2.) / kwargs.eps
    #return (T,H,uh,u,v,ect,eps,nut,ustar0,hlim)
    kwargs.comment = kwargs.verb()
    return(kwargs)

     #########################################################################

def prof_saturne_mo (kwargs,corr=True,):
    """
    Profil verticaux selon Monin-Obukhov ancienne version I88
    cas neutre ou stable (cf. equation dans note EDF R&D)
    """
    lvars = ['uref','zref','Lmo','z0','T0','zTH','T','uh','zU','hlim','ect',\
             'eps','zmax','teta','u','v','nut','Cmu']
    k = 0.4
    g = 9.81
    gcp = g / 1005.    #[K/m]
    if kwargs.Lmo <= 0 :
       print "prof_saturne_mo ne sait pas traiter le cas Lmo<0 "
       raise ValueError
    ustar0 = kwargs.uref*k/(log((kwargs.zref + kwargs.z0) /  \
            kwargs.z0) + 5 * kwargs.zref / kwargs.Lmo)
    kwargs.ustar0 = ustar0
    ustarmin = 0.01
    if kwargs.hlim <= 0: # non definie
        kwargs.hlim = meteo.zi_mahrt(ustar0,C=0.2,f=kwargs.f)
    ustar = N.maximum(ustar0 * (1 - kwargs.zU / kwargs.hlim), ustarmin)
    kwargs.uh = ustar / k *(N.log((kwargs.zU+kwargs.z0)/kwargs.z0)+ \
        5 * (kwargs.zU + kwargs.z0) / kwargs.Lmo)
    # Determination des composantes  u et v
    kwargs.u,kwargs.v = meteo.ddff2uv(kwargs.teta, kwargs.uh)

    kwargs.T = kwargs.T0 - gcp * kwargs.zTH+ N.power(ustar,2.)/ \
                    k**2/9.81/  \
        kwargs.Lmo*kwargs.T0*(0.74 * N.log((kwargs.zTH+kwargs.z0)/  \
        kwargs.z0) + 5 * (kwargs.zTH+kwargs.z0)/kwargs.Lmo)
    kwargs.ect = N.power(ustar,2.)/N.sqrt(kwargs.Cmu)
    kwargs.eps = N.power(ustar,3.)/k/kwargs.zU * (1 + \
                4.* (kwargs.zU+kwargs.z0) / kwargs.Lmo)
    kwargs.nut = kwargs.Cmu * N.power(kwargs.ect,2.) / kwargs.eps
    #kwargs.H = N.zeros(len(kwargs.zTH))
    #return (T,H,uh,u,v,ect,eps,nut,ustar0,hlim)
    kwargs.comment = kwargs.verb()
    return(kwargs)

     #########################################################################

def prof_saturne_mo2 (kwargs):
    """
    Profil verticaux selon Monin-Obukhov nouvelle version
    """
    lvars = ['uref','zref','Lmo','z0','T0','zTH','T','uh','zU','hlim','ect',\
             'eps','zmax','teta','u','v','nut','Cmu']
    kappa = 0.42
    g = 9.81
    cp=1005.
    rair=287.
    tkelvin=273.15
    pref=1e5
    lmoneutre=1e50
    rscp=rair/cp
    z0=kwargs.z0
    lmo=kwargs.Lmo
    uref=kwargs.uref
    zref=kwargs.zref
    t0=kwargs.T0
    pmer=kwargs.pmer
    sigmae=1.3
    sigmak=1.
    ce1=1.44
    ce2=1.92
    #J'ai melange les grilles zU et zTH
    assert N.all(kwargs.zU==kwargs.zTH)

    ##############################
    ##############################
    ### Fonctions universelles ###
    ##############################
    ##############################

    ################
    ###  Neutre  ###
    ################

    #Formes dérivées
    def phim_n(z,l):
      return N.ones_like(z)

    def phih_n(z,l):
      return N.zeros_like(z)

    #Formes intégrées
    def psim_n(z,l):
      return N.log(z/z0)

    def psih_n(z,l):
      return N.zeros_like(z)

    ################
    ### Instable ###
    ################

#    ##Businger et al 1971
#
#    #Formes dérivées
#    def phim_u(z,l):
#      a=1.
#      b=15.
#      e=-1./4.
#      return a*(1.-b*z/l)**e
#
#    def phih_u(z,l):
#      a=0.74
#      b=9.
#      e=-1./2.
#      return a*(1.-b*z/l)**e
#
#    #Formes intégrées
#    def psim_u(z,l):
#      a=1.
#      b=15.
#      e=1./4.
#      x0=z0/l
#      x=z/l
#      psi0=(1.-b*x0)**e
#      psi=(1.-b*x)**e
#      return a*(N.log(z/z0)
#               -2*N.log((1.+psi)/(1.+psi0))
#               -N.log((1.+psi**2)/(1.+psi0**2))
#               +2*(N.arctan(psi)-N.arctan(psi0)))
#
#    def psih_u(z,l):
#      a=0.74
#      b=9.
#      e=1./4.
#      x0=z0/l
#      x=z/l
#      psi0=(1.-b*x0)**e
#      psi=(1.-b*x)**e
#      return a*(N.log(z/z0)
#                -2*N.log((1+psi**2)/(1+psi0**2)))


    ##Hogstrom 1988

    #Formes dérivées

    def phim_u(z,l):
      a=1.
      b=19.3
      e=-1./4.
      return a*(1.-b*z/l)**e

    def phih_u(z,l):
      a=0.95
      b=11.6
      e=-1./2.
      return a*(1.-b*z/l)**e

    #Formes intégrées
    def psim_u(z,l):
      a=1.
      b=19.3
      e=1./4.
      x0=z0/l
      x=z/l
      psi0=(1.-b*x0)**e
      psi=(1.-b*x)**e
      return a*(N.log(z/z0)
               -2*N.log((1.+psi)/(1.+psi0))
               -N.log((1.+psi**2)/(1.+psi0**2))
               +2*(N.arctan(psi)-N.arctan(psi0)))

    def psih_u(z,l):
      a=0.95
      b=11.6
      e=1./2.
      x0=z0/l
      x=z/l
      psi0=(1.-b*x0)**e
      psi=(1.-b*x)**e
      return a*(N.log(z/z0)
                -2*N.log((1+psi)/(1+psi0)))

    ##############
    ### Stable ###
    ##############

#    ##Businger et al 1971 corrige selon Hicks 1976
#
#    #Formes dérivées
#    def phim_s(z,l):
#      a=1.
#      b=4.7
#      c=7.85
#      d=-4.25
#      e=1.
#      f=0.7435
#      x=z/l
#      x1=0.5
#      x2=10.
#      assert N.all(x>0.)
#      return N.where(x<x1,a+b*x,N.where(x<x2,c+d/x+e/(x**2),f*x))
#
#    def phih_s(z,l):
#      a=0.74
#      b=4.7
#      x=z/l
#      return a+b*x
#
#    #Formes intégrées
##    #version de denis, pour verif
##    f=build_psim_s2(A=1.,B=4.7,C=7.85,D=4.25,E=1.,F=0.,G=0.7435,ksi1=0.5,ksi2=10.)
##    def psim_s(z,l):
##      return f(z0,z,l)
#
#    def psim_s(z,l):
#      a=1.
#      b=4.7
#      c=7.85
#      d=-4.25
#      e=1.
#      f=0.7435
#      x=z/l
#      x0=z0/l
#      x1=0.5
#      x2=10.
#      z1=x1*l
#      z2=x2*l
#      assert N.all(x>0.)
#
#      def f1(z,l):
#        x=z/l
#        return a*N.log(z/z0)+b*(x-x0)
#
#      def f2(z,l):
#        x=z/l
#        return c*N.log(z/z1)-d*(1./x-1./x1)-e/2.*(1./x**2-1./x1**2)+f1(z1)
#
#      def f3(z,l):
#        x=z/l
#        return f*(x-x2)+f2(z2)
#
#      return N.where(x<x1,f1(z),N.where(x<x2,f2(z),f3(z)))
#
#    def psih_s(z,l):
#      a=0.74
#      b=4.7
#      x=z/l
#      x0=z0/l
#      return a*N.log(z/z0)+b*(x-x0)
#
#    ##Hogstrom 1988 corrige selon Hicks 1976
#    #idem precemment mais avec b=4.8, c=7.9 et f=0.7485 pour phim/psim
#    #                          a=0.95 et b=8. pour phih/psih
#
#    #Formes dérivées
#    def phim_s(z,l):
#      a=1.
#      b=4.8
#      c=7.9
#      d=-4.25
#      e=1.
#      f=0.7485
#      x=z/l
#      x1=0.5
#      x2=10.
#      assert N.all(x>0.)
#      return N.where(x<x1,a+b*x,N.where(x<x2,c+d/x+e/(x**2),f*x))
#
#    def phih_s(z,l):
#      a=0.95
#      b=8.
#      x=z/l
#      return a+b*x
#
#    #Formes intégrées
##    #version de denis, pour verif
##    f=build_psim_s2(A=1.,B=4.8,C=7.9,D=4.25,E=1.,F=0.,G=0.7485,ksi1=0.5,ksi2=10.)
##    def psim_s(z,l):
##      return f(z0,z,l)
#
#    def psim_s(z,l):
#      a=1.
#      b=4.8
#      c=7.9
#      d=-4.25
#      e=1.
#      f=0.7485
#      x=z/l
#      x0=z0/l
#      x1=0.5
#      x2=10.
#      z1=x1*l
#      z2=x2*l
#      assert N.all(x>0.)
#
#      def f1(z,l):
#        x=z/l
#        return a*N.log(z/z0)+b*(x-x0)
#
#      def f2(z,l):
#        x=z/l
#        return c*N.log(z/z1)-d*(1./x-1./x1)-e/2.*(1./x**2-1./x1**2)+f1(z1)
#
#      def f3(z,l):
#        x=z/l
#        return f*(x-x2)+f2(z2)
#
#      return N.where(x<x1,f1(z),N.where(x<x2,f2(z),f3(z)))
#
#    def psih_s(z,l):
#      a=0.95
#      b=8.
#      x=z/l
#      x0=z0/l
#      return a*N.log(z/z0)+b*(x-x0)

    ##Cheng and Brutsaert 2005

    #Formes dérivées
    def phim_s(z,l):
      a=6.1
      b=2.5
      x=z/l
      return 1.+a*(x+(x**b)*((1.+x**b)**((1.-b)/b)))/(x+(1.+x**b)**(1./b))

    def phih_s(z,l):
      a=5.3
      b=1.1
      x=z/l
      return 1.+a*(x+(x**b)*((1.+x**b)**((1.-b)/b)))/(x+(1.+x**b)**(1./b))

    #Formes intégrées
    def psim_s(z,l):
      a=6.1
      b=2.5
      x=z/l
      x0=z0/l
      return N.log(z/z0)+a*(N.log(x+(1.+x**b)**(1./b))-N.log(x0+(1.+x0**b)**(1./b)))

    def psih_s(z,l):
      a=5.3
      b=1.1
      x=z/l
      x0=z0/l
      return N.log(z/z0)+a*(N.log(x+(1.+x**b)**(1./b))-N.log(x0+(1.+x0**b)**(1./b)))

    #Forme dérivées ++
    def ff(x):
      b=2.5
      return x+(x**b)*((1.+x**b)**((1.-b)/b))

    def gg(x):
      b=2.5
      return x+(1.+x**b)**(1./b)

    def dz_ff(x):
      b=2.5
      return (1/x) * (ff(x) + (b-1.)*(x**b)*((1+(x**b))**(1./b-2)))

    def dz_gg(x):
      return ff(x)/x

    def d2z_ff(x):
      b=2.5
      return (b-1.)*(x**(b-2.))*((1+x**b)**(1./b-3.))*(b+(1.-b)*x**b)

    def d2z_gg(x):
      return 1./x*(dz_ff(x)-dz_gg(x))

    def dz_phim(z,l):
      a=6.1
      x=z/l
      return a/l/gg(x)*(dz_ff(x)-ff(x)*dz_gg(x)/gg(x))

    def d2z_phim(z,l):
      a=6.1
      x=z/l
      return a/(l**2.)/gg(x)*(d2z_ff(x)-ff(x)*d2z_gg(x)/gg(x)-2.*dz_gg(x)*l*dz_phim(z,l)/a)

    ##################################
    ##################################
    ### Fonctions universelles fin ###
    ##################################
    ##################################

    assert  (lmo!= None and kwargs.ustar0>0.) \
        or  (lmo!= None and uref>0.) \
        or  (kwargs.ustar0>0. and uref>0.),"Il faut specifier au moins 2 parametres sur les 3 suivants : Lmo, uref, ustar0"

    #Choix des fonctions universelles
    if lmo!=None:
      #Neutre
      if abs(lmo)>abs(lmoneutre):
        phim=phim_n
        phih=phih_n
        psim=psim_n
        psih=psih_n
      #Stable
      elif lmo>0.:
        phim=phim_s
        phih=phih_s
        psim=psim_s
        psih=psih_s
      #Instable
      else:
        phim=phim_u
        phih=phih_u
        psim=psim_u
        psih=psih_u

    #Cas ou on recalcule ustar
    if kwargs.ustar0==0.:
      kwargs.ustar0=uref*kappa/psim(zref+kwargs.z0,lmo)

    #Cas ou on recalcule uref
    elif uref==0.:
      kwargs.uref=uref=kwargs.ustar0/kappa*psim(zref+kwargs.z0,lmo)

    #Cas ou on recalcule lmo
    elif lmo==None:
      tol=1e-6
      nitmax=1e3

      #Calcul lmo a partir de uref et u* fixees
      resu=[]

      #Stable
      vmin,vmax=1e-6,1e100
      def fs(l):
        return psim_s(zref+z0,l)-uref*kappa/kwargs.ustar0
      try:
        iteration,l=bisection(fs,vmin,vmax,tol=tol,nitmax=nitmax)
        if iteration<nitmax and abs(fs(l))<tol*100.:
          resu.append((iteration,l,"stable"))
      except:
        pass

      #Instable
      vmin,vmax=-1e100,-1e-6
      def fu(l):
        return psim_u(zref+z0,l)-uref*kappa/kwargs.ustar0
      try:
        iteration,l=bisection(fu,vmin,vmax,tol=tol,nitmax=nitmax)
        if iteration<nitmax and abs(fu(l))<tol*100.:
          resu.append((iteration,l,"INstable"))
      except:
        pass

      if len(resu)!=1:
        print "Erreur. On aurait du trouver un et un seul resultat. Pas le cas. resu vaut"
        print resu
        stop
      kwargs.Lmo=lmo=resu[0][1]

      #Choix des fonctions universelles
      if lmo!=None:
        #Neutre
        if abs(lmo)>abs(lmoneutre):
          phim=phim_n
          phih=phih_n
          psim=psim_n
          psih=psih_n
        #Stable
        elif lmo>0.:
          phim=phim_s
          phih=phih_s
          psim=psim_s
          psih=psih_s
        #Instable
        else:
          phim=phim_u
          phih=phih_u
          psim=psim_u
          psih=psih_u

    else:
      print "Erreur. On a specifie les trois parametres lmo, uref et ustar0. Probleme surcontraint. N'en specifier que 2- STOP"
      stop

    #Calcul thetastar et flux de chaleur
    theta0=t0*(pref/pmer)**rscp
    kwargs.tstar=(kwargs.ustar0**2)*theta0/(kappa*g*lmo)

    #Profil de vitesse
    kwargs.uh=kwargs.ustar0/kappa*psim(kwargs.zU+kwargs.z0,lmo)

    #Profil de temperature potentielle
    kwargs.theta=theta0+kwargs.tstar/kappa*psih(kwargs.zTH+kwargs.z0,lmo)

    #Profil de Rif (Richardson de flux)
    kwargs.Rif=(kwargs.zU+kwargs.z0)/lmo/phim(kwargs.zU+kwargs.z0,lmo)

    #Profil tke
    kwargs.ect=(kwargs.ustar0**2)/N.sqrt(kwargs.Cmu)*N.sqrt(1.-N.minimum(kwargs.Rif,1.))

    #Profil epsilon
    kwargs.eps=(kwargs.ustar0**3)/kappa/(kwargs.zU+kwargs.z0)*phim(kwargs.zU+kwargs.z0,lmo)*(1.-kwargs.Rif)

    #Rimax en stable (pour imposer kmin ou bien limiter -B vs P)
    if lmo>0.:
#      Rimax=1.-kwargs.Cmu*max(kwargs.Tkemin,1e-6)**2/kwargs.ustar0**4 #pour imposer un kmin
      Rimax=0.75 #pour limiter -B VS P
    else:
      Rimax=1e12
    mask_Rimax=kwargs.Rif>Rimax

    mode=1
    kwargs.lmo_variable=N.ones_like(kwargs.zU)*lmo
    kwargs.ustarvar=kwargs.ustar0*N.ones_like(kwargs.zU)
    kwargs.tstarvar=kwargs.tstar*N.ones_like(kwargs.zU)
    if N.any(mask_Rimax):
      ilim=mask_Rimax.argmax()-1 #transition au niveau du dernier point sous Rimax
#      print "%.2f atteint en z = %.4f"%(Rimax,kwargs.zU[ilim])
      assert ilim>1, "Pas assez de points en dessous"
      Rimax=kwargs.Rif[ilim] #coherence
      kwargs.Rif[mask_Rimax]=Rimax
      if mode==1: #L lineaire en z, phim constante, ustar constante et thetastar en 1/z -> u log en z et theta en 1/z
        kwargs.lmo_variable[mask_Rimax]=(lmo*(kwargs.zU+kwargs.z0)/(kwargs.zU+kwargs.z0)[ilim])[mask_Rimax]
        kwargs.tstarvar[mask_Rimax]*=(kwargs.zU+kwargs.z0)[ilim]/(kwargs.zU+kwargs.z0)[mask_Rimax]
        kwargs.uh[mask_Rimax]   =kwargs.uh[ilim]   +(kwargs.ustar0/kappa*phim((kwargs.zU+kwargs.z0)[ilim],lmo)*N.log((kwargs.zU+kwargs.z0)/(kwargs.zU[ilim]+kwargs.z0)))[mask_Rimax]
        kwargs.theta[mask_Rimax]=kwargs.theta[ilim]+(kwargs.tstar*(kwargs.zU[ilim]+kwargs.z0)/kappa*phih((kwargs.zU+kwargs.z0)[ilim],lmo)*(-1./(kwargs.zU+kwargs.z0)+1./(kwargs.zU[ilim]+kwargs.z0)))[mask_Rimax]
      elif mode==2: #L lineaire en z, phim constante, thetastar constante et ustar en sqrt(z) -> u en sqrt(z) et theta en log(z)
        kwargs.lmo_variable[mask_Rimax]=(lmo*(kwargs.zU+kwargs.z0)/(kwargs.zU+kwargs.z0)[ilim])[mask_Rimax]
        kwargs.ustarvar[mask_Rimax]*=N.sqrt((kwargs.zU+kwargs.z0)[mask_Rimax]/(kwargs.zU+kwargs.z0)[ilim])
        kwargs.uh[mask_Rimax]   =kwargs.uh[ilim]   +2*(kwargs.ustar0/kappa/N.sqrt((kwargs.zU+kwargs.z0)[ilim])*phim((kwargs.zU+kwargs.z0)[ilim],lmo)*(N.sqrt(kwargs.zU+kwargs.z0)-N.sqrt(kwargs.zU[ilim]+kwargs.z0)))[mask_Rimax]
        kwargs.theta[mask_Rimax]=kwargs.theta[ilim]+(kwargs.tstar /kappa*phih((kwargs.zU+kwargs.z0)[ilim],lmo)*N.log((kwargs.zU+kwargs.z0)/(kwargs.zU[ilim]+kwargs.z0)))[mask_Rimax]
      else: # L constante et phim lineaire en z -> u lineaire en z
        kwargs.uh[mask_Rimax]=kwargs.uh[ilim]+kwargs.ustar0/kappa/lmo/Rimax*(kwargs.zU-kwargs.zU[ilim])[mask_Rimax]

      kwargs.ect[mask_Rimax]=((kwargs.ustarvar**2)/N.sqrt(kwargs.Cmu)*N.sqrt(1.-Rimax))[mask_Rimax]
      kwargs.eps[mask_Rimax]=((kwargs.ustarvar**3)/kappa/kwargs.lmo_variable/Rimax*(1.-Rimax))[mask_Rimax]


    #Hauteur de couche limite #FIXME : etudier le comportement des fonctions donnant la hauteur de la couche limite
#    print "FIXME : etudier le comportement des fonctions donnant la hauteur de la couche limite"
    if kwargs.hlim <= 0: # non definie
#        kwargs.hlim = meteo.zi_mahrt(kwargs.ustar0,C=0.2,f=kwargs.f)
#        kwargs.hlim2=meteo.zi_zil(kwargs.ustar0,lmo,C=0.13,f=kwargs.f)
        kwargs.hlim = meteo.zi_mahrt(kwargs.ustar0,C=0.2,f=kwargs.f)
#        print "Hauteur couche limite :", kwargs.hlim,kwargs.hlim2
        hlim=kwargs.hlim
    else:
        hlim=kwargs.hlim

#    hlim=1e12 #pour test

    #Couche neutre au dessus de hlim
    if kwargs.corr:
      mask_neutre=(kwargs.zU+kwargs.z0>hlim)
    else:
      mask_neutre=N.zeros_like(kwargs.zU,dtype=bool)
    if N.any(mask_neutre):
      ilim=mask_neutre.argmax()-1 #transition au niveau du dernier point sous hlim
      ustarn=kappa*kwargs.uh[ilim]/(psim_n(kwargs.zU+kwargs.z0,lmo)[ilim])
      kwargs.uh[mask_neutre]=(ustarn/kappa*psim_n(kwargs.zU+kwargs.z0,lmo))[mask_neutre]
      kwargs.theta[mask_neutre]=kwargs.theta[ilim]
      kwargs.ect[mask_neutre]=(ustarn**2)/N.sqrt(kwargs.Cmu)
      kwargs.eps[mask_neutre]=((ustarn**3)/kappa/(kwargs.zU+kwargs.z0))[mask_neutre]
      kwargs.Rif[mask_neutre]=0.

    #Determination des composantes  u et v
    kwargs.u,kwargs.v = meteo.ddff2uv(kwargs.teta, kwargs.uh)

    #Profil de pression hydrostatique
    kwargs.p=universal_functions.phydro_laplace(kwargs.zTH+kwargs.z0,kwargs.theta,pmer,typet="theta",g=g,R=rair,cp=cp,pref=pref,eps=1e-12)

    #Profil de temperature absolue
    kwargs.T=universal_functions.theta2temp_propre(kwargs.theta,kwargs.p,pref=pref,R=rair,cp=cp)

    #Profil nut,mut
    kwargs.nut = kwargs.Cmu * N.power(kwargs.ect,2.) / kwargs.eps
    kwargs.mut=kwargs.nut*kwargs.p/rair/kwargs.T

    #Profil Prandtl
    kwargs.sigmat=phih(kwargs.zU+kwargs.z0,kwargs.lmo_variable)/phim(kwargs.zU+kwargs.z0,kwargs.lmo_variable)

    #densite au pied du profil
    ro0=kwargs.p[1]/rair/kwargs.T[1]

    #Flux de qdm
    #FIXME : je l'aurais bien calculé à partir de rho a la paroi mais saturne le calcul avec rho dans la premiere maille
    kwargs.fluxqdm=(kwargs.ustar0**2)*ro0
    kwargs.fluxqdmx=kwargs.fluxqdm*N.sin(N.radians(kwargs.teta))
    kwargs.fluxqdmy=kwargs.fluxqdm*N.cos(N.radians(kwargs.teta))

    #Flux de chaleur
    #FIXME : je l'aurais bien calculé à partir de rho a la paroi mais saturne le calcul avec rho dans la premiere maille
#    kwargs.fluxchaleur=-kwargs.ustar0*kwargs.tstar*cp*pmer/rair/t0
    kwargs.fluxchaleur=-kwargs.ustar0*kwargs.tstar*cp*ro0
    kwargs.fluxchaleurtop=-kwargs.ustar0*kwargs.tstar*cp*kwargs.p[-2]/rair/kwargs.T[-2]
#    print (kwargs.zU+kwargs.z0)[-2],(kwargs.zU+kwargs.z0)[-1],(kwargs.zU+kwargs.z0)[0],(kwargs.zU+kwargs.z0)[1]
    #avirer
#    hb=(kappa*kwargs.p/rair/kwargs.T*cp*kwargs.ustar0/psih(kwargs.zTH+kwargs.z0,lmo))[1]
#    print "flux",hb*(kwargs.theta[0]-kwargs.theta [1]),(kwargs.p/rair/kwargs.T)[1],kwargs.theta [1],kwargs.theta[0],hb,kwargs.p[1]

    #Diagnostique turbulence

    #MO pur
    prod0=(kwargs.ustarvar**3)/kappa/(kwargs.zU+kwargs.z0)*phim(kwargs.zU+kwargs.z0,kwargs.lmo_variable)
    if mode not in (1,2):
      prod0[mask_Rimax]=((kwargs.ustarvar**3)/kappa/kwargs.lmo_variable/Rimax)[mask_Rimax]
    buyo0=-(kwargs.ustarvar**3)/kappa/kwargs.lmo_variable
    dissip0=-kwargs.eps

    if N.any(mask_neutre):
      prod0[mask_neutre]=((ustarn**3)/kappa/(kwargs.zU+kwargs.z0))[mask_neutre]
      buyo0[mask_neutre]=0.

    total0=prod0+buyo0+dissip0

#    #Terme source eps
#    transpeps0=(kwargs.ustar0**4.)/sigmae*(1/(kwargs.zU+kwargs.z0)**2.+d2z_phim(kwargs.zU+kwargs.z0,kwargs.Lmo)/phim(kwargs.zU+kwargs.z0,kwargs.Lmo)-(dz_phim(kwargs.zU+kwargs.z0,kwargs.Lmo)/phim(kwargs.zU+kwargs.z0,kwargs.Lmo))**2.)
#
#    tseps0=kwargs.eps/kwargs.ect*(ce2*kwargs.eps-ce1*prod0-ce1*buyo0)-transpeps0

#    #Terme source k
#    aa=(kwargs.zU+kwargs.z0)/kwargs.Lmo/(phim(kwargs.zU+kwargs.z0,kwargs.Lmo)**2.)
#    bb=(1.-(kwargs.zU+kwargs.z0)/kwargs.Lmo/phim(kwargs.zU+kwargs.z0,kwargs.Lmo))**(-0.5)
#    cc=(kwargs.zU+kwargs.z0)/phim(kwargs.zU+kwargs.z0,kwargs.Lmo)*dz_phim(kwargs.zU+kwargs.z0,kwargs.Lmo)-1.
#    transpk0=kappa*kwargs.ustar0**3./sigmak/2./N.sqrt(kwargs.Cmu)*bb/kwargs.Lmo/(phim(kwargs.zU+kwargs.z0,kwargs.Lmo)**2.)*(cc*(1.-3.*(kwargs.zU+kwargs.z0)*dz_phim(kwargs.zU+kwargs.z0,kwargs.Lmo)/phim(kwargs.zU+kwargs.z0,kwargs.Lmo)-cc/2.*phim(kwargs.zU+kwargs.z0,kwargs.Lmo)*aa*(bb*2.))+((kwargs.zU+kwargs.z0)**2.)/phim(kwargs.zU+kwargs.z0,kwargs.Lmo)*d2z_phim(kwargs.zU+kwargs.z0,kwargs.Lmo))
#
#    tsk0=kwargs.eps-prod0-buyo0-transpk0

#    #verifs
#    def test0(z,l):
#      return kwargs.ustar0**3./kappa/z*(phim(z,l)-z/l)
#
#    def test(z,l):
#      return kappa*kwargs.ustar0*z/phim(z,l)/sigmae*(test0(z+1e-3,l)-test0(z-1e-3,l))/2e-3
#
#    tt=(test(kwargs.zU+kwargs.z0+1e-3,kwargs.Lmo)-test(kwargs.zU+kwargs.z0-1e-3,kwargs.Lmo))/2e-3
#
#    print "1",N.max(N.abs(transpeps0[1:]-tt[1:]))
#
#    print "2",N.max(N.abs(tsk0+transpk0))
#
#    def test0(z,l):
#      return kwargs.ustar0**2./N.sqrt(kwargs.Cmu)*(1.-z/l/phim(z,l))**0.5
#
#    def test(z,l):
#      return kappa*kwargs.ustar0*z/phim(z,l)/sigmak*(test0(z+1e-3,l)-test0(z-1e-3,l))/2e-3
#
#    tt=(test(kwargs.zU+kwargs.z0+1e-3,kwargs.Lmo)-test(kwargs.zU+kwargs.z0-1e-3,kwargs.Lmo))/2e-3
#
#    print "3",N.max(N.abs(transpk0-tt))

    kwargs.prod0=prod0
    kwargs.buyo0=buyo0
    kwargs.dissip0=dissip0
    kwargs.total0=total0
#    kwargs.transpeps0=transpeps0
#    kwargs.tseps0=tseps0
#    kwargs.transpk0=transpk0
#    kwargs.tsk0=tsk0

#    #Discretise
#    kwargs.zdemi=(kwargs.zU[:-1]+kwargs.zU[1:])/2.
#    if kwargs.corr:
#      mask_neutre=(kwargs.zdemi+kwargs.z0>hlim)
#    else:
#      mask_neutre=N.zeros_like(kwargs.zU,dtype=bool)
#
#    prod1=(kwargs.ustar0**2)*(kwargs.uh[1:]-kwargs.uh[:-1])/(kwargs.zU[1:]-kwargs.zU[:-1])
#    if N.any(mask_neutre):
#      prod1[mask_neutre]=(ustarn**2)*(((kwargs.uh[1:]-kwargs.uh[:-1])/(kwargs.zU[1:]-kwargs.zU[:-1]))[mask_neutre])
#    prod2=kwargs.Cmu*((kwargs.ect[1:]+kwargs.ect[:-1])/2.)**2.*2/(kwargs.eps[1:]+kwargs.eps[:-1])*((kwargs.uh[1:]-kwargs.uh[:-1])/(kwargs.zU[1:]-kwargs.zU[:-1]))**2.
#    kwargs.prod1=prod1
#    kwargs.prod2=prod2
#
#    lmodemi=(kwargs.lmo_variable[:-1]+kwargs.lmo_variable[1:])/2.
#    buyo1=-g/theta0*kwargs.ustar0*kwargs.tstar*N.ones_like(kwargs.zdemi)*lmo/lmodemi
#    if N.any(mask_neutre):
#      buyo1[mask_neutre]=0.
#    buyo2=-g/theta0*kwargs.Cmu*((kwargs.ect[1:]+kwargs.ect[:-1])/2.)**2.*2/(kwargs.eps[1:]+kwargs.eps[:-1])*(kwargs.theta[1:]-kwargs.theta[:-1])/(kwargs.zU[1:]-kwargs.zU[:-1])*(phim(kwargs.zdemi+kwargs.z0,lmodemi)/phih(kwargs.zdemi+kwargs.z0,lmodemi))
#    kwargs.buyo1=buyo1
#    kwargs.buyo2=buyo2
#
#    dissip=-(kwargs.eps[1:]+kwargs.eps[:-1])/2.  #ne respecte pas l'evolution en 1/z
##    dissip=-kwargs.eps[:-1]*kwargs.zU[:-1]/kwargs.zdemi
#    kwargs.dissip=dissip
#
#    kwargs.total1=prod1+buyo1+dissip
#    kwargs.total2=prod2+buyo2+dissip

#    gradu=N.zeros_like(kwargs.zU)
#    gradu[1:-1]=(kwargs.uh[2:]-kwargs.uh[:-2])/(kwargs.zU[2:]-kwargs.zU[:-2])
#    gradu[0]=(kwargs.uh[1]-kwargs.uh[0])/(kwargs.zU[1]-kwargs.zU[0])
#    gradu[-1]=(kwargs.uh[-1]-kwargs.uh[-2])/(kwargs.zU[-1]-kwargs.zU[-2])
#    kwargs.gradu=gradu

    kwargs.gradu=kwargs.ustarvar/kappa/(kwargs.zU+kwargs.z0)*phim(kwargs.zU+kwargs.z0,kwargs.lmo_variable)
    if mode not in (1,2):
      kwargs.gradu[mask_Rimax]=(kwargs.ustarvar/kappa/(kwargs.zU+kwargs.z0)*(kwargs.zU+kwargs.z0)/kwargs.lmo_variable/Rimax)[mask_Rimax]

#    #pour tester l'effet de la discretisation sur theta (probablement pas exact au dessus de Rimax ni pour mode==3)
#    dz=0.01
#    um=kwargs.ustarvar/kappa*psim(kwargs.zU+kwargs.z0-dz,kwargs.lmo_variable)
#    up=kwargs.ustarvar/kappa*psim(kwargs.zU+kwargs.z0+dz,kwargs.lmo_variable)
#    kwargs.gradu=(up-um)/(2*dz)

#    gradtheta=N.zeros_like(kwargs.zU)
#    gradtheta[1:-1]=(kwargs.theta[2:]-kwargs.theta[:-2])/(kwargs.zU[2:]-kwargs.zU[:-2])
#    gradtheta[0]=(kwargs.theta[1]-kwargs.theta[0])/(kwargs.zU[1]-kwargs.zU[0])
#    gradtheta[-1]=(kwargs.theta[-1]-kwargs.theta[-2])/(kwargs.zU[-1]-kwargs.zU[-2])
#    kwargs.gradtheta=gradtheta

    kwargs.gradtheta=kwargs.tstarvar/kappa/(kwargs.zU+kwargs.z0)*phih(kwargs.zU+kwargs.z0,kwargs.lmo_variable)

#    #pour tester l'effet de la discretisation sur theta (probablement pas exact au dessus de Rimax)
#    dz=0.01
#    thetam=theta0+kwargs.tstarvar/kappa*psih(kwargs.zTH+kwargs.z0-dz,kwargs.lmo_variable)
#    thetap=theta0+kwargs.tstarvar/kappa*psih(kwargs.zTH+kwargs.z0+dz,kwargs.lmo_variable)
#    kwargs.gradtheta=(thetap-thetam)/(2*dz)

    prod3=kwargs.Cmu*(kwargs.ect**2)/kwargs.eps*(kwargs.gradu)**2
    prod3[0]=prod0[0]

#    #test a virer
#    prod0=(kwargs.ustarvar)/kappa/(kwargs.zU+kwargs.z0)*phim(kwargs.zU+kwargs.z0,kwargs.lmo_variable)
#    kwargs.prod0=prod0
#    prod3=kwargs.gradu
#    prod3[0]=prod0[0]

#    #test a virer
#    zdemi=(kwargs.zU[1:]+kwargs.zU[:-1])/2.+kwargs.z0
#    nu=kappa*kwargs.ustar0*(kwargs.zU+kwargs.z0)/phim(kwargs.zU+kwargs.z0,lmo)
##    tau=kappa*kwargs.ustar0*zdemi/phim(zdemi,lmo)*((kwargs.uh[1:]-kwargs.uh[:-1])/(kwargs.zU[1:]-kwargs.zU[:-1]))
#    tau=(nu[1:]+nu[:-1])/2.*((kwargs.uh[1:]-kwargs.uh[:-1])/(kwargs.zU[1:]-kwargs.zU[:-1]))
#    buyo3=N.zeros_like(kwargs.zU)
##    buyo3[1:-1]=phim(kwargs.zU+kwargs.z0,lmo)[1:-1]/(kappa*kwargs.ustar0*(kwargs.zU+kwargs.z0)[1:-1])/N.sqrt(2.)*N.sqrt((tau[1:])**2.+(tau[:-1])**2.)
#    buyo3[1:-1]=1./nu[1:-1]/N.sqrt(2.)*N.sqrt((tau[1:])**2.+(tau[:-1])**2.)
#    buyo3[0]=prod0[0]
#    buyo3[-1]=prod0[-1]

    buyo3=-g/theta0*kwargs.Cmu*(kwargs.ect**2)/kwargs.eps*kwargs.gradtheta*(phim(kwargs.zU+kwargs.z0,kwargs.lmo_variable)/phih(kwargs.zU+kwargs.z0,kwargs.lmo_variable))
    if mode not in (1,2):
      buyo3[mask_Rimax]=(-g/theta0*kwargs.Cmu*(kwargs.ect**2)/kwargs.eps*kwargs.gradtheta*(kwargs.zU+kwargs.z0)/kwargs.lmo_variable/Rimax/phih(kwargs.zU+kwargs.z0,kwargs.lmo_variable))[mask_Rimax]
    total3=prod3+buyo3+dissip0
    kwargs.prod3=prod3
    kwargs.buyo3=buyo3
    kwargs.total3=total3

    lmotop=kwargs.lmo_variable[-2] #FIXME : attention au niveau choisi qui doit correspondre au dernier niveau du maillage
    zlmotop=(kwargs.zU+kwargs.z0)[-2]
    thetastartop=kwargs.tstar*kwargs.Lmo/lmotop

    nom=os.path.dirname(os.path.abspath(kwargs.ficname))
    with open(os.path.join(nom,"data_preproc"),"w") as fic:
      fic.write("lmo z0 ustar tstar fluxchaleur fluxchaleurtop fluxqdm fluxqdmx fluxqdmy t0 theta0 Rimax hlim ro0 lmotop zlmotop tstartop "+os.linesep)
      fic.write("%.12f"%kwargs.Lmo+os.linesep)
      fic.write("%.12f"%kwargs.z0+os.linesep)
      fic.write("%.12f"%kwargs.ustar0+os.linesep)
      fic.write("%.12f"%kwargs.tstar+os.linesep)
      fic.write("%.12f"%kwargs.fluxchaleur+os.linesep)
      fic.write("%.12f"%kwargs.fluxchaleurtop+os.linesep)
      fic.write("%.12f"%kwargs.fluxqdm+os.linesep)
      fic.write("%.12f"%kwargs.fluxqdmx+os.linesep)
      fic.write("%.12f"%kwargs.fluxqdmy+os.linesep)
      fic.write("%.12f"%kwargs.T0+os.linesep)
      fic.write("%.12f"%theta0+os.linesep)
      fic.write("%.12f"%Rimax+os.linesep)
      fic.write("%.12f"%hlim+os.linesep)
      fic.write("%.12f"%ro0+os.linesep)
      fic.write("%.12f"%lmotop+os.linesep)
      fic.write("%.12f"%zlmotop+os.linesep)
      fic.write("%.12f"%thetastartop+os.linesep)


#    header="uh k eps theta prod0 buyo0 dissip0 total0 prod3 buyo3 dissip3 total3 lmo Ri mut sigmat gradu gradtheta,pression,transpk0,transpeps0,tsk0,tseps0 thetastarvar"
#    data=N.vstack((kwargs.uh,kwargs.ect,kwargs.eps,kwargs.theta,kwargs.prod0,kwargs.buyo0,kwargs.dissip0,kwargs.total0,kwargs.prod3,kwargs.buyo3,kwargs.dissip0,kwargs.total3,kwargs.lmo_variable,kwargs.Rif,kwargs.mut,kwargs.sigmat,kwargs.gradu,kwargs.gradtheta,kwargs.p,kwargs.transpk0,kwargs.transpeps0,kwargs.tsk0,kwargs.tseps0,kwargs.tstarvar)).T
#    N.savetxt("profils_preproc",data,header=header)

#    header="uh k eps theta prod0 buyo0 dissip0 total0 prod3 buyo3 dissip3 total3 lmo Ri mut sigmat gradu gradtheta,pression,thetastarvar"
#    data=N.vstack((kwargs.uh,kwargs.ect,kwargs.eps,kwargs.theta,kwargs.prod0,kwargs.buyo0,kwargs.dissip0,kwargs.total0,kwargs.prod3,kwargs.buyo3,kwargs.dissip0,kwargs.total3,kwargs.lmo_variable,kwargs.Rif,kwargs.mut,kwargs.sigmat,kwargs.gradu,kwargs.gradtheta,kwargs.p,kwargs.tstarvar)).T
#    nom=os.path.dirname(os.path.abspath(kwargs.ficname))
#    N.savetxt(os.path.join(nom,"profils_preproc"),data,header=header)

    header="z sigmat prod0 buyo0 dissip0 total0\n%i"%len(kwargs.zTH)
    data=N.vstack((kwargs.zTH,kwargs.sigmat,kwargs.prod0,kwargs.buyo0,kwargs.dissip0,kwargs.total0)).T
    nom=os.path.dirname(os.path.abspath(kwargs.ficname))
    N.savetxt(os.path.join(nom,"profil_sigmat"),data,header=header,comments="")

    kwargs.comment = kwargs.verb()
    return(kwargs)

     #########################################################################

def prof_saturne_log (kwargs,corr=True,):
    """
    Profil log theorique cale pour la fermeture k-epsilon
    Remarque: la vitesse de friction ne depend pas de la hauteur.
    """
    lvars = ['uref','zref','Lmo','z0','T0','zTH','T','uh','zU','hlim','ect',\
        'eps','zmax','teta','u','v','nut','Cmu']
    k = 0.42
    gcp = 9.81 / 1005. # 0.0098
    kwargs.hlim = 999999.  #pas de hauteur de couche limite de pris en compte
    ustar0 = kwargs.uref*k/ log((kwargs.zref+kwargs.z0)/kwargs.z0)
    kwargs.ustar0 = ustar0
    kwargs.uh = ustar0 / k * N.log((kwargs.zU+kwargs.z0)/kwargs.z0)
    kwargs.ect = N.power(ustar0,2.)/N.sqrt(kwargs.Cmu) * \
                        N.ones_like(kwargs.zU)
    kwargs.eps = N.power(ustar0,3.)/k/ (kwargs.zU+kwargs.z0)
    kwargs.T = kwargs.T0 - gcp * kwargs.zTH
    # Determination des composantes  u et v
    kwargs.u,kwargs.v = meteo.ddff2uv(kwargs.teta, kwargs.uh)
    # Viscosite turbulente
    kwargs.nut = kwargs.Cmu * N.power(kwargs.ect,2.)/kwargs.eps
    #kwargs.H = N.zeros(len(kwargs.zTH))
    #return (T,H,uh,u,v,ect,eps,nut,ustar0,hlim)
    kwargs.comment = kwargs.verb()
    return(kwargs)
# ------------------------------------------------------------------------------
# - option CLS: reconstitutions a partir de valeurs a deux niveaux
# ------------------------------------------------------------------------------
def prof_saturne_cls (kwargs,corr=True, verbose=False):
    """
    Genere un profil selon la theorie de Monin-Obukhov a
    partir de mesures a 2 niveaux.
    """
    # Redefinition locale de fonctions de la VDI
    # pour estimation de la tke et dissipation
    def zi(Lmo,ustar,f=1.11e-4):
        mixing_height=vdi.ziVDI(ustar,Lmo,f)
        return mixing_height
    def wstar(ustar,Lmo,f=1.11e-4):
        _zi=zi(Lmo,ustar,f)
        _wstar=vdi.Wstar(ustar,_zi,Lmo)
        return _wstar
    def tke(z,Lmo,ustar,f=1.11e-4):
        _zi=zi(Lmo,ustar,f)
        _wstar=wstar(ustar,Lmo,f)
        _tke=vdi.tke(ustar,_wstar,z,_zi,Lmo)
        #print "tke: Lmo,ustar,zi,tke=",Lmo,ustar,_zi,_wstar,_tke
        return _tke
    def dissiptke(z,Lmo,ustar,f=1.11e-4):
        _zi=zi(Lmo,ustar,f)
        _wstar=wstar(ustar,Lmo,f)
        #print "dissipke: zi,wstar=",_zi,_wstar
        _dissip=vdi.dissiptke(ustar,z,_zi,_wstar,Lmo)
        return _dissip

    assert N.all(kwargs.zTH==kwargs.zU),"typeprofil CLS: les grilles zU zTH doivent etre identiques"

    if verbose:
       print "prof_saturne_cls:kwargs.zu1=",kwargs.zu1
       print "prof_saturne_cls:kwargs.zu2=",kwargs.zu2
       print "prof_saturne_cls:kwargs.zt1=",kwargs.zt1
       print "prof_saturne_cls:kwargs.zt2=",kwargs.zt2
       print "prof_saturne_cls:kwargs.u1=",kwargs.u1
       print "prof_saturne_cls:kwargs.u2=",kwargs.u2
       print "prof_saturne_cls:kwargs.t1=",kwargs.t1
       print "prof_saturne_cls:kwargs.t2=",kwargs.t2
       print "prof_saturne_cls:kwargs.hlim=",kwargs.hlim
       print "prof_saturne_cls:kwargs.forcing_lmo=",kwargs.forcing_lmo
       print "prof_saturne_cls:kwargs.forcing_us=",kwargs.forcing_us
       print "prof_saturne_cls:kwargs.forcing_ts=",kwargs.forcing_ts
    lmo,us,ts=None,None,None
    if kwargs.forcing_lmo:
       lmo=kwargs.Lmo
    if kwargs.forcing_us:
       us=kwargs.ustar0
    if kwargs.forcing_ts:
       ts=kwargs.tstar
    kwargs.Lmo,kwargs.ustar0,kwargs.tstar,qs,kwargs.zdep,kwargs.uh,theta_pro,kwargs.T,q_pro=\
             universal_functions.lmo_us_ts(
                                           u1=kwargs.u1,
                                           u2=kwargs.u2,
                                           t1=kwargs.t1,
                                           t2=kwargs.t2,
                                           zu1=kwargs.zu1,
                                           zu2=kwargs.zu2,
                                           zt1=kwargs.zt1,
                                           zt2=kwargs.zt2,
                                           z_pro=kwargs.zU,
                                           verbose=verbose,
                                           lmo=lmo,us=us,ts=ts,# if None ignored
                                           )
    if kwargs.corr: # raccord a un profil neutre au dessus de hlim
        print "*"*50
        print "if kwargs.corr: # raccord a un profil neutre au dessus de hlim"
        print "*"*50
        if kwargs.hlim<0:# ie. non initialisee (defaut=-9999)
           kwargs.hlim=zi(kwargs.Lmo,kwargs.ustar0,kwargs.f)
        # vitesses
        mask=kwargs.zU>kwargs.hlim
        if N.sum(mask)>0:# on depasse la couche limite
           u1,u2=kwargs.uh[N.logical_not(mask)][-2:]
           z1,z2=kwargs.zU[N.logical_not(mask)][-2:]
           A=(u2-u1)/N.log(z2/z1)
           B=u1
           kwargs.uh[mask]=B+A*N.log(kwargs.zU[mask]/z1)
        #  temperatures
        mask=kwargs.zTH>kwargs.hlim
        if N.sum(mask)>0:# on depasse la couche limite

           dT=theta_pro[mask][1]-\
              theta_pro[mask][0]
           dZ=kwargs.zTH[mask][1]-\
              kwargs.zTH[mask][0]
           gradient=dT/dZ*N.ones(theta_pro[mask].shape)
           decrease=N.arange(len(gradient))*1.
           decrease=decrease/decrease.max()
           decrease=1.-decrease
           gradient=decrease*gradient
           increment=gradient*dZ
           increment=N.cumsum(increment)
           increment=increment-increment[0]
           theta_pro[mask]=increment+theta_pro[mask][0]
           #raw_input(">> continuer ? ")

#MASK8CODE           T=theta_pro[N.logical_not(mask)][-1]
#MASK8CODE           theta_pro[mask]=T
           tempe_pro=universal_functions.theta2temp(theta_pro,kwargs.zTH,kwargs.pmer/100.)
           tempe_pro=tempe_pro-273.15
           kwargs.T=tempe_pro

    if verbose:
       print "kwargs[hlim]=",kwargs.hlim
    # masquage: en dessous de zdep les profils sont indefinis
    z_pro=kwargs.zU
    if verbose:
       print "kwargs[zdep]=",kwargs.zdep
       print "kwargs[hlim]=",kwargs.hlim
    try:
      z_low=z_pro[z_pro<=kwargs.zdep].max()
    except ValueError:
      z_low=z_pro.min()
    mask=z_pro>=z_low
    #
    kwargs.uh=kwargs.uh[mask]
    kwargs.uh=N.maximum(kwargs.uh,0.)
    kwargs.T=kwargs.T[mask]
    if verbose:
       print "theta,T"
       for th,t in zip(kwargs.T,theta_pro[mask]):
            print th,t
       print "len(H)",len(kwargs.H)
    kwargs.H=kwargs.H[mask]
    kwargs.Nc=kwargs.Nc[mask]
    z_pro=z_pro[mask]
    kwargs.zU=z_pro
    kwargs.zTH=kwargs.zU
    if verbose:
       print "z_pro=",z_pro[:]
    kwargs.ect=tke(z_pro,kwargs.Lmo,kwargs.ustar0,kwargs.f)
    kwargs.eps=dissiptke(z_pro,kwargs.Lmo,kwargs.ustar0,kwargs.f)
    kwargs.nut = kwargs.Cmu * N.power(kwargs.ect,2.)/kwargs.eps
    #
    kwargs.u,kwargs.v = meteo.ddff2uv(kwargs.teta, kwargs.uh)
    kwargs.comment = kwargs.verb(lvars=["Lmo","ustar0","tstar","zdep","zu1","zu2",
                                           "zt1","zt2","u1","u2","t1","t2",
                                          ])
    if kwargs.zdep>=z_pro.min():
       kwargs.zU=z_pro-z_pro[0]
    kwargs.zTH=kwargs.zU
    return kwargs
    #
#########################################################################
# Fonction de manipulations des fichiers meteo au format Code_Saturne
# definition des variables avec valeur par defaut, unite et definition
# remarque : les variables initialisees a 'None' doivent etre initialisees
# par l'utilisateur que ce soit 'manuellement' ou en automatique
# txt =  "asol=%d, Uref=%4.1f, zref=%4.1f, z0=%4.2f, T0=%4.1f, Lmo=%5.0f, angle=%3.0f, lat=%6.2e, zmin=%d, zmax=%d
#########################################################################
#
# on expose var_def pour y acceder sans devoir appeler la classe (creer une instance)
# Definition des variables intervenant dans la determination des donnees
# necessaires au fichier d'entree pour Saturne.
var_def = {
        "asol":(0.,"%d",float,"Altitude du sol [m]"),
        "uref":(0.,"%4.1f",float,"Vitesse du vent a l'altitude de reference [m/s]"),
        "zref":(10.,"%4.1f",float,"Altitude de la mesure de reference du vent [m]"),
        "ustar0":(0.,"%6.4e",float,"Vitesse de friction au sol [m/s]"),
        "tstar":(0.,"%6.4e",float,"echelle convective de temperature [K]"),
        "wstar0":(0.,"%6.4e",float,"Vitesse verticale convective [m/s]"),
        "z0": (0.03,"%4.2e",float,"Longueur de rugosite [m]"),
        "T0": (273.15+11.,"%4.1f",float,"Temperature a 2m [K]"),
        "Lmo": (None,"%9.3e",float,"Longueur de Monin-Obukhov [m]"),
        "Kmin": (-1e12,"%9.3e",float,"Diffusivite Turbulente minimale [m2/s]"),
        "teta": (270.,"%3.0f",float,"angle d'où vient le vent [degres]"),
        "lat": (48,"%6.4e",float,"Lattitude du lieu [degre decimaux]"),
        "zmin": (0.,"%4.1f",float,"Hauteur minimum de la grille [m]"),
        "zmax": (1000.,"%4.1f",float,"Hauteur maximum de la grille [m]"),
        "pasvert": (1.,"%4.1f",float,"Pas de la grille verticale   [m]"),
        "Cmu" : (0.09,"%5.3f",float,"Constante dite Cmu du modele k-epsilon"),
        "ficname": ("meteo","%s",str,"Nom du fichier meteo pour Code_Saturne"),
        "xpos": (0.0,"%6.4e",float,"Position selon X du profil dans le maillage [m]"),
        "ypos": (0.0,"%6.4e",float,"Position selon Y du profil dans le maillage [m]"),
        "pmer": (101325.,"%6.0f",float,"Pression au niveau de la mer (Pa]"),
        "zTH": (None,"%7.2f",N.ndarray,"Grille verticale pour temperature et humidite [m]"),
        "zU": (None,"%7.2f",N.ndarray,"Grille verticale pour les variables dynamique [m]"),
        "u": ([],"%4.1f",N.ndarray,"Composante est-ouest de la vitesse du vent [m/s]"),
        "v": ([],"%4.1f",N.ndarray,"Composante sud-nord de la vitesse du vent [m/s]"),
        "uh": ([],"%4.1f",N.ndarray,"Vitesse horizontale du vent [m/s]"),
        "ect": ([],"%6.4e",N.ndarray,"Energie cinetique turbulente [m2/s2]"),
        "eps": ([],"%6.4e",N.ndarray,"Dissipation [m2/s3]"),
        "nut": ([],"%6.4e",N.ndarray,"Viscosite turbulente"),
        "T": ([],"%4.1f",N.ndarray,"Temperature [K]"),
        "date": ((2012,355,13,0,0),"%s",str,"Date de la donnee [year,quantile, hour,minute,second]"),
        "f": (1.11e-4,"%6.4e",float,"Parametre de Coriolis"),
        "hlim": (-9999,"%9.3f",float,"Hauteur de la couche limite [m]"),
        "corr": (True,"%s",bool,"Indicateur de correction au-dessus de la couche limite"),
        "typeprofil": ("MO2","%s",str,"Type de profiles vertical a choisir parmi 'VDI', 'MO','MO2','LOG','CLS'"),
        "comment" : ("","%s",str,"Informations complementaires sur les conditions de generation d'un profil"),
        "louis":(False,"%s",bool,"application formules de Louis(1979) pour la TKE/EPS"),
        "Linf": (10,"%9.3e",float,"echelle de longueur pour les formules de Louis [m]"),
        "Tkemin": (-1e12,"%9.3e",float,"valeur minimale de la TKE [m2/s]"),
# pour option 'CLS'
# mesures du vent,temper a 2 niveaux
        "u1":(7.,"%4.1f",float,"Vitesse du vent a l'altitude 'z1' [m/s]"),
        "u2":(10.,"%4.1f",float,"Vitesse du vent a l'altitude 'z2' [m/s]"),
        "t1":(10.,"%4.1f",float,"temperature a l'altitude z1' [C]"),
        "t2":(9.5,"%4.1f",float,"temperature a l'altitude z2' [C]"),
        "zu1":(20.,"%4.1f",float,"altitude de mesure du vent 'zu1' [m]"),
        "zu2":(80.,"%4.1f",float,"altitude de mesure du vent 'zu2' [m]"),
        "zt1":(20.,"%4.1f",float,"altitude de mesure de la temperature 'zt1' [m]"),
        "zt2":(80.,"%4.1f",float,"altitude de mesure de la temperature 'zt2' [m]"),
        "forcing_lmo":(False,"%s",bool,"flag pour forcer la valeur de lmo dans les calculs de CLS",),
        "forcing_us":(False,"%s",bool,"flag pour forcer la valeur de ustar dans les calculs de CLS",),
        "forcing_ts":(False,"%s",bool,"flag pour forcer la valeur de tstar dans les calculs de CLS",),
    }

class Fic_meteo_saturne (object):
    """Classe regroupant les fonctions de gestions de profils meteo en entree
    Code_Saturne
    """
    def __init__ (self,**kwargs) :
        """
        Initialisation d'une instantiation de la classe consiste simplement
        a creer un dictionnaire avec les valeurs par defaut

        Si on souhaite reprendre la main redonner la(les) valeur(s) en arguments nommes
        Exemple:
        variables=Fic_meteo_saturne(pmer=101500.,ficname="/tmp/test_file.txt")
        """
        #print "entree dans Fic_meteo_saturne.__init__"
        self.var_def=dict(var_def)
        init_dict={}
        for k,v in self.var_def.items():
            init_dict[k]=v[0]
        init_dict.update(kwargs)
        self.__dict__.update(init_dict)
        #print "self.__dict__"
        #for k,v in self.__dict__.items():
        #    print k,v
        #print "sortie de Fic_meteo_saturne.__init__"
        #raw_input("?")


    def read_meteo(self,fp):
        """Lecture d'un fichier meteo Code_Saturne et graphiques identiques a ceux
        generes lors de la creation du fichier...
        """
        ll = fp.readlines()
        encore = 1      # indicateur d'etape
        comment = ""
        for l in ll:    # pour chaque ligne selon l'etape ...
            #print "line:%s"%(l,)
            #raw_input("press any key")
            if l[0] == '/': # en sautant les commentaires inutiles
                # toutefois on recupere les commentaires sur les conditions
                #   de generations du fichier
                if l[0:3] == '/C ':
                    comment += l[2:].strip()
                else: pass  #
            else:
                if encore == 1:
                    #[year,quantile,hour,minute,second] =
                    #       [int(i) for i in l.strip().split(',')]
                    date = [int(float(i)) for i in l.strip().split(',')]
                    encore +=1
                elif encore ==2:
                    xpos,ypos = [float(i) for i in l.split()]
                    encore +=1
                elif encore ==3:
                    pmer = float(l)
                    encore +=1
                elif encore ==4:
                    lzTH = int(l)
                    zTH = N.zeros((lzTH))
                    T  = N.zeros((lzTH))
                    H  = N.zeros((lzTH))
                    Nc  = N.zeros((lzTH))
                    i = 0
                    encore +=1
                elif encore ==5:
                    try:
                       [zTH[i],T[i],H[i],Nc[i]]= l.split()
                    except ValueError:
                       [zTH[i],T[i],H[i],]= l.split();Nc[i]=0.
                    T[i] += 273.15
                    i += 1
                    if i == lzTH:
                        encore +=1
                elif encore ==6:
                    lzU = int(l)
                    zU = N.zeros((lzU))
                    u = N.zeros((lzU))
                    v = N.zeros((lzU))
                    ect = N.zeros((lzU))
                    eps = N.zeros((lzU))
                    i = 0
                    encore +=1
                elif encore == 7:
                    [zU[i],u[i],v[i],ect[i], eps[i]] = l.split()
                    i += 1
                    if i == lzU: encore = 0
        variables=("date","xpos","ypos","pmer","zTH","T","H","zU","u","v","ect","eps","comment")
        for k in variables:
              self.__dict__[k] = eval(k)

    def write_meteo(self,fp=None,overwrite=False):
        """ Ecriture d'un fichier meteo Saturne v. 2.02
            fp: pointeur vers le fichier de sortie, en general c'est 'meteo'
            xpos,ypos: position du profil dans le maillage
            pmer: pression au niveau de la mer
            zTH: altitudes pour temperature et humidite
            T: temperature
            H: humidite relative en kg/kg
            Nc: nombre de gouttes en N/cm**3
            !!!! Attention zTH, T, H et Nc sont de meme taille !!!!
            zU: altitude pour le vent
            u: vitesse axe principal
            v: vitesse axe orthogonal au precedent
            ect: energie cinetique turbulente
            eps: dissipation
            !!!! Attention zU, u, v, ect et eps sont de meme taille !!!!
            txt: texte descriptif des conditions de determination des profils
        """
        header = """/ profil_meteo FILE
/---------------------------------------------------------
/ The format of the file is important and is the following:
/ --------------------------------------------------------
/ year (integer), quantile (integer), hour (integer), minute (integer),
/   second (dble prec) of the profile
/ location of the meteo profile in the domaine (x,y) (double precision)
/ sea level pressure (double precision)
/ temperature profile:
/ number of altitudes (integer)
/ alt.,temperature  in celcius,humidity kg/kg, nb of droplets n/cm**3 (double precision)
/ wind profile:
/ number of altitudes (integer)
/ alt.,u,v,ect,eps (double precision)
/ NO LINE AT THE END OF THE FILE
/ ---------------------------------------------------------
"""
        sep = "/ ---------------------------------------------------------\n"

        if fp is None:
           ok=( not os.path.exists(self.ficname) or (
               os.path.exists(self.ficname) and overwrite
              ))
           if ok:
              msg="write_meteo will write file '%s'"%(self.ficname,)
#              print msg
              fp=open(self.ficname,"wb")
           else:
             msg="write_meteo will not write file"
             print msg
             msg="self.ficname '%s' exists and overwrite is False"%(self.ficname,)
             print msg
             msg="call write_meteo with inexisting file or with overwrite=True"
             print msg
             raise ValueError

        fp.write(header)
        fp.write(sep + self.comment + sep)
        fp.write("/ year, quantile, hour, minute, second of the profile:\n")
        # one cannot switch consistently between the two dates descriptions
        try:
          year,quantile,hour,minute,second = self.date
        except ValueError:
          ymdhms=self.date
          year,month,day,hour,minute,second=ymdhms
          #ANCHOR
          d=datetime.date(year,month,day)
          d0=datetime.date(year,1,1)
          quantile=(d-d0).days+1
        fp.write(" %4d, %3d, %2d, %2d, %2d\n" % (year,quantile,hour,minute,second))
        fp.write("/ location of the meteo profile in the domaine (x,y):\n")
        fp.write(" %.12e  %.12e \n" % (self.xpos,self.ypos))
        fp.write("/ Sea level pressure \n")
        fp.write(" %.12e \n" % (self.pmer))
        fp.write("/ Temperature profile: number of altitudes,(alt.,T in celcius,H in kg/kg ,Nc in N/cm**3) \n")
        fp.write(" %3d \n" % len(self.zTH))
        if N.all(self.T>100):
         for i in xrange(len(self.T)):
             fp.write(' %.12e  %.12e  %.12e %.12e\n' % (self.zTH[i],\
                                    self.T[i]-273.15,self.H[i],self.Nc[i]) )
        else:
         for i in xrange(len(self.T)):
             fp.write(' %.12e  %.12e  %.12e %.12e\n' % (self.zTH[i],\
                                    self.T[i],self.H[i],self.Nc[i]) )
        fp.write("/ Wind profile: number of altitudes,(alt.,u,v,ect,eps) \n")
        fp.write(" %3d \n" % len(self.zU))
        for i in xrange(len(self.u)):
            fp.write(' %.12e  %.12e  %.12e  %.12e  %.12e\n' % \
                (self.zU[i],self.u[i],self.v[i],self.ect[i], self.eps[i]) )
        fp.flush()   # Forçage de l'ecriture disque

#123def cree_...
    def cree_profil(self):
        """Calcul du profil demande
        Si z=None alors la grille est defini sinon on prend le vecteur fourni
        Type de profil valides: VDI, MO, LOG,

        Calcul grille en z, f_coriolis, hlim, ustar0
        puis appel la fonction du profil souhaite
        """
        #=========================================================
        # Grille verticale
        #=========================================================

        if self.zU is None:
            z = grille_vert(self.zmin,self.zmax,self.asol,self.pasvert)
            self.zU = self.zTH = z  #grille identique recommande
        elif self.zTH is None:
             self.zTH=self.zU
        #maintenant les grilles sont definies
        if self.asol > 0. :
           #zz = [self.zU[i]- self.asol for i in range(len(self.zU))]
           zz=N.array(self.zU)-self.asol
           self.zU = zz
           #zz = [self.zTH[i]- self.asol for i in range(len(self.zTH))]
           zz=N.array(self.zTH)-self.asol
           self.zTH = zz
        if min(len(self.zU),len(self.zTH))<2:
           print "meteo_saturne.cree_profil: grille(s) verticale(s) trop courte(s)"
           print "meteo_saturne.cree_profil: zU et zTH doivent chacune avoir au moins 2 points"
           raise ValueError
        # Meme si Code_Saturne l'autorise, on prefere avoir la meme grille verticale
        # pour toutes les variables
        # zTH = zU = z
        # Parametre de Coriolis
        self.f =   2.* (2.*pi/86400.) * sin(radians(self.lat))
        # si non fournis: forcage de H et Nc a zero (compatibilite avec l'option dry_atm)
        try:
          self.H
        except AttributeError:
           self.H = N.zeros(N.array(self.zTH).shape)
        assert N.array(self.H).shape == N.array(self.zTH).shape
        try:
          self.Nc
        except AttributeError:
           self.Nc = N.zeros(N.array(self.zTH).shape)
        assert N.array(self.Nc).shape == N.array(self.zTH).shape
        #
        #=========================================================
        # Determination effective des profils meteo
        #=========================================================
        #
        if self.typeprofil == 'VDI':
            qq = prof_saturne_VDI (self,corr=self.corr,)
        elif self.typeprofil == 'MO':
            qq = prof_saturne_mo (self, corr=self.corr,)
        elif self.typeprofil == 'MO2':
            qq = prof_saturne_mo2 (self)
        elif self.typeprofil == 'LOG':
            qq = prof_saturne_log (self,corr=self.corr,)
        elif self.typeprofil == 'CLS':
            qq = prof_saturne_cls (self,corr=self.corr, verbose=False)
        else:
            print "meteo_saturne.cree_profil: typeprofil='%s' inconnu..."%(self.typeprofil,)
            raise ValueError
        #
        # apres generation des profils recalcul eventuel de ect,eps
        # par formules de Louis (1979)
        if self.louis:
           print "# calcul de TKE/EPS par formules de Louis (1979)"
           assert N.all( self.zTH==self.zU),"meteo_profile: TKE/EPS Louis exigent grilles zU et zTH identiques"
           theta_pro=universal_functions.temp2theta(self.T+273.15,self.zTH,self.pmer/100.)
           for it in zip(self.zTH,self.uh,theta_pro,):
               print "z,u,theta=%e %e %e"%it
           print "kmin=",self.Kmin
           print "tke_min=",self.Tkemin
           print "linf=",self.Linf
           print "ce=",N.sqrt(self.Cmu)
           self.ect,self.eps=tke_louis.tke_eps(self.uh,theta_pro,self.zTH,
                                                ce=N.sqrt(self.Cmu),
                                                kmin=self.Kmin,
                                                li=self.Linf,
                                                tke_min=self.Tkemin,
                                               )
        #
        # clipping TKE/EPS (dans tous les cas)
        #
#        print "FIXME : ici il faut modifier la facon de clipper"
#        ect=self.ect
#        diffus=self.Cmu*(ect**2)/self.eps
#        ect=N.maximum(ect,self.Tkemin)
#        diffus=N.maximum(diffus,self.Kmin)
#        eps=self.Cmu*(ect**2)/diffus
#        self.ect=ect
#        self.eps=eps
#        #
        # Recuperation eventuelle du decalage lie a 'asol'
        if self.asol > 0. :
           zz=N.array(self.zU)+self.asol
           self.zU=zz
           zz=N.array(self.zTH)+self.asol
           self.zTH=zz
######################
# fin de 'cree_profil'
######################

    def plot_vars(self,a,z,leg,pos,typerep='ok'):
        """
        Trace de graphiques elementaires pour une variable
        """
        #print pos,leg,typerep
        PL.subplot(pos)
        PL.plot(a,z,typerep)
        PL.xlabel(leg)
        PL.ylabel('z [m]')
        PL.grid()

    def graph_prof_saturne(self,graphname="ecran"):
        """
        Quelques graphiques de controle pour les principales variables
        calculees affichage a l'ecran.
        """
        _colors="bgrcmyk"
        colors=itertools.cycle(_colors)
        uh = [meteo.uv2ddff(self.u[i],self.v[i])[1] for i in range(len(self.u))]
        T= self.T
        nut = [self.Cmu*self.ect[i]**2/self.eps[i] for i in range(len(self.ect))]
        ect = self.ect
        eps = self.eps
        try:
          pres=self.p
          Rif=self.Rif
        except:
          pres=N.zeros_like(ect)
          Rif=N.zeros_like(ect)
#        prod1=self.prod1
#        prod2=self.prod2
        prod3=self.prod3
#        buyo1=self.buyo1
#        buyo2=self.buyo2
        buyo3=self.buyo3
#        dissip=self.dissip
#        total1=self.total1
#        total2=self.total2
        total3=self.total3

        prod0=self.prod0
        buyo0=self.buyo0
        dissip0=self.dissip0
        total0=self.total0
        lmo_variable=self.lmo_variable
        sigmat=self.sigmat


        #
        if N.any( self.T > 100. ):# absolute temperature
           corr_temp=0.
        else:# celsius
           corr_temp=273.15
        try:
          tpot=self.theta
        except:
          pres=universal_functions.phydro_laplace(self.zTH+self.z0,self.T,self.pmer,typet="t")
          tpot=universal_functions.temp2theta_propre(self.T,pres)
        #
        variables = [(uh,"Vitesse du vent [m/s]"),(T+corr_temp,'Temperature [K]'),\
            (nut,'Viscosite turbulente [m2/s]'),(ect,'Tke [m2/s2]'),\
            (eps,'Dissipation[m2/s3]'),(tpot,'Temperature Potentielle [K]'),(Rif,'Rif'),(lmo_variable,'lmo_variable'),((prod0,buyo0,dissip0,total0),'diagtke')]
        txt = "U=%4.1f Zref=%4.0f Lmo=%5d z0=%3.1f hlim=%5d" % \
            (self.uref,self.zref,self.Lmo,self.z0,self.hlim)
        # Grille reguliere
        f = PL.figure(figsize=(21,11.81))
        txt = "Fichier: "+ self.ficname
        f.text(.5,.95,txt,horizontalalignment='center')
        pos = 330
        for vals in variables:
            pos += 1
            color=colors.next()
            if type(vals[0])==tuple:
              for vv in vals[0]:
                try:
                  self.plot_vars(vv,self.zU,vals[1],pos,typerep=".-"+color)
                except:
                  self.plot_vars(vv,self.zdemi,vals[1],pos,typerep=".-"+color)
                color=colors.next()
            else:
              try:
                self.plot_vars(vals[0],self.zU,vals[1],pos,typerep=".-"+color)
              except ValueError:
                self.plot_vars(vals[0],self.zTH,vals[1],pos,typerep=".-"+color)
        """PL.figure()
        PL.plot(tpot,self.zU,'.')
        PL.figure()
        PL.plot(self.T,self.zU,'.')"""
        if graphname != "ecran" :  #creation d'un fichier
            PL.savefig(graphname,ndpi=600,)
        else:                   #Affichage a l'ecran
            PL.show()

    def verb(self,nbvl = 4,lvars=None):
        """
        Imprime les grandeurs caracteristiques principales du profil
        nbvl = nb de variables/ligne
        """
        if lvars is None:
           lvars =['uref','zref','ustar0','wstar0','z0','Lmo','T0','hlim',\
                'zmin','zmax','teta',\
                'Cmu','corr','lat','ficname','xpos','ypos',
                'pmer','f','typeprofil',]
           if self.typeprofil=="CLS":
              lvars=["Lmo","ustar0","tstar","zdep","hlim","zu1","zu2",
                     "zt1","zt2","u1","u2","t1","t2","typeprofil","ficname"]
        txt = "/C "
        i = nbvl
        for var in lvars:
            i -= 1
            try:
              fmt = var+" = "+self.var_def[var][1]+" ; "
            except:
              fmt = var+" = %.6e ; "
            txt += fmt %  (self.__dict__[var])
            if i == 0:
                txt+= '\n/C '
                i = nbvl
        txt += '\n'
        #print txt
        return (txt)

     #########################################################################
def gen_fic_met(**kwargs):
#    d_vars_new=Fic_meteo_saturne(typeprofil="CLS",zU=z,zTH=z,ficname="/tmp/ms_new_file_02.txt",t1=9.,t2=7.5,u1=9.,u2=10.,date=(2012,12,20,13,0))
    d_vars_new=Fic_meteo_saturne(**kwargs)
    d_vars_new.cree_profil()
    if kwargs.has_key("overwrite"):
       d_vars_new.write_meteo(overwrite=kwargs["overwrite"])
    else:
       d_vars_new.write_meteo()

def test(ttest):
    """Exemple d'usage des fonctions ... et test elementaires...
    """
    if ttest == 0  :    #lecture fichier meteo
        #test de lecture d'un fichier meteo de reference ...
        d_vars = Fic_meteo_saturne()
        d_vars.ficname = "fichiers_test/meteo_ref"
        #d_vars.ficname = "fichiers_test/mon_fichier_meteo_saturne_a_moi"
        fp = open(d_vars.ficname,'rb')
        d_vars.read_meteo(fp)
        fp.close()
        d_vars.verb()
        d_vars.graph_prof_saturne()

    elif ttest == 1:    # test ecriture
        d_vars = Fic_meteo_saturne()
        d_vars.hlim=800.
        #d_vars.graph_prof_saturne()
        d_vars.typeprofil='VDI'
        d_vars.z0 = 0.5
        d_vars.cree_profil()
        d_vars.comment = d_vars.verb()
        #d_vars.graph_prof_saturne()
        fp = open("fichiers_test/mon_fichier_meteo_saturne_a_moi","wb")
        d_vars.write_meteo(fp)
        fp.close()
    return(d_vars)

def main_test():
    print "Bonjour, ..."
    dd=test(1)
    dd=test(0)
    print "Salut."

# -------------------------------------------------------------------------
#
# -------------------------------------------------------------------------
usage = """  usage...
    Soit vous utilisez les fonctions elementaires dans votre propre script
    Soit vous fournissez en argument a l'appel de la fonciton les parametres
     que vous souhaitez differents des valeurs par defaut.

    Exemple:
    > ./meteo_saturne.py --write /tmp/ma_meteo --z0 0.5 --uref 7. --zref 120.
      --teta 270 --Lmo 900 --T0 293.15 --hlim 800

Les options au moins une des deux :
    --read  <nom_du_fichier> lit et realise un graphique a partir des donnees
             dans le fichier au format Saturne
    --write <nom_du_fichier> ecrit le profil dans le fichier
    --graph <nom de fichier ou "ecran"> Affiche un graphique des principales grandeurs

Les options complementaires
    --zU    <nom_de_fichier> contenant pour la grille verticale des variables dynamique
                soit une suite d'altitude de point de grille
                soit il s'agit d'un fichier 'meteo' existant dont on souhaite
                    reprendre la grille
    --zTH   <nom_de_fichier> contenant pour la grille verticale des variables
                    temperature et humidite
                soit une suite d'altitude de point de grille
                soit il s'agit d'un fichier 'meteo' existant dont on souhaite
                    reprendre la grille

Les autres options potentielles avec entre parenthesse les valeurs par defaut :
    --asol: (0.)        - Altitude du sol [m]
    --uref: (10.)       - Vitesse du vent a l'altitude de reference [m/s]
    --zref: (10.)       - Hauteur de la mesure de reference du vent [m]
    --z0:   (0.03)      - Longueur de rugosite [m]
    --T0:   (273.15 + 11.)  - Temperature a 2m [K]
    --Lmo:  (99999.)    - Longueur de Monin-Obukhov [m]
    --teta: (270.)      - angle d'ou vient le vent [degres]
    --lat:  (48.0)      - Latitude du lieu [degre decimaux]
    --zmin: (0.)        - Hauteur minimum de la grille [m]
    --zmax: (1000.)     - Hauteur maximum de la grille [m]
    --pasvert: (1.)     - Pas de la grille verticale   [m]
    --Cmu:  (0.03)      - Constante dite Cmu du modele k-epsilon
    --xpos: (0.0)       - Position selon X du profil dans le maillage [m]
    --ypos: (0.0)       - Position selon Y du profil dans le maillage [m]
    --pmer: (101325.)   - Pression au niveau de la mer (Pa]
    --date: ("30/11/2012 22:30:00") - Date de la donnee
    --f:    (1.04e-4)   - Parametre de Coriolis
    --hlim: (-9999)     - Hauteur de la couche limite [m]
                  la valeur negative par defaut indique qu'elle n'est pas definie
    --typeprofil: ("VDI")    - Type de profiles vertical a choisir parmi
                            'VDI', 'MO','MO2','LOG','CLS',
    --comment: ("")     - Informations complementaires sur les conditions de
                             generation d'un profil
    --corr  (False)     - acceptation (True) ou pas (FALSE) d'une correction
                            au-dessus de la couche limite (experimental)

    Pour typeprofil CLS:

   --u1 ( 7.0) Vitesse du vent a l'altitude 'zu1' [m/s]
   --u2 (10.0) Vitesse du vent a l'altitude 'zu2' [m/s]
   --t1 (10.0) temperature a l'altitude 'zt1' [C]
   --t2 ( 9.5) temperature a l'altitude 'zt2' [C]

   --zu1 (20.) niveau de mesure de u1 [m]
   --zu2 (80.) niveau de mesure de u2 [m]
   --zt1 (20.) niveau de mesure de t1 [m]
   --zt2 (80.) niveau de mesure de t2 [m]

    Pour TKE/EPS calcules par formules de Louis:

   --louis : flag pour activer l'option
   --Linf (10.0) une echelle de longueur

    """


def main():
    """Fonction d'interfacage en ligne de commande
    """
    import sys,getopt,os
    import datetime

    # getting the defaults from var_def
    scalars = {}
    for k, v in var_def.items():
        if v[2] in (float,str,bool):
           scalars[k+"="] = v[0]
    scalars["zU="] = None
    scalars["zTH="]= None

    #getting options from command line
    if len(sys.argv) <= 1 :
        print usage
    opts, args = getopt.getopt(sys.argv[1:],shortopts="",
                    longopts=["read=","write=","graph=","help","verbose",] + scalars.keys(),)
    opts = dict(opts)
    opts["--verbose"]=opts.has_key("--verbose")
    if opts.has_key("--help"):
       print usage
       sys.exit(0)
    read = opts.setdefault("--read", None)
    write = opts.setdefault("--write", None)
    graph = opts.setdefault("--graph", None)
    #
    # read and plot profiles
    #
    if read is not None:
       if not os.path.isfile(os.path.abspath(read)):
          raise ValueError, "read file '%s' inexistant"%(read,)
       d_vars = Fic_meteo_saturne()
       d_vars.ficname = read
       fp = open(d_vars.ficname,'rb')
       d_vars.read_meteo(fp)
       fp.close()
       d_vars.verb()
       try:
         d_vars.graph_prof_saturne('ecran')
       except:
         print "%s Error: could not plot '%s'"%(sys.argv[0],read,)
         raise
    #
    # write a file
    #
    if write is None and read is None:
       #print "write is None"
       #raw_input("press any key")
       write="meteo"
    if write is not None:
       if os.path.isfile(os.path.abspath(write)):
          ans = "y"#raw_input("write file '%s' to be overwritten:y(es) or n(o)?"%(write,))
          if ans.strip().lower().startswith("n"):
             print "%s:quitting without writing anything"%(sys.argv[0],)
             sys.exit(0)
#       print "%s will write to '%s'"%(sys.argv[0],write)
       d_vars = Fic_meteo_saturne()
       d_vars.ficname = write
       # all scalars (float,str) could be passed as args
#       print "opts.keys=",opts.keys()
       for k,v in var_def.items():
           opt_key="--"+k
           if "date" in opt_key:
                if opts.has_key(opt_key):
                    d = datetime.datetime.strptime(opts[opt_key],"%d/%m/%Y %H:%M:%S")
                    d_vars.date = (d.year,int(d.strftime("%j")),d.hour,d.minute,d.second)
                continue
           if "zU" in opt_key:continue
           if "zTH" in opt_key:continue
           if opts.has_key(opt_key):
              #print "opt_key=",opt_key
              #print "type(opts[opt_key])=",type(opts[opt_key])
              #print "opts[opt_key]=",opts[opt_key]
              try:
                  d_vars.__dict__[k] = eval(opts[opt_key])
              except:
                  d_vars.__dict__[k] = v[2](opts[opt_key])
              #print "type(d_vars.__dict__[%s])="%(k,),type(d_vars.__dict__[k])
              #print "d_vars.__dict__[%s]="%(k,),d_vars.__dict__[k]
              #raw_input(">> continuer ? ")
       # the 'date' had a special treatment
       # the grids need also a special treatment
       zU = opts.setdefault("--zU")
       zTH = opts.setdefault("--zTH")
       if zU is not None:
          print "zU=",zU
          try:
             # assuming zU is given in a flat file
             zU = PL.loadtxt(zU)
             d_vars.zU = zU
             d_vars.zmin = zU.min()
             d_vars.zmax = zU.max()
             if zTH is None:
                d_vars.zTH = zU
          except :
             try: # from an existing met file
               print "should read existant file %s"%(zU,)
               new_d=Fic_meteo_saturne()
               new_d.ficname=zU
               fp = open(new_d.ficname,'rb')
               new_d.read_meteo(fp)
               fp.close()
               print "new_d[zU]=",new_d.zU[:10]
               d_vars.zU=new_d.zU
               d_vars.zmin = d_vars.zU.min()
               d_vars.zmax = d_vars.zU.max()
               if zTH is None:
                  d_vars.zTH=new_d.zTH
             except:
               d_vars.zU = None
               print "reading zU from existant file failed"
               raise IOError,"reading zU from existant file failed"
       elif zTH is not None:
          try:
             # assuming zTH is given in a flat file
             zTH = PL.loadtxt(zTH)
             d_vars.zTH = zTH
             d_vars.zmin=zTH.min()
             d_vars.zmax=zTH.max()
             d_vars.zU = zTH
          except :
             try: # from an existing met file
               new_d=Fic_meteo_saturne()
               new_d.ficname=zTH
               fp = open(new_d.ficname,'rb')
               new_d.read_meteo(fp)
               fp.close()
               d_vars.zTH=new_d.zTH
               d_vars.zU=new_d.zU
               d_vars.zmin=zTH.min()
               d_vars.zmax=zTH.max()
             except:
               d_vars.zTH = None
               print "read zTH from existant file failed"
               raise IOError
       if d_vars.zU is not None:
          d_vars.zmin=N.maximum(d_vars.zmin,d_vars.zU.min())
          d_vars.zmax=N.minimum(d_vars.zmax,d_vars.zU.max())
       if d_vars.zTH is not None:
          d_vars.zmin=N.maximum(d_vars.zmin,d_vars.zTH.min())
          d_vars.zmax=N.minimum(d_vars.zmax,d_vars.zTH.max())
       d_vars.cree_profil()
       if graph is None:
          d_vars.graph_prof_saturne()
       d_vars.comment = d_vars.verb()
       fp = open(write,"wb")
       d_vars.write_meteo(fp)
       fp.close()
    if graph is not None:
        try:
            print "meteo_saturne: graph saved in '%s'"%(graph,)
            d_vars.graph_prof_saturne(graph)
        except:
            print "%s Error: could not plot '%s'"%(sys.argv[0],read,)
            raise


if __name__=="__main__":
#    print "./meteo_saturne.py: creation et affichage de profil meteo pour Code_Saturne"
    main()
#    print "A bientot."
