#!/usr/bin/env python
# -*- coding: iso-8859-1
"""
Recoding of monin obukov lengths estimates as in the following article 
Boundary Layer Meteorology(2007) 124:235-250
Reconstruction of the surface layer vertical structure
Musson-Genon et al.
 
Author: D.Wendum
Copyright EDF R&D 2016
This program is distributed in the hope that it will be useful, but WITHOUT
ANY WARRANTY; without even the implied warranty of MERCHANTABILITY or FITNESS
FOR A PARTICULAR PURPOSE.
"""
import numpy as N
import scipy.optimize
# -----------------------------------------------
# unstable case 
# -----------------------------------------------
# dynamical function 
# -----------------------------------------------
def build_psim_u(A=15.):
    """
    returns a function calculating psim(z2/L,A)-psim(z1,A)
    ksi=z/Lmo Z>0 Lmo<0
    psim(ksi) being the primitive of 1./(ksi*(1-A*ksi)**0.25) 
    """
    def f1(ksi): return N.log((ksi-1.)/(ksi+1.))
    def f2(ksi): return 2*N.arctan(ksi)
    def psim_u(z1,z2,L):
        L=N.absolute(L)
        ksi2=N.power(1.+A/L*z2,0.25)
        ksi1=N.power(1.+A/L*z1,0.25)
        return f1(ksi2)+f2(ksi2)-f1(ksi1)-f2(ksi1)
    psim_u.__doc__=\
    """
    computes the integral between two levels of an universal 
    function phim for wind speed in unstable conditions
    input : z1,z2 and monin obukhov length L in meters

    ksi=z/Lmo with z>0 Lmo<0
    phim(ksi)=1/(1-A*ksi)**0.25 with A=%f

    psim_u(ksi)=primitive of phim(ksi)/ksi
    """%(A,)
    return psim_u
# -----------------------------------------------
# unstable case 
# -----------------------------------------------
# thermal function 
# -----------------------------------------------
def build_psih_u(A=9.,B=0.74):
    """
    returns a function calculating psih(z2/L,A,B)-psih(z1/L,A,B)
    ksi=z/Lmo Z>0 Lmo<0
    psih(ksi) being the primitive of B/(ksi*(1-A*ksi)**0.5) 
    """
    def f1(ksi): return B*N.log((ksi-1.)/(ksi+1.))
    def psih_u(z1,z2,L):
        L=N.absolute(L)
        ksi2=N.power(1.+A/L*z2,0.5)
        ksi1=N.power(1.+A/L*z1,0.5)
        return f1(ksi2)-f1(ksi1)
    psih_u.__doc__=\
    """
    computes the integral between two levels of an universal 
    function phih for potential temperature in unstable conditions
    input : z1,z2 and monin obukhov length L in meters

    ksi=z/Lmo with z>0 Lmo<0
    phih(ksi)=B/(1-A*ksi)**0.5 with A=%f B=%f

    psih_u(ksi)=primitive of phih(ksi)/ksi
    """%(A,B,)
    return psih_u
# -----------------------------------------------
# stable case 
# -----------------------------------------------
# dynamical functions 
# -----------------------------------------------
def build_psim_s(A=1.,B=4.7,C=7.85,D=4.25,E=1.,F=0.,G=0.7435,ksi1=0.5,ksi2=10.):
# ------------------------------------------------    
# constantes d'EG     B=5   C=8                     G=0.7585
# ------------------------------------------------    
    assert ksi1>0
    assert ksi1<ksi2
    def f1(ksi,A1=A,B1=B):
        return A1*N.log(ksi)+B1*ksi
#
    def f2(ksi,A2=C,B2=D,C2=E):
        v1=A2*N.log(ksi)+B2/ksi-0.5*C2/(ksi**2.)
        return v1
#
    def f3(ksi,A3=F,B3=G):
        v1=A3*N.log(ksi)+B3*ksi
        return v1
