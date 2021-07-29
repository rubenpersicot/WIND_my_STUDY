#!/usr/bin/env python
# -*- coding: utf-8-*-
#
"""
Ensemble de fonctions basiques dans le domaine de la meteorologie.
En particulier pour les basses couches

Auteur E. GILBERT    5/2006-2013
Copyright EDF R&D 2013

Ce programme est fourni et diffuse "en l'etat" dans l'espoir qu'il sera 
utile, mais sans aucune garantie expresse ou tacite de quelque nature
que ce soit.
"""
__author__ = "Eric GILBERT"
__version__ = "$Revision: 1.1 $"
__date__ = "$Date: 2017/01/27 09:25:00 $"
__copyright__ = "Copyright (c) EDF SA 2012"
__license__ = "Non definie"
__all__=[ 'ddff2uv','uv2ddff','f_coriolis','uz_doury', 'uz_pasquill',
        'zi_P', 'zi_mahrt','zi_zil', 'press_alt', 'teta', 'atmstd','z0sea',
        'z0sea2', 'profMoninObukhov', 'profGryning',
        'classe_pasquill',
        'classes_pasquill',
    ]

#===============================================================
#from math import pi, sin, cos,asin,acos,tan,atan,degrees,radians,sqrt,exp,hypot,atan2, log
import numpy as N
import random

#========================================================
GRAV = 9.81
ROAIR = 1.22
#====================== Conversions ======================
def ddff2uv(dd,ff):
    """Conversion des parametres du vent
    dd en degre, ff en m/s, en sortie u et v en m/s
    Valable aussi bien pour dd,ff scalaires ou tableaux numpy
    """
    # anciennes fonctions: u,v  = ff*cos(radians(dd+90)) , -ff*sin(radians(dd+90))
    return(-ff*N.sin(N.radians(dd)), -ff*N.cos(N.radians(dd)))

def uv2ddff (u,v):
    """ Conversion des parametres du vent
    u et v en m/s dd en degre et ff en m/s
    Valable aussi bien pour u,v scalaires ou tableaux numpy
    """
    ff = N.hypot(u,v)
    dd = N.degrees(N.arctan2(-u,-v)) # ou -degrees(atan2(v,u))-90.
    dd = N.where(dd<=0., dd+360., dd)
    return (dd,ff)
#---------------------------------------------------------------------
def f_coriolis (lat):
    """Calcul du parametre de Coriolis
    f=2*sin(latitude)*<vitesse de rotation de la terre>
    cad 360° en 24 heures
    """
    return (2*N.sin(N.radians(N.abs(lat)))*N.radians(360./86400.))

#---------------------------------------------------------------------
def zi_P(classeP):
    """ Determination de la hauteur de melange en fonction de la classe de Pasquill
    ref.:Multipol selon A.Daganaud + coherent avec ISC3 sans calcul
    selon Siemens (EPR) param =(1800,1200, 800, 560, 320, 200)
    Nota : en situation stable il est choisi une hauteur importante parce que
    en terme de dispersion on peut dire qu'il n'y a pas de reflexion au sommet
    de la couche limite contrairement aux situations neutre ou instable
    """
    param =(1300.,1000., 1000., 800., 5000., 5000.)
    return (param[ classeP -1] )

def zi_mahrt(ustar,C=0.06,f=1.11e-4):
    """Hauteur de couche limite selon Mahrt et al 82
    Selon les auteurs C=0.2, 0.185, 0.06, 0.14, 0.07, 0.04
    """
    return (C*ustar/f)

def zi_zil(ustar,lmo,C=0.13,f=1.11e-4):
    """Hauteur de couche limite proposee par Zillinkevich cf. Garatt
    selon les auteurs C=0.7, 0.37, 0.43, ...
    cas stable Lmo > 0
    """
    return (C*N.power(ustar*lmo/f,0.5))

def zi_mixte(ustar,Lmo,f=1.11e-4):
    """ Version personnelle ...
    en stable version VDI soit Zillinkevich bornee
    en instable Marht aussi bornee
    """
    #zi = N.where(Lmo > 0,  N.max(250., N.min(800., 0.7*N.sqrt(ustar*Lmo/f))), N.min(zi_mahrt(ustar),1100.))
    if Lmo > 0 : zi =max(250., min(800., 0.7*N.sqrt(ustar*Lmo/f)))
    else : zi = min(zi_mahrt(ustar),1100.)
    return(zi)
