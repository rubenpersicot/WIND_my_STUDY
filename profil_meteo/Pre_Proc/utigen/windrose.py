#!/usr/bin/python
# -*- coding: utf-8 -*-
#
"""
Ce programme est fourni et diffuse "en l'etat" dans l'espoir qu'il sera 
utile, mais sans aucune garantie expresse ou tacite de quelque nature
que ce soit.
  
Ces fonctions sont des adaptation d'un programme trouve sur Internet...

 windrose - Computes wind frequencies and plots windroses
 Lionel Roubeyrie - 10/2006
 Licence : this code is released under the matplotlib license
#
  Modifications : Eric GILBERT 12/2007
    + compute wind-direction so that limite values are spread over adjacents boxes
    + add possibility to write exact angles limits
    + add print of frequencies and statistics about invalids and calms, that is speed below the first limit of speed_classes
    
  Modifications : Eric GILBERT 12/2012
    + modification des importations de librairies et des appels associes ...
     tout doit être nomme ...

  Modification Eric GILBERT 3/2014 sur proposition de D. Wendum
    + modification de l'appel à la fonction 'windplot' afin de faciliter le comprehension de la liste des arguments et leur valeurs par defaut  
    + correction d'un bug mineur portant sur la presence permanente d'un trait de couleur de vent fort meme s'il n'y en a pas 
     
Remarques ...
---------
par convention Meteo-France et les autres ...
Si direction=0 alors ff=0 => calmes
le nord est au 360 ...
Pour bien faire
1 detection type de valeur:par secteur de 10, 20 ...° ou au degre et homogène ?
Si en rose de 10° alors passage en °
Puis rose classique ...
"""
__author__ = "Eric GILBERT"
__version__ = "$Revision: 1.0 $"
__date__ = "$Date: 2013/10/15 10:00:00 $"
__copyright__ = "Copyright (c) EDF SA 2012"
__license__ = "Non definie - origine Matplotlib"
__all__=[ "windplot", "windfreq", "windfreq", "ident_type_rose","rand_rose" ]

#===============================================================
from matplotlib.patches import Rectangle
#from matplotlib.axes import PolarSubplot
import matplotlib.cm as cm
from scipy.stats import stats
from math import ceil
import pylab as PL
import numpy as N
#from pylab import *
#from numpy import *

#===============================================================