#
    c1=f1(ksi1)-f2(ksi1)
    c2=f2(ksi2)+c1-f3(ksi2)
#
    def psi(ksi):
        v1=N.where(ksi<ksi1,f1(ksi),N.where(ksi<ksi2,f2(ksi)+c1,f3(ksi)+c2))
        return v1
    def psim_s(z1,z2,L):
        return psi(z2/L)-psi(z1/L)
    psim_s.__doc__=\
    """
    computes the integral between two levels of an universal 
    function phim for wind speed in stable conditions
    input : z1,z2 and monin obukhov length in meters
    formulation as in cited article with constants 
    A=%.2f,B=%.2f,C=%.2f,D=%.2f,E=%.2f,F=%.2f,G=%.4f
    """%(A,B,C,D,E,F,G)
#
    return psim_s
# ------------------------------------------------    
# -----------------------------------------------
# stable case 
# -----------------------------------------------
# thermal functions 
# -----------------------------------------------
def build_psih_s(A=0.74,B=4.7):
    def psih_s(z1,z2,L):
        ksi1=z1/L
        ksi2=z2/L
        return A*N.log(ksi2/ksi1)+B*(ksi2-ksi1)
    psih_s.__doc__=\
    """
    computes the integral between two levels of an universal 
    function phih for potential temperature in stable conditions
    input : z1,z2 and monin obukhov length (>0)

    ksi=z/Lmo with z>0 Lmo>0
    phih(ksi)=A+B*ksi

    psih_s(ksi)=primitive of phih(ksi)/ksi
               =A*log(ksi)+B*ksi
    
    with A=%.2f B=%.2f
    """%(A,B,)
    return psih_s
# ---------------------------------------------------------------
# - alternative formulation
# ---------------------------------------------------------------
def psim_s_cheng(z1,z2,L,A=6.1,B=2.5):
    """
    computes the integral between two levels of an universal 
    function phim for wind speed (m/s) in stable conditions
    input : z1,z2 and monin obukhov length (>0)

    Ref: Flux profile relationships for wind speed and temperature
         Yingguo Cheng and Wilfried Brutsaerts
         Boundary Layer Meteorology(2005) 114: 519-538
    """
    #print "L=",L
    assert N.all(L>0)
    ksi2=z2/L
    ksi1=z1/L
    def psi(ksi):
        return N.log(ksi)+A*N.log(ksi+N.power((1.+N.power(ksi,B)),1./B))
    return psi(ksi2)-psi(ksi1)
# ------------------------------------------------
# -
# ------------------------------------------------
def psih_s_cheng(z1,z2,L,C=5.3,D=1.1):
    """
    computes the integral between two levels of an universal 
    function phim for potential temperature in stable conditions
    input : z1,z2 and monin obukhov length (>0)

    Ref: Flux profile relationships for wind speed and temperature
         Yingguo Cheng and Wilfried Brutsaerts
         Boundary Layer Meteorology(2005) 114: 519-538
    """
    #print "L=",L
    assert N.all(L>0)
    ksi2=z2/L
    ksi1=z1/L
    def psi(ksi):
        return N.log(ksi)+C*N.log(ksi+N.power((1.+N.power(ksi,D)),1./D))
    return psi(ksi2)-psi(ksi1)