#---------------------------------------------------------------------
#-
#---------------------------------------------------------------------
def press_alt(p, z1,z2,t1,t2,r=287.0,g=9.81):
    """ Determination de la pression a une altitude quelqconque
    par integration de l'equation de Laplace
    p en Pa, t en K, z en m
    r  =287. Joule/kg/Kelvin
    gravite = 9.81 m/s**2
    """
    return (p*N.exp(-2.*g*(z2-z1)/r/(t1+t2)))
# --------------------------------------------------------------
# -
# --------------------------------------------------------------
def temp2press(p0,z_or_dz,temp,g=9.81,rair=287.04):
    """ Integration verticale de l'eqs d'equilibre hydrostatique
        de l'atmosphere.
        p0: pression au niveau de depart en hectoPascals
        z_or_dz: pas vertical >0 en metres ou altitudes du profil
        temp : profil de temperature absolue en Kelvins
               on integre du niveau de depart a len(temp)*dz
               on suppose les valeurs donnees en 0,dz,2*dz, etc..
        temp peut aussi etre un tableau de profils; auquel cas la 
        derniere dimension correspondra aux z.
        Retour: un profil de pressions de meme dimensions que "temp"

    C'est une version "tableau" de press_alt qui oblige de faire une 
    boucle explicite (cf. meteo_saturne.py) si on veut un profil de pressions
    """
    phi=(g/rair)/N.array(temp)
    psi=N.zeros(phi.shape,dtype=phi.dtype)
    try: 
        z=N.array(z_or_dz)
        dz=z[...,1:]-z[...,:-1]
        psi[...,1:]=N.cumsum(phi[...,:-1]*dz,axis=-1)
    except:
        dz=N.array(z_or_dz)
        psi[...,1:]=N.cumsum(phi[...,:-1]*dz,axis=-1)
    return N.transpose(N.transpose(N.exp(-psi))*N.transpose(p0))
#---------------------------------------------------------------------
#-
#---------------------------------------------------------------------
def teta(t,p,p0=1.e+5,r=287.,cp=1005.):
    """Determination de la temperature potentielle
    en fonction de la temperature, et de la pression a l'altitude souhaitee
    pression en Pa, temperature en degre K
    Attention a r/cp... selon Stull r=287.04 et cp=1004.67
    dans Code_Saturne 
    r=287.0 J/kg/Kelvin 
    cp= 1005.0 Joule/kg/Kelvin
    Attention de donner p et p0 dans la meme unite.
    Par defaut p0=1e+5 est en Pascals donc p aussi.
    Si on veut des hPa faire p en hPa et p0=1000. 
    """
    rscp = r/cp
    return (t*N.power(p0/p,rscp))
#---------------------------------------------------------------------
#-
#---------------------------------------------------------------------
def lmoz0_SP(z0,cp):
    """determination de Lmo pour chaque classe de Pasquill en fonction de z0
    d'apres Seinfeld et Pandis 98 p.873 [ =a+b*log(z0) ]
    point milieu de classe ... discutable ...
    cp = classe de Pasquill
    """
    param=N.array(((-0.096,0.029),(-0.037, 0.029), (-0.002,0.018), (0,0),
            (0.004,-0.018),(0.035,-0.036)))
    a, b = N.take(param[cp-1],[0],axis=0), N.take(param[cp-1],[1],axis=0)
    Lmo = N.where(N.logical_or(cp<=0,cp>6),0,N.where(cp==4, 9999999.,
                1./(a+b*N.log10(z0))))
    return (Lmo)

def lmoz0_TNO (z0,cp):
    """ Determination de Lmo pour chaque classe de Pasquill en fonction de z0
    d'apres le YellowBook de TNO paragraphe 4.5.2.3 point milieu de classe ..."""
    param = N.array(((33.162,1117),(32.258,11.46),(51.787,1.324),(0,0),\
                (-48.330,1.262),(-31.325,19.36)))
    Ls, Zs = N.take(param[cp-1],[0],axis=0), N.take(param[cp-1],[1],axis=0)
    Lmo = N.where(N.logical_or(cp<=0,cp>6),0,N.where(cp==4, 9999999.,
                Ls/N.log10(z0/Zs)))
    return (Lmo)