def windplot (speed, direction, speed_classes, 
              sectors=18,
              ax = None,
              counts = True,
              style = 'bar',
              colormap = cm.jet,
              legendloc = 'lower left',
              legendsize=10,
              opening = 1,
              labangle = 90,
              labtheta = True,
              cmap=None,
              title=None):
    """Plots a windrose. A count (or percent) table is computed, for each speed_classe and wind sector.
    Returns the count or percent table, and resulting axes.
    example : freq,ax = windplot(speed_array, dir_array, [1,2,3,4,5], legendsize=8)

        speed: array of wind speeds
        direction: array of wind directions, same order as speed array
        speed_classes: bins of wind speeds to compute
    Optional keywords arguments:
        sectors: Default=18. Number of wind sectors (directions).
        ax: Default=None. A valid polar axes instance. If None, one is created.
        counts: Default=True. If True, the windrose (and the table) will be based on the
        numbers of counts each sectors and speed_classes are reached, else all is in percent.
        style: Default=bar. [ bar | bar2 | fill | line ]
        colormap: Default=cm.jet. a matplotlib.cm colormap
        legendsize: Default=rcParams['legend.fontsize']. Size of the legend fontsize
        legendloc: Default='lower left'. A valid legend location see help(legend)
        opening: Default=1. In conjunction with style='bar', control the opening
        of each sectors, like angle_sector=2*pi/(sectors*opeing). Must be in range
        [0, 1], else sets to 1.
        labangle: Default=90. Angle of values labels
    """
    if ax is None:
       ax = PL.axes( polar=True )
    PL.box(on=False)
    ax.set_axisbelow( False )
    #Get the wind frequency table
    freq = windfreq( speed, direction, counts, speed_classes, sectors )
    nb_sc = freq.shape[0] #len( speed_classes )
    #Building the colormap according to the number of speed classes
    if cmap is None:
        cmapindex = PL.linspace(0.0, 1.0, nb_sc )
        cmap = {}
        for i in range( nb_sc ):
            cmap[i] = colormap( cmapindex[i] )
    #The angle of each sector
    dtheta = 2*N.pi/sectors
    #Building the list of angles
    angles = N.arange( 0, -2*N.pi, -dtheta )
    angles = angles + N.pi/2

    patches_list = []

    if style == 'line':
        #To have closed lines
        angles = N.resize( angles, (angles.shape[0]+1,) )
        angles[-1] = angles[0]
        vals = N.freq.tolist()
        for i in vals:
            i.append(i[0])
        vals = N.array( vals )
        offset = 0
        for row in range( nb_sc ):
            val = vals[row,:] + offset
            offset += vals[row,:]
            patch = PL.polar( angles, val, color=cmap[row], zorder=nb_sc-row )
            patches_list.append( patch )

    if style == 'fill':
        offset = 0
        for row in range( nb_sc ):
            val = freq[row,:] + offset
            offset += freq[row,:]
            patch = PL.fill( angles, val, facecolor=cmap[row],\
                       edgecolor=cmap[row], zorder=nb_sc-row )
            patches_list.append( patch )

    if style == 'bar':
        opening = dtheta*opening
        for col in range( sectors ):
            offset = 0
            for row in range( nb_sc ):
                if row > 0:
                    offset += freq[row-1, col]
                patch = PL.Rectangle( (angles[col]-opening/2, offset),\
                      opening, freq[row, col], facecolor=cmap[row], \
                       edgecolor=cmap[row] )
                if freq[row,col]!=0:
                   ax.add_patch( patch )
                if col == 0:
                    patches_list.append( patch )

    if style == 'bar2':
        opening = N.linspace( 0.0, N.pi/16, nb_sc )
        for col in range( sectors ):
            offset = 0
            for row in range( nb_sc ):
                if row > 0:
                    offset += freq[row-1, col]
                patch = PL.Rectangle( (angles[col]-opening[row]/2, offset),\
                           opening[row], freq[row, col], facecolor=cmap[row],\
                            edgecolor=cmap[row] )
                if freq[row,col]!=0: ax.add_patch( patch )
                if col == 0:
                    patches_list.append( patch )

    # construct the legend
    speed_classes=list(speed_classes)
    speed_classes.append(N.inf)
    speed_classes = map( str, speed_classes )
    leg = [ "[%s : %s["%(speed_classes[i], speed_classes[i+1]) for i in range( len(speed_classes)-1 ) ]
    PL.figlegend(patches_list, leg, legendloc )
    fig = ax.get_figure()
    for leg in fig.legends:
        PL.setp( leg.get_texts(), fontsize=legendsize )
    ax.autoscale_view()

    # Set r labels
    radii = N.linspace( 0.1, ax.get_rmax(), 6 )   
    #0.1 au lieu de 0 pour la new version de Matplotlib
    #radii = linspace( 0, ceil( freq.max() ), 6 )
    labels = [ "%.1f" %r for r in radii ]
    if counts == False:
        labels[-1] = labels[-1] + "%"
    labels[0] = "" #Removing label 0
    ax.set_rgrids( radii, labels, angle=labangle )
    #EG fond blanc ...ax.set_axis_bgcolors('w')
    if labtheta == True:
        angles = N.arange (0,360,dtheta*180/N.pi)
        labs = [str(int(a)) for a in angles]
        angles = -angles + 90.
        ax.set_thetagrids( angles, labels=labs, frac=1.15 )
    else : 
        # Set directions
        ax.set_thetagrids( angles=N.arange(0,360,45), labels=['E','N-E','N','N-W','W','S-W','S','S-E'], frac=1.2, weight='bold' )

    PL.draw()
    if title is not None:PL.title(title)

    return freq, ax

def windfreq( speed, direction, counts=True, speed_classes=[0,0.5,1,2,3,4,5], sectors = 18):
    ''' Returns a wind frequency table where for each sector of wind direction,
    we have the count of time wind comes with a particular speed.
    speed: array of wind speeds
    direction: array of wind directions (same order as speed). Must be in degrees
    from north
    counts: if True, results are the numbers of events for each speed_classes and
    each sectors. If False, results are in percentage
    speed_classes: list of wind speed bins against we're going to calculate the
    frequency table
    sectors : number of sectors (18 or 36 generally). The result will be centred
    on the north.
    equality: True if the direction is already in a 10 or 20 degree rose and
    so the rounded values should be splited in different bins otherwise the rose is rotated !
    THe result is an array of shape=( sectors, len(speed_classes) ) which
    contains the number of time each speed_classe is reached by direction bins
    
    '''
    if len( speed ) != len( direction ):
        raise ValueError, "speed array and direction array must have same length"
    freq = N.zeros( (len(speed_classes), sectors+1) )
    angle = 360./sectors
    wind_classes = N.linspace( 0, 360, sectors+1 )
    wind_classes[1:] = wind_classes[1:] - angle/2
    #We start by selecting values by direction classes, i.e. all values where
    #the direction is between wind_classes(n) and wind_classes(n+1)
    last = []
    for i in range( len( wind_classes ) ):
        if i == len( wind_classes ) - 1:
            values = N.select( [N.greater_equal(direction, wind_classes[i])],[speed], default=-1.e20 )
        else:
            f1 = N.greater_equal(direction, wind_classes[i]) * N.less(direction, wind_classes[i+1])
            values = N.select( [f1],[speed], default=-1.e20 )
        # Now, for each direction class, we compute the number of time each speed class is reached
        res = stats.histogram2( values, speed_classes )
        freq[:,i] = res
    # add the last value to the first to have the freq of North winds
    freq[:,0] = freq[:,0] + freq[:,-1]
    # and remove the last col
    freq = freq[:,:-1]
    #EG recuperation invalides et calmes
    inv = (N.less(direction,0.0)|N.less(speed,0.0)).sum()
    print "Windrose-windfreq: nombre de valeurs invalides (<0.) =",inv
    try:
     calm = freq[1,:].sum()
    #calm = (equal(direction,0.0)&equal(speed,0.0)).sum()
     print "Windrose-windfreq: nombre de vent calme (=0.0) =",calm
    except: pass
    # To be directly in the format adapted to windplot
    if counts == False:
        freq = freq*100./freq.sum()
    #print 'Windrose-windfreq: Freq: '
    #print array2string(freq,precision=2,max_line_width=256)
    #print 'Windrose-windfreq: wind_classes :'
    #print array2string(linspace(0,360,sectors+1)[:-1])
    return freq

