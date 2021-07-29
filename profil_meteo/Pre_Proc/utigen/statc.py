#!/usr/bin/env python
# -*- coding: utf-8-*-
#
"""
Ensemble de fonctions basiques utiles 
 pour calculer des statistiques de comparaisons mesures/calculs.

Dans les fonctions suivantes, 's' et 'o' sont des vecteurs au sens de numppy
representants respectivement la Simulation et les Observations.
Les resultats sont fournis avec la longueur effective des vecteurs traites.
Ce point peut etre important notamment apres filtrage de valeurs invalides.
Pour autant qu'il y ait une fraction dans la formulation, un filtrage prealable
supprime les situations pouvant conduire a des denominateurs de valeur nulle.

Auteur E. GILBERT    5/2006-2013
Copyright EDF R&D 2013

Ce programme est fourni et diffuse "en l'etat" dans l'espoir qu'il sera 
utile, mais sans aucune garantie expresse ou tacite de quelque nature
que ce soit.
"""
__author__ = "Eric GILBERT"
__version__ = "$Revision: 1.0 $"
__date__ = "$Date: 2012/10/15 10:00:00 $"
__copyright__ = "Copyright (c) EDF SA 2013"
__license__ = "Non definie"
__all__=[ 'cor_vect', 'filter9', 'filter0', 'filter_nan', 'mb',
    'fb', 'manb',  'rmse', 'nmse', 'mae', 'nmb', 'fab', 'factx', 'correlation'
    'regres', 'stot']

#=======================================================================
import numpy as N
#=======================================================================
def cor_vect(v,ancien=0., nouveau=1.e-20): 
    """remplacement des valeurs 'ancien' par 'nouveau' dans un vecteur v.
    """
    #for i in (v==ancien).nonzero()[0]: v[i] = nouveau
    #return(v)
    return N.where(v==ancien,nouveau,v)

def filter9(s,o,MISSING=-9999):
    """supprime les -9999 dans les 2 series
    """
    data = N.array([s.flatten(),o.flatten()])
    data = N.transpose(data)
    data = data[~(data == MISSING).any(1)]
    return data[:,0],data[:,1]
    
def filter0(s,o,MISSING=0):
    """supprime les echeances avec des observations nulles
    """
    data = N.array([s.flatten(),o.flatten()])
    data = N.transpose(data)
    data = data[(o!= MISSING)]
    return data[:,0],data[:,1]

def filter_nan(s,o):
    """Supprime les valeurs NaN dans les 2 series   
    """
    data = N.array([s.flatten(),o.flatten()])
    data = N.transpose(data)
    data = data[~N.isnan(data).any(1)]
    return data[:,0],data[:,1]

#=======================================================================
def mb(s,o):
    """compute mean bias [-mean(o), +inf[
    Biais moyen
    """
    return(N.mean(s-o),len(o))

def fb(s,o):
    """Compute fractionnal bias [-2, +2]
    Biais fractionnel
    """
    smo,spo = filter0(s-o,s+o)
    return ((2.0*N.mean((smo)/(spo))),len(spo))    
 
def manb(s,o):
    """Compute Mean absolute normalized Bias [-1, +inf[
    erreur absolue moyenne normalisee
    """
    s,o = filter0(s,o)
    return ((N.mean(abs((s/o)-1.))),len(o))
     
def rmse(s,o):
    """Compute Root Mean Square Error [0,+inf[
    Erreur quadratique moyenne (EQM)
    """
    return((N.sqrt(N.mean((s-o)**2))),len(o))

def nmse(s,o):
    """Compute normalized Mean Square Error 
    Carre de l'erreur moyenne normalisee
    """
    N.mean((s-o)**2/s*o)*100.
    smo,so = filter0(s-o,s*o)
    return(N.mean((smo)**2/so)*100.,len(so))

def mae(s,o):
    """Compute mean absolute Error [0,+inf[
    ou erreur absolue moyenne
    """
    return((N.mean(N.abs(s-o))),len(o))
    
def nmb(s,o):
    """Compute Normalised mean bias [-100%, +inf[
    erreur normalisee moyenne
    """
    return(((N.mean(s)/N.mean(o)-1.) * 100.),len(o))
        
def fab(s,o):
    """Compute fractional Gross Error [0, +2]
    Biais fractionnel absolu
    """
    smo,spo = filter0(s-o,s+o)
    return ((N.mean(N.abs(smo)/(spo)/2.)),len(spo))    
    
def factx(s,o,x=2.):
    """Compute fact2 percentage [0,inf[4   """
    s,o = filter0(s,o)
    a = (s/o<x)
    b = (s/o>1./x)
    l = (a&b).nonzero()[0]
    return(float(len(l))/float(len(o))*100.,len(o))
 
def correlation(s,o):
    """correlation coefficient
    """
    return (N.corrcoef(o, s)[0,1] ,len(o))  
    
def regres(s,o):
    """droite de regression lineaire s = a*o + b
    en sortie a, b et la longueur des series
    """
    a,b = N.polyfit(N.array(o,dtype=float),N.array(s,dtype=float),1)    
    return(a,b,len(s))
    
def stot(s,o):
    """Concatenation de statistiques pour impression
    sortie : ligne de titre, et valeurs formatees
    """
    titre = "NbVals;max_o;moy_o;std_o;Biais moyen;RMSE;correlation"
    titre += ";pente;intercept"
    res = str(len(o))+";"
    res += "%4.2e;%4.2e;%4.2e;" %(N.max(o),N.mean(o),N.std(o))
    res += "%4.2e;" % (mb(s,o)[0])
    res += "%4.2e;" % (rmse(s,o)[0])
    res += "%4.2f;" % (correlation(s,o)[0])
    a,b,l = regres(s,o)
    res += "%4.2f;%4.2e;" %(a,b)
    return(titre,res[:-1])
    
#----------------------------------------------------------------------    
if __name__=='__main__':
    print "Bonjour,..."
    print " calcul de statistiques sur des vecteurs aleatoires : "
    o = N.random.normal(size=100)    
    s = N.random.normal(size=100)  
    # Impression des differents resultats
    print "mb(s,o)",mb(s,o)
    print "fb(s,o)",fb(s,o)
    print "manb(s,o)",manb(s,o)
    print "rmse(s,o)",rmse(s,o)
    print "nmse(s,o)",nmse(s,o)
    print "mae(s,o)",mae(s,o)
    print "nmb(s,o)",nmb(s,o)
    print "fab(s,o)",fab(s,o)
    print "factx(s,o,x=2.)",factx(s,o,x=2.)
    print "correlation(s,o)",correlation(s,o)
    print "regres(s,o)",regres(s,o),regres(o,s)
    
    print "Salut."