def lmoz0_TaLuft (z0,lmo,cp=0):
    """correspondance Lmo / z0 d'apres Ta-Luft
    Si cp = 0 alors on cherche la classe
    Sinon on cherche Lmo pour la classe 'cp'
    >>>>> Version experimentale <<<<<<
    """
    paramz0 = (0.01, 0.02, 0.05, 0.1, 0.2, 0.5, 1.0, 1.5, 2.0,999.)
    paramcp = (6, 5, 4, 3, 2, 1)
    param = ((7, 9, 13, 17, 24, 40, 65, 90, 118, 118),
             (25, 31, 44, 60, 83, 139, 223, 310, 406, 406),
             (99999, 99999, 99999, 99999, 99999, 99999, 99999, 99999, 99999,99999),
             (-25, -32, -45, -60, -81, -130, -196, -260, -326, -326),
             (-10, -13, -19, -25, -34, -55, -83, -110, -137, -137),
             (-4, -5, -7, -10, -14, -22, -34, -45, -56, -56))
    i = 0
    while (z0 > paramz0[i]): i += 1
    if cp == 0 : #on cherche la classe ...
        j = 0
        if lmo > 0 :
            while lmo > param[j][i]and j<2: j += 1
        else :
            j = 3
            while lmo > param[j][i]and j<5: j += 1
        return (z0,lmo, 6-j)
    else : # on cherche Lmo
        return(z0,param[6-cp][i],cp)
#---------------------------------------------------------------------

def atmstd(altitude):
    """ Caracteristiques de l'atmosphere standard...
    [altitude*1000., zone(sur la verticale), tenperature, pression, densite, vitesse du son]
    Transcription en Python d'un programme du Web dont voici les commentaires :
    File:         atmos.c
    Author:       David E. Hall
    Date:         24 April 1996
    Description:  A quick and dirty atmosphere calculator based upon the
    module found in the ExtREME (Extendible Round Earth Missile Emulation)
    simulation (authored by your's truly as well).

    This function determines the atmospheric conditions at any given
    altitude.  Note: the routine is a translation of an old FORTRAN
    routine of unknown origin and thus I have no idea as to what is
    being referenced in the original notes listed below....
    This atmosphere model is after the ISO Standard atmosphere as
    documented in ref. no. ISO 2533-1975(E) which has a first edition
    date of 1975-05-15 and corrected and reprinted date of 1978-12-15.
    This atmosphere is identical with the ICAO and WMO Standard
    atmospheres from -2000 to 32000 meters.

    """
#--- physical constants
    EARTH_RAD =   6.3567668e6         #* earth radius (m)           */
    GRAVITY   =   -9.806655352        #* graviation accel (m/s2)    */
    R         =   287.05376255        #* gas constant for air       */
    RBAR      =   8314.510            #* universal gas constant     */
    PI        =   3.14159265358979324 #* pi                         */
    SEA_LEV_PRES = 101325.0            #* sea level pressure (Pa)    */
#*--- unit conversions */
    NMILES2KM   = 1.851999852
    FEET2METERS = 0.3048
    FEET2NMILES = 1.645788468e-4
    DEG2RAD     = 0.01745329252
    LBS2KG      = 0.4535999996
    SLUGS2KG    = 14.594
    LBS2NEWTONS = 4.44822
    PSI2PASCAL  = 6.8948e3
    KELVIN2RANK = 1.8

    Abreak = N.array((-2.0,11.0,20.0,32.0,47.0,52.0,61.0,79.0,88.74))
    Tnot = N.array((301.15,216.65,216.65,228.65,270.65,270.65,252.65,180.65,180.65))
    Tslope = N.array((-6.5,0.0,1.0,2.8,0.0,-2.0,-4.0,0.0,0.0))
    Pnot = N.array((127774.0, 22632.0,5475.87,868.014,110.906,59.002,18.208,1.03757,0.00))

    altitude = EARTH_RAD*altitude/(EARTH_RAD+altitude)/1000.
    zone = N.searchsorted(Abreak,altitude)-1
    dz = altitude - Abreak[zone]
    t = Tnot[zone]+Tslope[zone]*dz
    def f1(dz,zone,t) : # cas 1,4,7,8
        pression = Pnot[zone]*N.exp(GRAVITY*dz*1000./R/t)
        return(pression)
    def f2(dz,zone,t) : # autres cas
        x = 1. + Tslope[zone]*dz/Tnot[zone]
        y = GRAVITY * 1000. /Tslope[zone] /R
        pression = Pnot[zone] * N.power(x,y)
        return(pression)
    cas = [1,4,7,8]
    try:
        ftf = N.array([j in cas for j in zone])
    except:
        if zone in cas : ftf = N.array((True))
        else : ftf = N.array((False))
    pression = N.where (ftf, f1(dz,zone,t),f2(dz,zone,t))
    density = pression/R/t
    mach1 = 20.046796 * N.sqrt(t)
    return (altitude*1000., zone, t, pression, density,mach1)