def ident_type_rose(dd):
    """Identification du type de serie rose de 10, 20° ou au degre et l'indice de changement de type
    attention 
        le traitement de rose de 20° est non valide
        Validation uniquement sur les fichiers SEMENCE ...
    """
    i10,i20,r10,r20 = 0,0,False,False
    for i in range(len(dd)): 
        if dd[i] >0:
            if (dd[i]%10) ==0:  #peut être en rose de 10
                if not r10:
                    i10 = i
                    r10 = True
                if (dd[i]%20) ==0: #peut-être en rose de 20
                    if not r20: 
                        i20 = i
                        r20 = True
                else: r20 = False
            else:
                r10,r20 = False, False
    if (len(dd)-i20) <100: r20 = False
    print "Ident_type_rose: (10 ou 20° indice 10, 20) ",r10,r20,i10,i20
    return(r10,r20,i10,i20)


def rand_rose(dd,interv_rose,ichang):
    """determine des valeurs en degre pour l'ensemble du vecteur
    Objectif tracer une rose sans rotation des valeurs pre-calulees sur une rose de x°
    Entrees:vecteur des directions, type de rose =10 ou 20 en general, indice de debut des valeurs à randomiser
    retourne un vecteur de même dimension qu'en entree
    Attention valide exclusivement sur le cas rose de 10° après rose en degre cas fichiers SEMENSE
    """
    import random

    if (interv_rose != 10 and interv_rose != 20) or\
            ichang<0 or ichang > len(dd):
        print "Windrose-randrose: paramètre d'entree incoherent :-(", \
                interv_rose,ichang
        return (dd)
    demiinterv = interv_rose/2
    dd2 = N.zeros(len(dd))
    # conservation à l'identique de la partie dejà en degre
    dd2[:ichang] = dd[:ichang]    
    for i in range(ichang,len(dd)):
        if dd[i] <= 0: dd2[i] = dd[i]
        else:
            #atttention aux bornes ...
            dd2[i] = dd[i] + random.randrange(-demiinterv,demiinterv)
            if dd2[i] > 360 : dd2[i] -= 360 
            if dd2[i] < 0 and dd2[i] > -10 : dd2[i] += 360
    return dd2

if __name__=="__main__":
    print "Test ..."
    testfic = 1
    if testfic == 1:
        import util
        # exemple de rose des vents pour un site
        fp = open("fichiers_test/metdata.csv","r")
        entete, mat = util.csv2mat(fp,separateur=',',titre='o',date='n')
        fp.close()
        vit, dir = mat[3,:], mat[4,:]
        print "cas 1 - data observees"
        #windplot(vit,dir,[1,2,3,5,7],counts=False,legendsize=7,style='bar2')
        windplot(vit,dir,[0.5,1,2,3,5,7,13],counts=False,legendsize=7,style='bar')
        print "cas 2  - data observees"
        PL.figure()
        windplot(vit,dir,[0.5,1,2,3,5,7,13],legendsize=7,style='bar2')
        print "cas 3  - data observees"
        PL.figure()
        windplot(vit,dir,[0.5,1,2,3,5,7,13],legendsize=7,style='bar2')
        print "cas 4  - data observees"
        PL.figure()
        windplot(vit,dir,[0.5,1,2,3,5,7,13],legendsize=7,style='fill')
    print "cas 5 - data theoriques - pour montrer l'interet de randomiser les series - cas de vent de dd=350"
    # de data deja en "rose de 10" que l'on souhaite tracer en rose de 10...
    # noter la rotation de la rose initiale
    v = N.ones((10),'f')
    d = N.ones((10),'f')
    v *= 2.5
    d *= 350
    d *= 1
    v[0]=-9999.
    #windplot(v,d,[-10000,0,0.5,1,2,3,5,7,13],legendsize=7,style='bar2')
    PL.figure()
    freq,ax=windplot(v,d,[0.5,1,2,3,5,7,13],legendsize=7,style='bar2')
    #print "cas 6 - data theoriques"
    #PL.figure()
    #freq,ax=windplot(v,d,[0.5,1,2,3,5,7,13],legendsize=7,style='bar2',labtheta=False)
    print "cas 7 - data après correction"
    PL.figure()
    freq,ax=windplot(v,rand_rose(d,10,0),[0.5,1,2,3,5,7,13],legendsize=7,\
               style='bar2')
    PL.show()