# ----------------------------------------------------------------------------
# creating some functions
# ----------------------------------------------------------------------------
#psim_s=build_psim_s()                                                      #non utilise
#psim_s_v2=build_psim_s(B=5.,C=8.,G=0.7585)                                 #non utilise
# ----------------------------------------------------------------------------
# keeping notation close to cited article
# ----------------------------------------------------------------------------
# 
psim_u_b71_hi76=build_psim_u(A=15.)
psih_u_b71_hi76=build_psih_u(A=9.,B=0.74)
# 
#psim_s_b71_hi76=build_psim_s(A=1.,B=4.7,C=7.85,D=4.25,E=1.,F=0.,G=0.7435)  #non utilise
#psih_s_b71_hi76=build_psih_s(A=0.74,B=4.7)                                 #non utilise
# 
# ------------------------------------------------    
# -
# ------------------------------------------------    
def lmo(du,dt,zu1,zu2,zt1,zt2,L,
        T0=273.15,
        psim=psim_u_b71_hi76,
        psih=psih_u_b71_hi76,
        dq=0.,
        g=9.81,
        ):
    """
    computes monin obukov length
    arguments:
    du: difference of wind speed (m/s) between zu2 and zu1
    dt: difference of potential temperature (Kelvin) between zt2 and zt1
    zu1,zu2: wind speed levels 0<zu1<zu2 (m)
    zt1,zt2: potential temperature levels  0<zt1<zt2 (m)
    L : monin obukov length for evaluating the universal functions
        psim and psih
    T0: average temperature (kelvin) in the zt1,zt2 layer
    psim,psih : the universal integrated functions to be used 
                for evaluation of M.O.L.
                they must be chosen accordingly to the stability
    dq: difference of specific humidity (kg/kg) between zt2 and zt1
    """
    return du**2*psih(zt1,zt2,L)/(dt+0.608*T0*dq)/psim(zu1,zu2,L)**2/(g/T0)
# ---------------------------------------------------
# -
# ---------------------------------------------------
def solve_lmo_bisect(du,dt,zu1,zu2,zt1,zt2,
                     T0=273.15,
                     eps=1e-2,
                     psim=psim_u_b71_hi76,
                     psih=psih_u_b71_hi76,
                     dq=0.,
                     ):
    """
    Tries to solve L=lmo(du,dt,,zu1,zu2,zt1,zt2,L,psih,psim)
    by the bisection method, more robust than fixed point iterations.
    eps: absolute tolerance for the bisection method (scipy.optimize.bisect)
    """
    if dt+0.608*T0*dq<0:
       unstable=True
       dt=-dt
       dq=-dq
    else: unstable=False
    def the_function(L):
        return N.log(lmo(du,dt,zu1,zu2,zt1,zt2,L,T0,psim,psih,dq))-N.log(L)
    L_min=1.
    L_max=1.
    while L_max<=1e+10:
        L_min=L_min/2.
        L_max=L_max*2.
        L_test=N.array([L_min,L_max])
        if N.prod(the_function(L_test))<0.:
           break
    if L_max>1e+10: 
       the_range=2.**N.arange(N.log2(L_min),N.log2(L_max),0.1)
       values=the_function(the_range)
       if values.max()*values.min()>0:
          # no physical solution is to be found
          # an arbitrary value should be returned 
          # this occurs for stable situations where L=f(L) iterates to 0.
          raise ValueError ,"No solution can be found for Monin Obukov length"
       else:
         L_min=the_range[values<0].min() 
         L_max=the_range[values>0].min() 
         if L_max<L_min:
            L_min,L_max=L_max,L_min
    #print L_min,L_max 
    L_sol=scipy.optimize.bisect(the_function,L_min,L_max,xtol=eps)
    if unstable: return -L_sol
    return L_sol