#---------------------------------------------------------------------
def z0sea(ustar):
    """Calcul de la rugosite sur mer selon Charnock
    coef. = 0.0185 cf. [Wu 1985] Stull 88 : C=0.015 (Eq.7.4.1h)
    """
    zch, grav = 0.0185, 9.81 # zch est adimensionel
    return (zch*ustar*ustar/grav)

def z0sea2(u,z): # non vectorisee
    """ 
    Determination de z0sea sachant U(Z) avec l'hypothese d'un profil neutre
    procedure iterative a partir de z0=0.0001
    suggestion guide OMM
    """
    k, i, z0, z02, epsilon, nb = 0.4, 0, 0.0, 0.0001, 1.e-5, 100
    while( abs(z0-z02) > epsilon and i < nb ):
        z0 = z02
        ustar = u*k/N.log(z/z0)
        z02 = z0sea(ustar)
    if   i >= nb: z02 = -999.
    if z02 >= z : z02 = -999.
    return (z02)

#---------------------------------------------------------------------
def uz_doury (uref,zref,z,classe,z0):
    """ U en fonction de z lois de Doury en puissance
    uref = vitesse du vent a l'altitude zref
    u =   -       -  -   -     -      z
    classe de stabilite au sens de Doury (1 normale, 0 = faible)
    attention classe est repute est un entier ...
    z0 = hauteur de rugosite ici (<0.1 etendue d'eau, <0.7 non construit, >=0.7 construit)

    """
    # param=(dif. faible, dif. normale) fonction de z0
    param = ( (0.1,0.12,0.08),(0.7,0.4,0.25),(999.,0.64,0.4) )
    l = [param[i][0] for i in range(len(param))]
    i = N.where(z0 < l[0], 0, N.where(z0 < l[1], 1, 2))
    exposant = param[i][classe+1]
    return (uref*N.power(z/zref,exposant))
#===========================================================================
def classe_pasquill(dtdz,ff,as_char=False):
    """Determination de la classe de Pasquill d'apres
    le gradient thermique et la vitesse du vent
    cf. tableau VII p46 de Guide de sûrete AIEA n°50-SG-S3
    dtdz = gradient thermique en °C/m
    ff = vitesse du vent en m/s
    """
    #print dtdz, ff
    # definition des limite de classes...
    if as_char:
       i2c=dict(zip( range(1,7),["A","B","C","D","E","F"]))
    else:
       i2c=dict(zip( range(1,7),range(1,7)))
    param_u = (1., 2., 3., 5., 7., 99.)
    param_dtdz = (-1.5, -1.2, -0.9, -0.7, 0.0, 2.0, 50000)
    param = ((1,1,2,3,4,6,6),
             (1,2,2,3,4,6,6),
             (1,2,3,4,4,5,6),
             (2,2,3,4,4,4,5),
             (3,3,4,4,4,4,5),
             (4,4,4,4,4,4,4))
    if dtdz<-99 or ff<=0:
        raise ValueError
    else:
        u,i = 0, 0
        while (ff >= param_u[u]):  u = u + 1
        while (dtdz*100. > param_dtdz[i]):  i = i + 1
        return i2c[(param[u][i])]
#===========================================================================
# version "tableaux" (ie. acceptant des tableaux de valeurs en argument)
# de la meme fonction.
def classes_pasquill(

       ff,t_lower,t_upper,
       z_lower,z_upper,
       ff_upper=None,
       as_int=False,
                            ):

    """
    Retourne la classe de Pasquill correspondant a la situation meteo

    Arguments:
    ff : vitesse du vent (m/s) a ~ 10m 
    t_lower :temperature Celcius a z_lower(m) ~20m
    t_upper :temperature Celcius a z_upper(m) ~80m

    Arguments optionels:
    ff_upper : vitesse du vent a z_upper
               dans ce cas ff est suppose donne a z_lower
               et les deux seront interpoles a 10m.

    as_int: retourne 1,2,3,...,6 au lieu de A,B,C,...,F

    Tout les arguments peuvent etre scalaires ou tableaux numpy,
    et tout les tableau doivent avoir les memes dimensions.
    
    """
    ff=N.array(ff)
    # interpolation 10m
    if ff_upper is not None:
       #print "interpolating ff at 10m"
       ff_upper=N.array(ff_upper)
       assert N.all(ff_upper> 0.),"ff_upper<=0"
       assert N.all(ff_upper<100.),"ff_upper>=100"
