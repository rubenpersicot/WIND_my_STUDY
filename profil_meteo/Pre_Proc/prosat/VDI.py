#!/usr/bin/env python
# -*- coding: utf-8-*-
#
"""
Programmation des fonctions elementaires proposees dans la VDI 3783 part 8.
Pour comprendre les fonctions se reporter au document de reference cite !

Attention : les profils au-dessus de la hauteur de couche limite peuvent etre faux

Auteur E. GILBERT    5/2011
2/2013  prise en compte modification de D. Wendum
8/2013  prise en compte, par defaut, des recommendations suite au test sur data de Hambourg
    a savoir pour les ecarts-type de vitesse remplacer exp(-z/zi) par exp(-0.3*z/zi)
    cf.: _corr
Copyright EDF R&D 2013
Ce programme est fourni et diffuse "en l'etat" dans l'espoir qu'il sera 
utile, mais sans aucune garantie expresse ou tacite de quelque nature
que ce soit.
"""
__author__ = "Eric GILBERT"
__version__ = "$Revision: 1.0 $"
__date__ = "$Date: 2013/10/15 10:00:00 $"
__copyright__ = "Copyright (c) EDF SA 2012"
__license__ = "Non definie"
__all__=[ 'prof_u','hlim','sigxyz', 'sigu','sigv', 'sigw', 'Wstar', 'Wstar0',
     'Tli','tke','dissiptke','turb_diff', 'prof_T', 'ziVDI']
   
#=====================================================================
import numpy 
from numpy import exp,sqrt,log
from numpy import arctan as atan
from numpy import power as pow
#
#---------------------------------------------------------------------
ka = 0.4    # constante de von Karman
#---------------------------------------------------------------------
_corr = True #Par defaut la valeur est True...
#---------------------------------------------------------------------

def prof_u(ustar, z, Lmo, z0 ):
    """Eq. 27 
    Les valeurs minimales de abs(Lmo) est bornee a 1.0
    car sinon U peut etre negatif !
    Toutefois on suppose toujours Lmo != 0 ...
    """
    Lmo = numpy.where(abs(Lmo)<1.,Lmo/abs(Lmo),Lmo)
    X = lambda lz=z: pow((1. - 15.*lz/Lmo),-1./4.) #Note perso : ici j'ai modifie le signe de l'exposant. Il me semble qu'il etait mauvais
    def f1(z):  #Lmo <0
        return ustar/ka* (log(z/z0)-2*log((1+X(z))/(1+X(z0))) -\
                log((1+X(z)**2)/(1+X(z0)**2)) +\
                2 * atan(X(z)) - 2 * atan(X(z0)))
    def f2(z): return 0.*z
    def f3(z):  # z/Lmo<0.5 
        return ustar/ka*(log(z/z0) + 5.*(z-z0)/Lmo)
    def f4(z): # z/Lmo <10.
        return ustar/ka *(8.*log(2.*z/Lmo)+4.25*Lmo/z - 0.5*Lmo*Lmo/z/z -\
                log(2.*z0/Lmo) - 5.*z0/Lmo - 4)
    def f5(z): # z/Lmo > 10.
        return ustar/ka*(0.7585*z/Lmo+8*log(20) - 11.165 - log(2*z0/Lmo) -\
                5*z0/Lmo)
    cond1 = z/Lmo < 0
    cond2 = (1-cond1) & (z <= z0)
    cond3 = (1-cond1) & (1-cond2) & (z/Lmo<0.5)
    cond4 = (1-cond1) & (1-cond2) & (1-cond3) & (z/Lmo<10.)
    cond5 = (1-cond1) & (1-cond2) & (1-cond3) & (1-cond4)
    cases = cond2 + 2*cond3 + 3*cond4 + 4*cond5
    return numpy.choose(cases,[f1(z),f2(z),f3(z),f4(z),f5(z)])
    
def hlim(ustar, Lmo, f = 1.11e-4):
    """Eq. 31"""
    return numpy.where( Lmo>0, max(250.0,min(800.0, 0.7*sqrt(ustar* Lmo/f))),
                               1100.0)

def sigxyz (t,siguvw,Txyz):
    """Eq. 32 """
    return (siguvw*t/sqrt(1+0.5*t/Txyz))