# ----------------------------------------------------------------------------------------
# -
# ----------------------------------------------------------------------------------------
def lmo_us_ts(
              u1,u2,t1,t2,zu1,zu2,zt1,zt2,
              q1=0.,#specific humidity (kg/kg) at zt1
              q2=0.,#specific humidity (kg/kg) at zt2
              z_pro=None,# altitudes array for profiles
              kappa=0.4,#von Karmann
              g=9.81,# gravity m/s2
              rair=287.,# massic perfect gas constant for dry air
              tm=None,# average temperature in the layer (Celsius)
              tg=None,# a ground level temperature (Celsius)
              pressure=1013.15,# a ground level pressure in hPa
              input_theta=False,# flag for testing
              verbose=1,
              psim_u=psim_u_b71_hi76,# universal function for wind, unstable cond.
              psih_u=psih_u_b71_hi76,# universal function for theta, unstable cond.
              psim_s=psim_s_cheng,# universal function for wind, stable cond.
              psih_s=psih_s_cheng,# universal function for theta, stable cond.
              lmo=None,
              us=None,
              ts=None,
             ):
    """
    evaluate lmo,ustar,tstar and u(m/s),theta(K),temperature(Celcius) profiles 
    from empirical data: wind(m/s) and temperatures(Celsius) at two levels

    Mandatory args:

    u1,u2,t1,t2,zu1,zu2,zt1,zt2,
    wind speed (m/s) and temperatures (C) at levels zu1,zu2,zt1,zt2 in meters

    Other optional args:

    q1=0.          # specific humidity (kg/kg) at zt1
    q2=0.          # specific humidity (kg/kg) at zt2
    z_pro=None     # altitudes (m) array for profiles
    kappa=0.4,     # von Karmann
    g=9.81,        # gravity m/s2
    rair=287.    # massic perfect gas constant for dry air
    tm=None        # average temperature in the layer (Celsius)
    tg=None        # a ground level temperature (Celsius)
    pressure=1013.15,# a ground level pressure in hPa
    input_theta=False,# flag for testing
    verbose=1,
    psim_u=psim_u_b71_hi76,# universal function for wind, unstable cond.
    psih_u=psih_u_b71_hi76,# universal function for theta, unstable cond.
    psim_s=psim_s_cheng,# universal function for wind, stable cond.
    psih_s=psih_s_cheng,# universal function for theta, stable cond.
    all functions psi are called as follows: value=psi(z1,z2,lmo)

    for verification purposes:
    calculate profile from given values of lmo,us,ts
    lmo: monin-obukov length 
         default None (ignored)
    us: ustar 
        default None (ignored)
    ts: theta_star 
        default None (ignored)
    """
    if t1 > 200:# from absolute temp to celsius
       t1=t1-273.15
    if t2 > 200:
       t2=t2-273.15
    if tm is None:
       tm=(t1+t2)/2.+273.15 
    else:
       tm=tm+273.15 
       if verbose: print "average 'layer' temperature =%f"%(tm,)
    if tg is None:# linear extrapolation of temperature data
       tg=t1-zt1*(t2-t1)/(zt2-zt1)  #Note perso : ici ca me semble faux car zg peut etre non nul (voir plus bas) on devrait donc avoir calcule zg avant puis mis ici zt1-zg. A corriger
       if verbose: print "ground level temperature(Celsius) =%f"%(tg,)
    #
    if not input_theta:#standard case : input is thermodynamical temperature forced to celsius
       # t celsius --> pot temp
       if z_pro is not None:
          zg=z_pro.min()
       else:
          zg=0.
       theta_ground,theta_lower,theta_upper=temp2theta(N.array([tg+273.15,t1+273.15,t2+273.15]),  # Note perso : ici les theta sont calculse avec une approximation plus simple que Laplace...incoherent avec saturne
                                                         N.array([zg,zt1,zt2]),
                                                         float(pressure),)
    else:
       # t celsius is t-273.15 with t=potential temperature
       theta_upper=t2+273.15
       theta_lower=t1+273.15
       theta_ground=theta_lower-zt1*(theta_upper-theta_lower)/(zt2-zt1) #Note perso : ici contrairement a ce qui est ecrit plus haut, on suppose zg nul, quelque soit z_pro...pas coherent
    
    if verbose:print "theta_ground=%f theta_lower=%f theta_upper=%f dtheta_low=%f dtheta_up=%f"%(
           theta_ground,theta_lower,theta_upper,theta_lower-theta_ground,theta_upper-theta_lower,)
    #return theta_upper,theta_lower
    du=u2-u1
    if du<=0: 
       raise ValueError, "Wind speed should increase with altitude: u1=%f u2=%f"%(u1,u2,)
    dt=theta_upper-theta_lower
    dq=q2-q1
    if dt+0.608*tm*dq<0:
       if verbose:
          print "unstable atmosphere dtetav=%f"%(dt+0.608*tm*dq,)
       psim=psim_u
       psih=psih_u
       unstable=True
    else:
       if verbose:print "stable atmosphere dtetav=%f"%(dt+0.608*tm*dq,)
       psim=psim_s
       psih=psih_s
       unstable=False
    if lmo is not None:# lmo tries to override
       if lmo<0:
          if verbose:
             print "unstable atmosphere lmo=%f"%(lmo,)
          psim=psim_u
          psih=psih_u
          unstable=True
       else: 
          if verbose:
             print "stable atmosphere lmo=%f"%(lmo,)
          psim=psim_s
          psih=psih_s
          unstable=False
    if verbose: 
       print "args for lmo_solve_bisect"
       print "du,dt,zu1,zu2,zt1,zt2,tm,dq=%f %f %f %f %f %f %f %f"%(du,dt,zu1,zu2,zt1,zt2,tm,dq)
    if lmo is None:
       lmo=solve_lmo_bisect(du,dt,zu1,zu2,zt1,zt2,T0=tm,eps=1e-99,psih=psih,psim=psim,dq=dq)
    if us is None:
       us=du*kappa/psim(zu1,zu2,lmo)
    if ts is None:
       ts=dt*kappa/psih(zt1,zt2,lmo)
    #print "in lmo_us_ts: lmo=",lmo
    #print "in lmo_us_ts: us",us
    #print "in lmo_us_ts: ts",ts
    #raw_input("press any key to continue")
    qs=dq*kappa/psih(zt1,zt2,lmo)
    
    #Calcul de zdep
    zmin=100.
    umin=u1+us/kappa*psim(zu1,zmin,lmo)
    while umin>0:
          zmin=zmin/2.
          umin=u1+us/kappa*psim(zu1,zmin,lmo)
          if zmin<1e-6:break
    if zmin < 1e-6:
       zdep=1e-6
    else:
        def the_function(z):
           u=u1+us/kappa*psim(zu1,z,lmo)
           return u
        zdep=scipy.optimize.bisect(the_function,zmin,zu1)
    
    #
    if verbose:
       print "lmo=%f ustar=%f tstar=%f qstar=%f zdep=%f"%(lmo,us,ts,qs,zdep,)
    #
    if z_pro is None:
       #return lmo,us,ts,qs,zdep # standard output
       #return lmo,us,ts,theta_upper,theta_lower # debug output 
       return lmo,us,ts,# for profile applications 
    # otherwise generate a profile for the given altitudes
    z_pro=N.array(z_pro)
    u_pro=profile_u(z_pro,lmo,us,u1,zu1,psim)
    theta_pro=profile_theta(z_pro,lmo,ts,theta_lower,zt1,psih)
    # since thermal and humidity 'universal' functions are chosen equal
    q_pro=profile_theta(z_pro,lmo,qs,q1,zt1,psih)
    #
    ok=z_pro>zdep
    #theta_pro[N.logical_not(ok)]=theta_pro[ok][0] #Note perso : bof on impose theta neutre sous zdep ???? en plus inutile car ecrase par l'extrapolation lineaire qui suit
    #Extrapolation lineaire de theta sous zdep
    if N.sum(N.logical_not(ok))>0:
       thetau=theta_pro[ok][1]
       thetal=theta_pro[ok][0]
       zu=z_pro[ok][1]
       zl=z_pro[ok][0]
       #print "thetal,thetau=",thetal,thetau
       #print "    zl,    zu=",zl,zu
       #print " gradient=",(thetau-thetal)/(zu-zl)
       theta_pro[N.logical_not(ok)]=thetal+(thetau-thetal)/(zu-zl)*(z_pro[N.logical_not(ok)]-zl)
       #print " theta_extrap=",theta_pro[N.logical_not(ok)]
    tempe_pro=theta2temp(theta_pro,z_pro,pressure)
    tempe_pro=tempe_pro-273.15
    if verbose:
       print "lmo_us_ts:conversion theta t"
       print "pressure=",pressure
       for it in zip(z_pro,theta_pro,tempe_pro):
           print "z,theta,temp=%e %e %e "%it
    return lmo,us,ts,qs,zdep,u_pro,theta_pro,tempe_pro,q_pro