# valeurs en dur 0.1m/s et 0.5m venant de HI-81-2014-02991-FR
# Synthese d'etudes concernant Flamanville-Habitabilite et acces site
       alpha=N.where( ff_upper>=ff, 
                      N.log(ff_upper/ff)/N.log(z_upper/z_lower),
                      N.log(ff/0.1)/N.log(z_lower/0.5),
                    )
       ff_10m=ff*(10./z_lower)**alpha
       #print "ff_10m",ff_10m
    else:# ff suppose defini a 10m
       ff_10m=ff
       #print "ff_10m",ff_10m
    t_lower=N.array(t_lower)
    t_upper=N.array(t_upper)
    z_lower=N.array(z_lower)
    z_upper=N.array(z_upper)
    assert N.all(z_lower<z_upper),"z_lower>=z_upper"
    assert N.all(ff> 0.),"ff<=0"
    assert N.all(ff<100.),"ff>=100"
    assert N.all(t_lower>-30),"t_lower<=-30"
    assert N.all(t_lower< 50),"t_lower>=50"
    assert N.all(t_upper>-30),"t_upper<=-30"
    assert N.all(t_upper< 50),"t_upper>=50"
    shapes=[it.shape for it in 
               [
                ff,t_lower,t_upper,
                z_lower,z_upper
               ]
             ]
    if ff_upper is not None:
       shapes.append(ff_upper.shape)
    set_of_shapes=set(shapes)
    if ff_upper is None:
       msg="""
          ****************************************
          Tout les tableaux non-scalaires doivent 
          avoir les meme dimensions.
          ****************************************
           shape(ff     )=%s
           shape(t_lower)=%s
           shape(t_upper)=%s
           shape(z_lower)=%s
           shape(z_upper)=%s"""%tuple( shapes )
    else:
       msg="""
          ****************************************
          Tout les tableaux non-scalaires doivent 
          avoir les meme dimensions.
          ****************************************
           shape(ff     )=%s
           shape(t_lower)=%s
           shape(t_upper)=%s
           shape(z_lower)=%s
           shape(z_upper)=%s
           shape(ff_upper)=%s"""%tuple( shapes )
    assert len(set_of_shapes)<=3,msg
    if (1,) not in set_of_shapes:
       assert len(set_of_shapes)<=2,msg
    if () not in set_of_shapes:
       assert len(set_of_shapes)<=2,msg
    the_length=1
    the_shape=(1,)
    for it in [ff,t_lower,t_upper,z_lower,z_upper,N.array(ff_upper)]:
        if it.shape not in [(),(1,)]:
           the_shape=it.shape
           the_length=len(N.ones(the_shape).flatten())
           break
    dtsdz=100.*(t_upper-t_lower)/(z_upper-z_lower)
    #print dtsdz
    def f(gradtmin,gradtmax,umin,umax):
        mask=dtsdz>gradtmin
        mask=N.logical_and(mask,dtsdz<=gradtmax)
        mask=N.logical_and(mask,ff_10m>=umin)
        mask=N.logical_and(mask,ff_10m<umax)
        return mask
    #Classe A
    classes=N.array(["Z"]*the_length)
    classes=N.reshape(classes,the_shape)
    classes=N.where( f(-1e12,-1.45,-1e12,3.),"A",classes)
    classes=N.where( f(-1e12,-1.15,-1e12,1.),"A",classes)
    classes=N.where( f(-1e12,-1.45,3.,5.),"B",classes)
    classes=N.where( f(-1.45,-1.15,1.,5.),"B",classes)
    classes=N.where( f(-1.15,-0.85,-1e12,2.),"B",classes)
    classes=N.where( f(-1e12,-1.15,5.,7.),"C",classes)
    classes=N.where( f(-1.15,-0.85,2.,5.),"C",classes)
    classes=N.where( f(-0.85,-0.65,-1e12,2.),"C",classes)
    classes=N.where( f(-1e12,1e12,7.,1e12),"D",classes)
    classes=N.where( f(-1.15,-0.85,5.,1e12),"D",classes)
    classes=N.where( f(-0.85,-0.65,2.,1e12),"D",classes)
    classes=N.where( f(-0.65,0.05,-1e12,1e12),"D",classes)
    classes=N.where( f(0.05,2.,3.,1e12),"D",classes)
    classes=N.where( f(0.05,2.,2.,3.),"E",classes)
    classes=N.where( f(2.,1e12,3.,7.),"E",classes)
    classes=N.where( f(0.05,2.,-1e12,2.),"F",classes)
    classes=N.where( f(2.,1e12,-1e12,3.),"F",classes)
    assert "Z" not in classes
    if as_int:
       def c2i(a):
           a=N.array(a)
           s=a.shape
           ints=N.zeros(s,dtype=int)
           ints=N.where(a=="A",1,
                 N.where(a=="B",2,
                  N.where(a=="C",3,
                   N.where(a=="D",4,
                    N.where(a=="E",5,
                     N.where(a=="F",6,0))))))
           return ints
       classes=c2i(classes) 
    if len(classes.flatten())==1: return classes[0]
    return classes