def sigu(ustar, wstar, z, zi, Lmo):
    """Eq. 35 & 38 """
    #print "sigu:ustar,wstar,zi,lmo=",ustar,wstar,zi,Lmo
    a = numpy.where(Lmo < 0., pow((2.4*ustar)**3. + (0.59*wstar)**3,1./3.),
                              2.4 * ustar)
    if _corr : return (a * exp(-0.3*z/zi))
    else: return (a * exp(-z/zi))

def sigv(ustar, wstar, z, zi, Lmo):
    """Eq. 36 & 39 """
    #print "sigv:ustar,wstar,zi,lmo=",ustar,wstar,zi,Lmo
    if _corr : 
        a = numpy.where(Lmo < 0., pow((2.0*ustar)**3. + (0.59*wstar)**3,1./3.),
                             2.0 * ustar)
        return (a * exp(-0.3*z/zi))
    else : 
        a = numpy.where(Lmo < 0., pow((1.8*ustar)**3. + (0.59*wstar)**3,1./3.),
                             1.8 * ustar)
        return (a * exp(-z/zi))

def sigw(ustar, wstar, z, zi, Lmo):
    """Eq. 37 & 40 """
    #Attention si z > zi... 'a' peut etre negatif ...
    #alors on utilise une valeur minimale
    #print "sigw:ustar,wstar,zi,lmo=",ustar,wstar,zi,Lmo
    a = (pow(1.3*ustar*exp(-z/zi),3.)
        + pow(1.3*pow(z/zi,1./3.)*(1-0.8*z/zi)*wstar,3.))
    a = numpy.where(a>0, pow(a,1./3.), 0.01)
    if _corr :return numpy.where(Lmo<0.,a,1.3*ustar*exp(-0.3*z/zi))
    else : return numpy.where(Lmo<0.,a,1.3*ustar*exp(-z/zi))

def Wstar(ustar,zi,Lmo):
    """Eq. 13 et 16 combinee """
    return numpy.where(Lmo<0., ustar*pow(-zi/ka/Lmo,1./3.), 0.)

def Wstar0(wT,Teta,zi,g=9.81):
    """Eq. 13 pour situation instable a neutre """
    return (pow(g/Teta*wT*zi,1./3.))

def Tli(siguvw,eps):
    """Eq. 41  - C0 = 5.7"""
    return (2*siguvw*siguvw/5.7/eps)

def tke(ustar,wstar,z,zi,Lmo):
    """ect eq.6 """
    return ( 0.5 * (sigu(ustar,wstar,z,zi,Lmo)**2 + \
            sigv(ustar,wstar,z,zi,Lmo)**2 + \
            sigw(ustar,wstar,z,zi,Lmo)**2))

def dissiptke(ustar, z, zi, wstar,Lmo):
    """Eq. 42 & 43 # eps """
    return numpy.where( Lmo < 0. , # condition 
        numpy.maximum( ( ustar**3./0.4/z*((1-z/zi)**2 + 2.5*0.4*z/zi)
                        +  wstar**3/zi*(1.5-1.3*(z/zi)**(1./3.))),
                           ustar**3/0.4/z ),# condition True 
        (ustar**3/0.4/z*(1+4*z/Lmo))) # condition False

def turb_diff(siguvw,Txyz):
    """Eq. 44 & 45 & 46 """
    return (siguvw**2*Txyz)
    
def prof_T (T0,ustar, z, Lmo, z0 ):
    """ Eq. 22 et 24 apres integration et considerant l'equilibre hydrostatique
    attention T0 en degre K
    """
    g = 9.81
    gcp = g / 1005.    #[K/m] 
    cond1 = Lmo==0.
    cond2 = (1-cond1) & (z/Lmo<0)
    cond3 = (1-cond1) & (1-cond2) & (z/Lmo>0)
    cond4 = (1-cond1) & (1-cond2) & (1-cond3)
    cases = cond2 + 2*cond3 + 3*cond4
    def y(h):
        return 0.74*sqrt(1.-9.*h/Lmo)
    def A2(hh):
        #return 0.74*log(z/z0)-2.*log((1+y(z))/2.)
        return 0.74*(log(hh/z0)-2.*log((1+y(hh))/(1+y(z0))))
    def A3(z):
        return 0.74*log(z/z0)+(5.*z/Lmo)
    return numpy.choose(cases,[0.*z, 
                               T0-gcp*z+(ustar**2)/(0.4*0.4*g*Lmo/(T0))*A2(z),
                               T0-gcp*z+(ustar**2)/(0.4*0.4*g*Lmo/(T0))*A3(z),
                               T0*(1.+z*0.)])
    