# ----------------------------------------------------------------------------------------
# - profiles from init values and meteorological parameters MOL u_star and theta_star
# ----------------------------------------------------------------------------------------
def profile_u(z,lmo,us,u1,z1,psi=psim_u_b71_hi76):
    """
    evaluates the wind speed profile at z levels.
    z may be scalar or a 1D array of altitudes
    lmo: Monin Obukov length
    us : ustar
    u1 : wind speed (m/s) at level z1
    z1 : altitude (m)
    psi: the integrated 'universal function'
         called as psi(z1,z2,lmo)
    Beware to chose the adequate function according to the 
    stability.
    """
    delta=(us/0.4)*psi(z1,z,lmo)
    return u1+delta
def profile_theta(z,lmo,ts,t1,z1,psi=psih_u_b71_hi76):
    """
    evaluates the potential temperature profile at z levels.
    z may be scalar or a 1D array of altitudes
    lmo: Monin Obukov length
    ts : theta_star (kelvin)
    t1 : potential temperature (Kelvin) at level z1
    z1 : altitude (m)
    psi: the integrated 'universal function'
         called as psi(z1,z2,lmo)
    Beware to chose the adequate function according to the 
    stability.
    """
    delta=ts/0.4*psi(z1,z,lmo)
    return t1+delta