#===========================================================================

def uz_pasquill (uref, zref, z, classe,env='urbain'):
    """ determination de la vitesse du vent en altitude
    fonction du type d'environnement (urbain ou rural) selon ISC3vol2 p.21

    uref, zref : vitesse du vent a la hauteur de reference
    z hauteur(s) a considerer
    classe au sens de Pasquill de 1 a 6
    env : type de rugosite 'urbain' ou 'rural'
    """
    # d'abord pour rural puis urbain (urbain = Multipol)
    param = ((0.07, 0.07, 0.1, 0.15, 0.35, 0.55), \
             (0.15, 0.15, 0.2, 0.25, 0.3, 0.3) )
    if env == 'urbain' : i = 1
    else : i = 0
    return (uref*N.power(z/zref,param[i][classe-1]))

def uz_extrapol(z,u1,u2,z1,z2):
    """Determination du vent a 10m en fonction de 2 valeurs sur la verticale
    calcul en 2 temps:
    1/  determination de l'exposant de u2=u1(z2/z1)^^alpha
    puis calcul de U(z)
    """
    alpha = (N.log(u2)-N.log(u1))/ (N.log(z2)-N.log(z1))
    return (u1*N.power(z/z1,alpha))

def profMoninObukhov(us,z,z0,L,Llimite=500.,k=0.4):
    """ Profil de vitesse dans la CLA selon la theorie de Monin-Obukhov
    COST-710
    us: vitesse de frottement
    z: altitude
    z0: rugosite
    L: Longueur de Monin-Obukhov
    Llimite = valeur limite de la neutralite
    """
    X = N.power(1.-16.*z/L,1./4.)
    cond1 = N.abs(L) > Llimite
    cond2 = (1-cond1) & (L < 0)
    cond3 = (1-cond1) & (1-cond2) & (L > 0)
    cases = cond2 + 2*cond3
    psi = N.choose(cases, [0., \
        N.log((1.+ N.power(X,2.))/2.*N.power((1.+X)/2.,2))-2.*N.arctan(X)+3.14/2., \
        -5.*z/L] )
    return us/k*(N.log(z/z0)-psi)

#---------------------------------------------------------------------
def profGryning(u_star10m,z,zi,z0,L,k=0.4,f=1.081e-4):
    """ Profil de vitesse de Gryning (2007) (pour alpha=1)
    u_star10m: vitesse de frottement a 10m
    zi: hauteur de couche limite
    z0: rugosite
    L: Longueur de Monin-Obukhov
    z: vecteur altitude
    """
    u_fz = u_star10m/(f*z0)
    u_fL = u_star10m/(f*L)
    mu = zi/L
    err = 0
    Lmbl = 0
    if abs(L) >= 500.: # 'neutre'
        Lmbl = u_star10m/(f*(-2.*N.log(u_fz)+55.))
        uth = u_star10m/k*(N.log(z/z0)+z/Lmbl-z/zi*(z/(2.*Lmbl)))
    elif L<500. and L>0.: # 'stable'
        Lmbl = u_star10m/(f*(-2.*N.log(u_fz)+55.)*N.exp(-u_fL**2/400.))
        uth = u_star10m/k*(N.log(z/z0)+z/Lmbl-z/zi*(z/(2.*Lmbl))+4.7*z/L*(1.-z/(2.*zi)))
    elif L<0. and L>-500.: # 'instable'
        try:
            Lmbl = u_star10m/(f*(-2.*N.log(u_fz)+55.)*N.exp((-u_fL**2.)/400.))
        except:
            Lmbl = 1.e5
            #raise ValueError,"Une division par 0 dans l'expression de Lmbl est survenue"
            err = 1
        x = (1.-12.*z/L)**(1./3.)
        Psiz = 3./2.*N.log((1.+x+x**2.)/3.)-N.sqrt(3.)* \
                N.arctan((1.+2.*x)/N.sqrt(3.))+3.14/N.sqrt(3.)
        uth = u_star10m/k*(N.log(z/z0)-Psiz+z/Lmbl-z/zi*(z/(2.*Lmbl)))
    else:
        raise ValueError,"L invalid value"
    return uth