def ziVDI(ustar, Lmo, f=1.11e-4):
    """Estimation de la hauteur de melange selon recommendation VDIxxx 
    aussi presente dans la TaLuft
    f est la constante de coriolis
    """
    return numpy.where( Lmo>0, max(250.0,min(800.0, 0.7*sqrt(ustar* Lmo/f))),
                               1100.0)
                               
#---------------------------------------------------------------------
# Complement pour validation 
#---------------------------------------------------------------------
    
def test_vdi():
    """ Reproduction des figures de la VDI ..."""
    # Pour tracer des courbes de validation ...
    import pylab as pl
    z0 = 1.5
    T0 = 11.0 + 273.15
    # parametres pour 3 cas (stable, neutre instable) les parametres
    #  u10, us, Lmo, zi
    param = ((2, 0.396, 350, 780), (3,0.632,99999,800),(2,0.453,-190,1100))
    tt = ("stable","neutre","instable")
    vz = numpy.arange(0.,1000.,10.)[1:]
    #
    pl.figure()
    pu=[]
    for l in range(3):
        us, Lmo = param[l][1], param[l][2]
        #pu.append([prof_u(us, z, Lmo, z0 ) for z in vz])
        pu.append(prof_u(us, vz, Lmo, z0 ))
        pl.plot(pu[l],vz,label=tt[l])
    pl.legend(loc="lower right")
    pl.grid()
    pl.title("profil U")
    #
    pl.figure()
    su=[]
    for l in range(3):
        us, Lmo, zi= param[l][1], param[l][2],param[l][3]
        wstar = Wstar(us,zi,Lmo)
        su.append( sigu(us, wstar, vz, zi, Lmo) )
        pl.plot(su[l],vz,label=tt[l])
    pl.legend(loc="center right")
    pl.grid()
    pl.title("profil sigma(U)")
    #
    pl.figure()
    Tu=[]
    for l in range(3):
        us, Lmo, zi= param[l][1], param[l][2],param[l][3]
        wstar = Wstar(us,zi,Lmo)
        Tu.append( Tli(sigu(us, wstar, vz, zi, Lmo), \
                   dissiptke(us, vz, zi, wstar,Lmo)) )
        pl.plot(Tu[l],vz,label=tt[l])
    pl.legend(loc="center right")
    pl.grid()
    pl.title("Tlx")
    #
    pl.figure()
    eps=[]
    for l in range(3):
        us, Lmo, zi= param[l][1], param[l][2],param[l][3]
        wstar = Wstar(us,zi,Lmo)
        eps.append( dissiptke(us, vz, zi, wstar,Lmo) )
        pl.plot(eps[l],vz,label=tt[l])
    pl.legend(loc="center right")

    pl.grid()
    pl.title("Dissip_Tke [m2/s2]")
    #
    pl.figure()
    Kx=[]
    for l in range(3):
        us, Lmo, zi= param[l][1], param[l][2],param[l][3]
        wstar = Wstar(us,zi,Lmo)
        Kx.append(turb_diff(sigu(us, wstar, vz, zi, Lmo), \
                Tli(sigu(us, wstar, vz, zi, Lmo),\
                dissiptke(us, vz, zi, wstar,Lmo)))  )
        pl.plot(Kx[l],vz,label=tt[l])
    pl.legend(loc="center right")
    pl.grid()
    pl.title("Kx [m2/s]")
    #
    pl.figure()
    ect=[]
    for l in range(3):
        us, Lmo, zi= param[l][1], param[l][2],param[l][3]
        wstar = Wstar(us,zi,Lmo)
        ect.append(tke(us,wstar,vz,zi,Lmo) )
        pl.plot(ect[l],vz,label=tt[l])
    pl.legend(loc="center right")
    pl.grid()
    pl.title("ect [m2/s2]")
    #
    pl.figure()
    T=[]
    for l in range(3):
        us, Lmo, zi= param[l][1], param[l][2],param[l][3]
        wstar = Wstar(us,zi,Lmo)
        T.append(prof_T(T0,us, vz, Lmo, z0 ))
        pl.plot(T[l],vz,label=tt[l])
    pl.legend(loc="center right")
    pl.grid()
    pl.title("Temperature[C]")
    #
    pl.show()

#====================================================================    
if __name__=="__main__":
    print ' Bonjour, test en cours ...'
    test_vdi()
    print "Salut"