# ------------------------------------------------------------------------
# -
# ------------------------------------------------------------------------
#Note perso : les fonctions theta2temp ne sont pas satisfaisantes pour moi car :
# - elles ne sont pas l'inverse l'une de l'autre
# - elles introduisent des erreurs
# - aucune des 2 ne correspond a l'integration de laplace telle qu'elle est codee dans saturne
# la preuve avec les fonctions verify_ qui donnent les erreurs...
# je les remplaces donc par de nouvelles fonctions aux bonnes proprietes

def theta2temp(theta,z_or_dz,P0,Pref=1000.,g=9.81,Rair=287.,Cp=1005.):
    """ 
    computes the thermodynamic temp(K) as function of the potential temp in a
    hydrostatic atmosphere
    input:
    theta: array of potential temperatures (K)
    z_or_dz: either the altitudes (m) of the profile 
             or the differences between levels 
    P0: pressure at the lower level (the z[0] level)
        in same units as Pref
    Pref: the 1000 hPa for the conventional definition of potential 
          temperature
    g : gravity m/s**2
    Rair: dry air perfect gas constant J/kg/Kelvin
    Cp  : dry air heat capacity J/kg/Kelvin
    """
    RsCp=Rair/Cp
    T0=theta*(P0/Pref)**(RsCp)
    gamma=g/Cp
    psi=1./theta
    try: 
        z=N.array(z_or_dz)
        dz=z[...,1:]-z[...,:-1]
        psi[...,1:]=N.cumsum(psi[...,:-1]*dz,axis=-1)
    except:
        dz=N.array(z_or_dz)
        psi[...,1:]=N.cumsum(psi[...,:-1]*dz,axis=-1)
    #
    psi[...,0]=0.
    T=T0-gamma*theta*psi
    return T
