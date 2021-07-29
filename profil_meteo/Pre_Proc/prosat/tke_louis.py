#!/usr/bin/env python
# -*- coding: iso-8859-1
"""

Exposes functions for computing turbulent kinetic energy
in the context of meteorological applications 
The programmed formulas come from:
Comparison of Different Simple Turbulence Closures with a One-Dimensional 
Boundary Layer Model.
Luc MUSSON-GENON.
Monthly Weather Review, Vol 123, No1 , January 1995

BEWARE that the tke and dissipation depend quite strongly
on the grid. The same profiles of u and temp sampled on
different grids will not give the same values of tke and eps
at the common levels (if any) of both grids.

"""
import numpy as N
#
def delta_grid(values):
    """
    computes and returns a finite difference of values
    in a 1D array, of the same length as the 'values' array

    Intended use for estimating a gradient:
    grad_u=delta_grid(u)/delta_grid(z) if the 'u' values are 
    given at the 'z' locations.
    """
    v=values
    delta=v*0
    delta_=v[1:]-v[:-1]
    delta[1:]=delta_
    delta[:-1]=delta[:-1]+delta_
    delta[1:-1]=delta[1:-1]/2
    return delta
#
def richardson(u,theta,z,g=9.81):
    """
    computes a profile of richardson numbers from
    vertical profiles of wind speed(m/s) and 
    potential temperatures(Kelvin).

    input:
    u: 1d array
    theta: 1d array
    z: 1d array
    g: acceleration of gravity (9.81m/s**2)

    """
    dz=delta_grid(z)
    gradu=delta_grid(u)/dz
    gradt=delta_grid(theta)/dz
    ri=g*gradt/(gradu**2*theta)
    return ri
#
def linf(z):
    return delta_grid(z)/2.5
#
def mixing_length(
                  z,
                  l_min=1.e-4,
                  li=None,
                  ka=0.4,
                 ):
    """
    mixing length as in article , formula 16 , page 166
    PLUS: limitation of low values of l to some plausible 
          order of magnitude (l_min)
          l_min=1e-4m is sea surface roughness
    ka: von Karman adimensional constant
    """
    if li is None:li=linf(z)
    l=(ka*z)/(1.+ka*z/li)
    l=N.maximum(l,l_min)
    return l

def fu_stable(ri,b=15.,xu=2.,d=5.):
    """
    see cited article formula 17 , page 166
    """
    return 1./(1+b*xu*ri/N.sqrt(1+d*ri))
#
def ft_stable(ri,b=15.,xt=3.,d=5.):
    """
    see cited article formula 17 , page 166
    """
    return 1./(1+b*xt*ri*N.sqrt(1+d*ri))
#
def fu_unstable(ri,z,l_min,li,b=15.,xu=2.,c=3.):
    """
    see cited article formula 17 , page 166
    """
    l=mixing_length(z,l_min,li)
    ari=N.absolute(ri)
    return 1.-b*xu*ri/(1.+3.*b*c*(l/z)**(2)*(ari/27.)**0.5)
#
def ft_unstable(ri,z,l_min,li,b=15.,xt=3.,c=3.):
    """
    see cited article formula 17 , page 166
    """
    l=mixing_length(z,l_min,li)
    ari=N.absolute(ri)
    return 1.-b*xt*ri/(1.+3.*b*c*(l/z)**(2)*(ari/27.)**0.5)
#
# ----------------------------------------------------------------
def tke_eps(u,theta,z,
        ri_max=None,
        ri_min=None,
        l_min=1.e-4,
        tke_min=0.01,
        ce=0.266,
        kmin=1e-1,
        li=10.,
       ):
    """
    turbulent energy and dissipation as in article , formula 18 , page 166
    u: wind speed m/s at levels zi
    theta: potential temperature (Kelvin) at levels z
    z: levels of data 


    if ri_min and/or ri_max are given: 
       limits the computed richardson number 
       respectively below ri_max and/or above ri_min.

    l_min: minimal value for the mixing length
                       default 1e-4m sea surface roughness
    tke_min: minimal value for tke.
             default 0.1 m**2/s**2 (order of observed low tke)
                                    
    ce=0.266   # a constant C_e of a tke-eps model
    kmin: minimal value for turbulent diffusivity
    li: integral length given as parameter for the computation
        of the mixing length. Default 10m
    """
    ri=richardson(u,theta,z)
    if ri_max is not None:
       ri=N.minimum(ri,ri_max)
    if ri_min is not None:
       ri=N.maximum(ri,ri_min)
    fu=N.where(ri<0, fu_unstable(ri,z,l_min,li),fu_stable(ri))
    ft=N.where(ri<0, ft_unstable(ri,z,l_min,li),ft_stable(ri))
    fact=N.sqrt(ft*(fu-ft*ri))
    gradu=delta_grid(u)/delta_grid(z)
    mix_len_sq=mixing_length(z,l_min,li)**2
    tke=((gradu)**2)*mix_len_sq/ce*fact
    diffus=N.absolute(gradu)*mix_len_sq*ft
    tke=N.maximum(tke,tke_min)
    diffus=N.maximum(diffus,kmin)
    eps=(ce*tke)**2/diffus
    l=N.sqrt(mix_len_sq)
    #leps=l*ft**0.75/(fu-ft*ri)**0.25
    #eps=((ce*tke)**(1.5)/leps)
    #eps_a=N.array(eps)
    #eps=N.minimum(eps,(ce*tke)**2/kmin)
    #diffus=(ce*tke)**2/eps
    return tke,eps#,ri,l,fu,ft,fact,diffus