#========================== Tests ... ===============================
def test():
    """aleatoire ...
    """
    print "Quelque resultats de tests sur des valeurs aleatoires..."
    cl = N.random.randint(1,7)
    z = N.arange(0,550,50.)[1:].tolist()
    z.insert(0,10.)
    z = N.array((z))
    dd = N.random.randint(0,360,size=100)
    ff = N.random.lognormal(1.7,0.9,size=100)
    uref, zref, z0 = N.mean(ff), 10., 0.5
    lat = 48.0
    print "Parametre de Coriolis pour la lat.=",lat," f = ",f_coriolis(lat)
    print " Quelle Lmo pour quelle classe sachant z0=",z0
    for cp in range(1,7):
        print "Classe=",cp, "S.P.=",lmoz0_SP(z0,cp),"TNO=",lmoz0_TNO (z0,cp)

    u,v = ddff2uv(dd,ff)
    dd2, ff2 = uv2ddff(u,v)
    a = N.max(N.max(dd-dd2),N.max(ff-ff2))
    print "Erreur maximale de conversion entre (dd,ff) et (u,v) = ",a

    print "Pour la classe de Pasquill (1=A instable - 6=F stable) = ",cl
    print "Hauteur de couche limite (Hlim) selon Multipol =",zi_P(cl)
    for cas in (0,1):
        if cas == 0:
            Lmo = lmoz0_SP(z0,cl)
            print "Lmo determine selon Seinfeld et Pandis"
        elif cas == 1 :
            Lmo = lmoz0_TNO(z0,cl)
            print "Lmo determine selon Yellow-Book de TNO"
        print "\tLmo deduit pour cette classe = ",Lmo
        ustar = uref**2 / profMoninObukhov(uref,10.,z0,Lmo,Llimite=500.,k=0.4)
        print "\turef= ",uref, "pour zref = 10m et u*=",ustar
        print "\tHlim selon Mahrt si u* = 0.5 =",zi_mahrt(ustar)
        if Lmo > 0 : print "\tHlim selon Zillinkevich = ",zi_zil(ustar,Lmo)
        print "\tHlim proposee par moi-meme = ",zi_mixte(ustar,Lmo)

        print "\tProfils verticaux ... conditions pour z0 = ",z0," m"
        if cl > 4 : cld = 0
        else : cld = 1
        ud = uz_doury (uref,zref,z,cld,z0)
        up = uz_pasquill (uref, zref, z, cl,env='urbain')
        umo = profMoninObukhov(ustar,z,z0,Lmo,Llimite=500.,k=0.4)
        #ug = profGryning(ustar,z,zi_mixte(ustar,Lmo),z0,Lmo,k=0.4,f=1.081e-4)
        zi = zi_mahrt(ustar,f=1.081e-4)
        if Lmo > 0. : zi = zi_zil(ustar,Lmo)
        ug = profGryning(ustar,z,zi,z0,Lmo,k=0.4,f=1.081e-4)
        txt = "\tHauteur; Doury; Pasquill; MoninObukhov; Gryning"
        print txt
        txt = ["\t %3d; %4.1f; %4.1f; %4.1f, %4.1f" % \
            (z[i],ud[i],up[i],umo[i],ug[i]) for i in range(len(z))]
        for l in txt: print l
        fig=PL.figure()
        PL.plot(ud,z,'d-',label="Doury")
        PL.plot(up,z,'x-',label="Pasquill")
        PL.plot(umo,z,'v-',label="Monin-Obhukov")
        PL.plot(ug,z,'o-',label="Gryning")
        txt="Lmo=",Lmo,"zi=",zi
        PL.title(txt)
        PL.legend(loc="best")
        PL.grid()

        fig=PL.figure()
        PL.semilogy(ud,z,'d-',label="Doury")
        PL.semilogy(up,z,'x-',label="Pasquill")
        PL.semilogy(umo,z,'v-',label="Monin-Obhukov")
        PL.semilogy(ug,z,'o-',label="Gryning")
        txt="Lmo=",Lmo,"zi=",zi
        PL.title(txt)
        PL.legend(loc="best")
        PL.grid()
        PL.show()