# the potential temp(K) as function of the thermodynamic temp in a
# hydrostatic atmosphere
def temp2theta(temp,z_or_dz,P0,Pref=1000.,g=9.81,Rair=287.,Cp=1005.):
    """ 
    computes the potential temperature as function of the thermodynamical 
    temperature in a hydrostatic atmosphere
    input:
    temp: array of temperatures (K)
    z_or_dz: either the altitudes (m) of the profile 
             or the differences between levels 
    P0: pressure at the lower level (the z[0] level)
        in same units as Pref
    Pref: the 1000 hPa for the conventional definition of potential 
          temperature
    g : gravity m/s**2
    Rair: dry air perfect gas constant J/kg/Kelvin
    Cp  : dry air heat capacity J/kg/Kelvin
    """
    RsCp=Rair/Cp
    theta0=(Pref/P0)**(RsCp)*temp
    gamma=g/Cp
    #print "g=%f Cp=%f gamma=%f"%(g,Cp,gamma,)
    psi=1./temp
    try: 
        z=N.array(z_or_dz)
        dz=z[...,1:]-z[...,:-1] #Note perso : l'usage de l'ellipsis ici ne sert a rien
        psi[...,1:]=N.cumsum(psi[...,:-1]*dz,axis=-1)
    except:  #Note perso : ce try except me parait suspect
        dz=N.array(z_or_dz)
        psi[...,1:]=N.cumsum(psi[...,:-1]*dz,axis=-1)
    psi[...,0]=0.
    #print psi
    theta=theta0*N.exp(gamma*psi)
    return theta
def verify_temp2theta(temp,z_or_dz,P0,Pref=1000.,g=9.81,Rair=287.,Cp=1005.):
    error=theta2temp( temp2theta(temp,z_or_dz,P0,Pref,g,Rair,Cp),
                      z_or_dz,P0,Pref,g,Rair,Cp)-temp
    return error
def verify_theta2temp(theta,z_or_dz,P0,Pref=1000.,g=9.81,Rair=287.,Cp=1005.):
    error=temp2theta( theta2temp(theta,z_or_dz,P0,Pref,g,Rair,Cp),
                      z_or_dz,P0,Pref,g,Rair,Cp)-theta
    return error


def phydro_laplace(z,t,p0,typet="t",g=9.81,R=287.,cp=1005.,pref=1e5,eps=1e-12):
  """Calcul du profil de pression hydrostatique par integration de laplace bottom to top tel que fait dans saturne (en supposant chaque couche isotherme avec Tmoy=(T1+T2)/2.)
     Le calcul est different selon que le profil de temperature donne est celui de la temperature absolue (type='t') ou celui de la temperature potentielle (type='theta')
     z est le tableaux d'altitude des points
     t la temperature (absolue pour potentielle) sur le meme nombre de niveaux
     p0 lma pression au premier point"""
  assert typet in ("t","theta")
  p=N.ones_like(z)
  p[0]=p0
  if typet=="t":
    for i in range(len(z)-1):
      p[i+1]=p[i]*N.exp(-g*(z[i+1]-z[i])/R/((t[i]+t[i+1])/2.))
  else:
    for i in range(len(z)-1):
        temp=p[i]
        delta=1e12
        j=0
        while delta>eps and j<1000:
            temp_old=temp
            temp=p[i]*N.exp(-g*(z[i+1]-z[i])/R/((t[i]*p[i]**(R/cp)+t[i+1]*temp_old**(R/cp))/2.)*pref**(R/cp))
            delta=N.abs(temp-temp_old)
#            print i,j,temp_old,temp,delta
            j+=1
        if j>=1000:
          print "Non convergence dans le calcul de la pression hydrostatique par integration de laplace a partir du profil de theta - STOP"
          stop
        p[i+1]=temp
  return p

def theta2temp_propre(theta,p,pref=1e5,R=287.,cp=1005.):
  return theta*(p/pref)**(R/cp)

def temp2theta_propre(t,p,pref=1e5,R=287.,cp=1005.):
  return t*(pref/p)**(R/cp)
  