if __name__=="__main__":
    print "Bonjour, ..."
    import pylab as PL

    #test()
    zu1,zu2 = 20.,80.
    zu1,zu2 = 2.,80.
    zt1, zt2 = 2.,80.
    u1,u2 = 7.6, 12.22 #12.5, 21.3 # 2.,10.
    #T1,T2,q1,q2=273.15+15.13, 273.15+27.52,0., 0.
    T1,T2,q1,q2=273.15+4.92, 273.15+0.89,0., 0.
    Z = [1.,2., 10., 20., 50.,80.,100.,200.]
    #U,TETA,Lmo,ustar = profil_Louis_2niveaux(Z,zu1,zu2,zt1,zt2,u1,u2,T1,T2,q1,q2)

    # Methode iterative basee sur les formules de la VDI a savoir celles de Randerson avec modif en stable


    # les constantes
    g, kapa, at = 9.81, 0.4, 1.0 # /0.7  # gravite, cste de Von Karman, 1/nb de Prandt turbulent
    rair, rscp, p0 = 287.04, 0.286, 100000.  # masse vol. de l'air, R/Cp,
    #  Pref pour calcul de teta
    psol = 101315.  # pression au sol
    # calcul de base sur les donnees d'entree
    dzu, dzqT, du, dT, dq, Tm = zu2-zu1, zt2-zt1, u2-u1, T2-T1, q2-q1, (T2+T1)/2.
    if du <= 0 : # Erreur vent plus fort en bas qu'en haut
        raise ValueError," Le vent doit etre plus fort en haut qu'en bas ..."
    # Calcul pression au niveau de mesures de temperature
    # hypothese Psol pour le premier niveau de temperature
    pzt1 = psol
    # pour le suivant calcul par integration de l'equation de Laplace
    pzt2 = pzt1*N.exp(-g*(dzqT)/(rair*Tm))
    # calcul des temperatures potentielles
    teta1 = T1*(p0/pzt1)**rscp
    teta2 = T2*(p0/pzt2)**rscp
    dteta = teta2 - teta1

    dtetav = dteta + 0.608*Tm*dq
    # Boucle de recherche de Lmo et ustar
    #initialisation
    Lmo0, ustar0 = dtetav, u1/10.
    encore, nblim, nb, epsilon = True, 50, 0, 1.e-6
    while encore :
        nb += 1
        Lmo, ustar = Lmo0, ustar0
        if Lmo < 0.:    #cas instable
            b = 15
            phi1 = (1.-b*zu1/Lmo)**0.25
            phi2 = (1.-b*zu2/Lmo)**0.25
            t1 = N.log(zu2/zu1)
            t2 = - 2.*N.log((1+phi2)/(1+phi1))
            t3 = -N.log((1+phi2**2)/(1+phi1**2))
            t4 =  2.*(N.arctan(phi2)-N.arctan(phi1))
            PHIm = t1+t2+t3+t4
        elif Lmo > 0. and Lmo < 0.5:  #cas faiblement stable
            PHIm = N.log(zu2/zu1) + 5*(zu2-zu1)/Lmo
        elif (Lmo >= 0.5 and Lmo <10.) :  # cas un peu plus stable
            PHIm = 8.*N.log(2.*zu2/Lmo) + 4.25/zu2*Lmo - 0.5/zu2/zu2*Lmo*Lmo -N.log(2.*zu1/Lmo)\
                    -5.*zu1/Lmo -4.
        elif Lmo >= 10. :   # cas tres stable
            PHIm = 0.7585*zu2/Lmo + 8*N.log(20.) -11.165 -N.log(2.*zu1/Lmo) - 5*zu1/Lmo
        else :  #cas non  acceable
            print "Lmo =",Lmo," Pas normal ..."
        #
        if Lmo < 0. :   #cas instable
            a, b = 0.74, 9.
            phi1 = N.sqrt(1.-b*zu1/Lmo)
            phi2 = N.sqrt(1.-b*zu2/Lmo)
            PHIh = a*(N.log(zt2/zt1)-2.*N.log((1.+phi2)/(1.+phi1)))
        elif Lmo > 0.:  #cas stable
            a, b = 0.74, 4.7
            PHIh = a*N.log(zt2/zt1) + b* (zt2-zt1)/Lmo
        else :  #cas non  acceable
            print "Lmo =",Lmo," Pas normal ..."
        #
        Lmo = du*du*PHIh / (g/Tm*PHIm*PHIm*dtetav)
        # selon equation 5
        ustar = kapa/PHIm*du
        # Test de convergence
        if abs(ustar-ustar0) < epsilon or nb > nblim :
            encore = False
        Lmo0, ustar0 = Lmo, ustar
    print "Lmo, ustar,nb", Lmo, ustar, nb

    import VDI
    U = [VDI.prof_u(ustar, z, Lmo, 0.03) for z in Z]
    TETA = [VDI.prof_T (T1,ustar, z, Lmo, zt1 ) for z in Z]

    print "Z",Z
    print "u",U
    print "teta",TETA





    print "salut"
