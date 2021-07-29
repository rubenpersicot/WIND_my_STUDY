#!/usr/bin/env python
# -*- coding: utf-8-*-
#
"""
Ensemble de fonctions basiques utiles tous les jours...
 

Auteur E. GILBERT    5/2006-2012
Copyright EDF R&D 2012

Ce programme est fourni et diffuse "en l'etat" dans l'espoir qu'il sera 
utile, mais sans aucune garantie expresse ou tacite de quelque nature
que ce soit.
"""
__author__ = "Eric GILBERT"
__version__ = "$Revision: 1.0 $"
__date__ = "$Date: 2012/10/15 10:00:00 $"
__copyright__ = "Copyright (c) EDF SA 2012"
__license__ = "Non definie"
__all__=[
         'stat','statg','csv2mat','deg2dec','dec2deg','logrange','logcompress',
         'repartg','grptreg','date2chp','moymob',
         'column_write','pygzip','tab_croi'
        ]
#====================================================================
import csv
import numpy as N
import pylab as PL 
import datetime
import os
#--------------------------------------------------------------------

def autocor(x):
    """Calcul de l'auto-correlation au sens du traitement du signal
     la difference par rapport a l'approche statistique est
     l'absence de normalisation par la moyenne et la variance
     utile dans le cas de cross-correlation
     d'ou ici une 'normalisation' par division par le max.
     cf. par ex. Wikipedia
    """
    a = N.correlate(x,x,mode='same')[len(x)/2-1:]
    return(a/N.max(a))

def stat(a):
    """statistique de bases sur le vecteur a
    suppose un vecteur
    A noter: scipy.stats.describe(a) retourne :
    len, min,max,moy,ecart-type,skewness, kurtosis ...
    """
    if isinstance(a[0], float) or isinstance(a[0], int):
        s= "nb_val=%d min=%.3e max=%.3e moy=%.3e std=%.3e" % \
            (len(a),N.min(a),N.max(a),N.mean(a),N.std(a))
    else: 
        s= "nb_val=%d min=%s max=%s" % \
            (len(a),str(N.min(a)),str(N.max(a)))
    return(s)

def statg(a,titre):
    """Analyse d'un vecteur de donnees
    calcul de statistique globale appel a stat
    trace de : vecteur, histogramme, autocorrelation
    """
    f = PL.figure()
    ax1 = f.add_subplot(311)
    PL.plot(a)
    PL.title(titre+'\n'+stat(a),fontsize=10)
    PL.grid()
    ax2 = f.add_subplot(312)
    PL.hist(a)
    PL.title('Histogramme',fontsize=10)
    PL.grid()
    ax3 = f.add_subplot(313)
    b = autocor(a)
    PL.plot(b,'.-')
    PL.title('Autocorrelation',fontsize=10)
    PL.grid()

def repartg(a,b,bins,side='left'):
    """trace d'un graphe (boxplot) de repartition de 'a' selon des classes de 'b'
    a et b sont des vecteurs
    bins est un vecteur contenant les limites de la decompositions de 'b'
    retourne un pointeur vers l''axes' au sens de matplotlib
    ceci permet a l'utilisateur d'ajouter/modifier le dessin
    side ='left' intervalle de type [ x[ ou 'right' pour avoir ]x] 
    """
    #repartition des donnees dans les classes
    l = [N.array([e]) for e in bins]
    asort = N.sort(a)
    bsort = N.take(b,N.argsort(a))
    n = N.searchsorted(asort,bins,side=side)
    # trace
    moyenne = N.array([ N.mean(bsort[n[i]:n[i+1]]) for i in range(len(bins)-1)])
    dl = (bins[1:]-bins[:-1])/2
    f = PL.figure()
    ax = f.add_subplot(111)    
    PL.grid()
    for i in range(len(bins)-1):
        if (n[i+1]-n[i]) > 1 :
            ax.boxplot(bsort[n[i]:n[i+1]],positions=[bins[i]+dl[i]],widths=dl[i])
    ax.plot(bins[:-1]+dl,moyenne,'-go',linewidth=2.)
    PL.xticks(bins,rotation=45,size=10)  #,color = 'k', rotation=45.,size = 16)
    ax.set_xticks(bins) #Force les ticks ...
    ax.set_xlim(bins[0],bins[-1])
    return(ax)

def grptreg(x,y,pt_label="Mesures",xlabel="",ylabel="",titre="",ax='None'):
    """Trace d'un nuage de point et de sa droite de regression
    """
    if ax == 'None':
        print "ouverture figure"
        f = PL.figure()
        ax = f.add_subplot(111) 
    #print ax
    ax.plot(x,y,'.',label=pt_label)
    a,b = N.polyfit(N.array(x,dtype=float),N.array(y,dtype=float),1)
    c = N.corrcoef(x,y)[0,1]
    txt = "y=%4.2g*x+%4.2g (corr.=%4.2g)" %(a,b,c)
    print txt
    x1x2 = N.array([min(min(x),min(y)), max(max(x),max(y))] )
    limites = [int(x1x2[0]),int(x1x2[1]+1)]
    ax.plot(x1x2,x1x2*float(a) + float(b),'-r',label=txt)
    ax.plot(limites,limites,'-b',label=None)

    titre += "(%d valeurs)" % (len(x))
    ax.title.set_text(titre)
    ax.set_xlabel(xlabel)
    ax.set_ylabel(ylabel)
    ax.set_xlim(int(x1x2[0]),int(x1x2[1]+1))
    ax.set_ylim(int(x1x2[0]),int(x1x2[1]+1))
    
    ax.legend(loc=0)
    print "longueur",len(x),len(y),"coeff.=",a,b
    ax.grid()
    #PL.show()
    #return(f,ax)

def histogram(a,bins):
    """ Evaluation automatique d' l'historgramme"""
    n = N.searchsorted(N.sort(a), bins)
    n = N.concatenate([n, [len(a)]])
    return n[1:]-n[:-1]
#--------------------------------------------------------------------
def deg2dec(degre,minute,seconde=0.,signe=+1):
    """ Conversion en degre decimaux (signe=+/-1)"""
    a = (float(degre)+ float(minute)/60. + seconde/3600.)*signe
    return (a)

def dec2deg(decdeg):
    """Conversion degre decimaux en degre-minutes-secondes
    retourne degres, minutes, secondes, signe"""
    sign = decdeg/abs(decdeg)
    decdeg *= sign
    d = int(decdeg)
    m = int((decdeg-d)*60.)
    s = (decdeg-d-m/60.)*3600.
    return (d,m,s,sign)

def logrange(min,max):
    """Definit une liste de valeurs en considerant les points 1,2,5,10,...,
    c'est a dire les points minimum pour un trace log.
    Renvoi une liste de valeur
    """
    a = [1., 2., 5.]
    b = [1.,10.,100.,1000.,10000.,100000]
    c = []
    for i in b:
        for j in a:
            x = i*j
            if ((x >= min)&(x <= max)):
                c.append (x)
    return (c)

def logcompress(a):
    """compress un vecteur par la fonction log
    retourne b=signe(a)*log(a)
    """
    b = N.copy(a)
    for i in range(len(b)): 
        if b[i] != 0 : b[i] = sign(b[i])*log(abs(b[i]))  
    return(b)

#-----------------------------------------------
def date2chp(date):
    """Decompose une date type '2002/05/21 00:00' en une liste de champs
    retour une liste  
    """
    a = date.split(' ')
    return (a[0].split('/') + a[1].split(':') )

def conv_date_excel_datetime(nombre):
    """ Conversion d'un nombre representant une date en (C)Excel
    en une date pour Python Datetime
    en entree un reel
    en sortie une date au sens de datetime
    Remarque: le 1e-8 est la pour tenir compte d'un petit retard côte Excel...
    """
    dateref = datetime.datetime(1899,12,30)
    return (dateref + datetime.timedelta(float(nombre)+1e-8))
    
def moymob(a,n):
    """calcul d'une moyenne mobile sur n echeances
    hypothese a est un vecteur
    """
    b = N.cumsum(a)
    return ((b[n-1:] - b[:-n+1])/float(n))
#-------------------------------------------------------------------

def csv2mat(fp,separateur=';',titre='o',date='o',date_pos=0,date_fmt="%d/%m/%Y %H:%M",verbose='n',nbvalline=''):
    """Lecture d'un fichier CSV et recuperation des valeurs dans une matrice
    On fait l'hypothese qu'en dehors de l'entete,
    tous les champs sont des reels...
    date='o'/'n'  si elle est presente ...
    date_pos=position de la date dans les colonnes
    date_fmt : format du champ date
    datetime...
    nbvalline nombre de valeurs attendues par ligne si precise
    exemples : date_fmt='%Y-%m-%dT%H:%M:%S' date_fmt='%d/%m/%Y %H:%M'
    en sortie : entete, matrice
    Remarque : Dans certains cas, il peut etre necessaire, avant l'appel 
    de cette fonction d'enlever/modifier certaines sequencse de caracteres
    du fichier source a l'aide du code du type suivant : 
    import StringIO
    data = fp.read().replace("\\t\\t","\\t").replace("\\r","\\n")
    fp2 = StringIO.StringIO(data)
    > entete,matrice = csv2mat(fp,...)
    """
    print 'Lecture matrice ...'
    lecteur = csv.reader(fp,delimiter=separateur)
    if titre=='o': 
        entete = lecteur.next()
        while entete[0][0] == "#":  entete = lecteur.next()
    else: entete=[]

    if verbose=='y': print entete
    matl = []
    for l in lecteur:
        if len(l) > 0 and l[0] != "#":
            if verbose=='y': print l
            try:
                if date == 'n': lrange = range(len(l))
                elif date == 'o':
                    l[date_pos] = datetime.datetime.strptime(l[date_pos].strip(),date_fmt)
                    lrange = range(len(l))
                    lrange.remove(date_pos)
                else: 
                    print "Parametre 'date' incoherent: date=",date
                    raise
                for i in lrange:
                    l[i] = float(l[i])
                if nbvalline : #Si le test sur le nombre de valeur par ligne est requis
                    if len(l) != nbvalline : print "csv2mat: nb val incorrect: ",l
                    else : matl.append(l)
                else : matl.append(l)
            except:
                print 'csv2mat: Erreur ! :',l
    mat = N.array(matl)
    if verbose == 'y':
        for i in range(len(entete)):
            print i,' :\t ',entete[i],' \t<- ',mat[0,i]
        print 'Dimenssions de la matrice : ',N.transpose(mat).shape
    return entete, N.transpose(mat)

def verbose_csv(entete,mat):
    """impression de quelques grandeurs caracteristique apres lecture de fichier
    """
    print 'Dimenssions de la matrice : ',mat.shape
    for i in range(len(entete)):
        print i,' :\t ',entete[i],' \t<- ',mat[i,0]
    
    #-------------------------------------------------------------------
def elev3(a,b):
    """ Eleve un nombre a une puissance impaire en considerant son signe
    """
    return(cmp(a,0)*pow(abs(a),b))

def racreal(a,b,c):
    """ Recherche des solutions reelles d'une equation de degre 3 
    x**3+ax**2+bx+c=0
    adaptation en python du programme de la GSL
    """
    from math import sqrt,cos,acos,pi
    res = []
    q = a*a-3.*b
    r = 2.*a*a*a - 9.*a*b + 27.*c
    Q = q/9.
    R = r/54.
    Q3 = Q*Q*Q
    R2 = R*R
    CR2 = 729. *r*r  #27*27=729
    CQ3 = 2916.*q*q*q  #729*4=2916
    if (R==0.) and (Q==0.): res.append(-a/3.)
    elif (CR2 == CQ3):
        sqrtQ = sqrt(Q)
        if R>0.:
            res.append(-2*sqrtQ-a/3.)
            res.append(sqrtQ-a/3.)
            res.append(sqrtQ-a/3.)
        else :
            res.append(-2*sqrtQ-a/3.)
            res.append(sqrtQ-a/3.)
            res.append(sqrtQ-a/3.)
    elif (CR2 < CQ3):
        sqrtQ = sqrt(Q)
        sqrtQ3 = sqrtQ*sqrtQ*sqrtQ
        theta = acos(R/sqrtQ3)
        norm = -2.*sqrtQ
        res.append(norm*cos(theta/3.)-a/3.)
        res.append(norm*cos((theta+2.*pi)/3.)-a/3.)
        res.append(norm*cos((theta-2.*pi)/3)-a/3.)
    else :
        sgnR = cmp(R,0)
        A = -sgnR*pow(abs(R)+sqrt(R2-Q3),1./3.)
        B = Q/A
        res.append(A+B-a/3.)
    return (res)
     
def saisie (question, type_rep):
    """recuperation d'une reponse au clavier dans le bon type
    les types valides sont ceux de Python  float, int,str
    question est la string du texte
    """  
    encore = True
    while encore:
        rep = raw_input(question)
        try:
            trep = type_rep(rep)
            encore = False
        except:
            print "mauvaise reponse, recommencez ..."
    #print "bonne valeur : ",trep
    return (trep)         
     
#-------------------------------------------------------------------
def tab_croi(t1,t2,b1,b2):
    """Remplissage d'un tableau croise a 2 entrees (table de contingence)
    T1 et T2: vecteur d'entree
    B1 et B2: limites
    resultat: (matrice1, matrice2,liste(statistiques))
    matrice1 (en nb occurences) et matrice2 (en pourcentage)
    statistiques: nombre total de cas, 
    % de cas identique, % de cas identique a 1 case pres
    En colonne cas 1 en ligne cas 2
    Rq on creer une ligne et une colone en plus vu que l'on cherche
     les valeurs superieures a la limite ...
    """
    if len(t1) != len(t2): 
        print "tab_croi : entrees incompatibles"
        return(-1)
    #creation de la matrice de resultat 
    l1 = N.zeros((len(b1)+1+1,len(b2)+1+1))
    for a in range(len(t1)):
        i, j = 0, 0
        while i < len(b1) and t1[a] > b1[i] : i += 1
        while j < len(b2) and t2[a] > b2[j] : j += 1
        l1[i,j] += 1
    # statistiques
    s = N.add.reduce(N.add.reduce(l1))
    diag = N.trace(l1)
    diag2 = diag+N.trace(l1,-1)+N.trace(l1,+1)
    l2 = N.zeros((len(b1)+1+1,len(b2)+1+1),'f')
    l1[-1] = N.add.reduce(l1)
    l1[:,-1] = N.add.reduce(N.transpose(l1))
    for i in range(l1.shape[0]):
        for j in range(l1.shape[1]):
            l2[i,j] = l1[i,j]*100./float(s)
    stat = [s,diag,diag2,diag/float(s),diag2/float(s)]
    return (l1,l2,stat)     

#-------------------------------------------------------------------

def column_write( f, fmt, nb, arr ):
    """Ecrit dans un fichier texte les valeurs d'un vecteur en respectant 
    un format et un nombre maximum de valeur par ligne
    Format a sequence of values to file f according to format fmt with
    nb values per line from the aray arr"""
    L = []
    for i in xrange(0,len(arr),nb):
        L = [ fmt % v for v in arr[i:i+nb] ]
        f.write( "".join(L)+"\n" )

def pygzip(filename):
    """ GZIP le fichier filename du repertoire courant (ne fonctionne que sous UNIX/Linux)
    """
    cmd = "gzip -v ./" + filename
    f = os.popen(cmd)

#-------------------------------------------------------------------
def tester(itest):
    print "Module Util.py  (C)"
    if itest == 1 or itest<0:
        print "Degre minutes en degre decimaux de 2° 20´ 14.025"
        print " = %f" % (deg2dec(2,20,14.025))
    if itest == 2 or itest<0:
        print " lecture d'un fichier 'csv' "
        fp = open("./fichiers_test/metdata.csv","rb")
        e,m = csv2mat(fp,separateur=',',titre='o',date='n')
        fp.close()
    if itest == 3 or itest<0:
        print "resolution equation degre 3)"
        a,b,c,d = 1. , 1., -4., 6.
        print "Solution de %2.1fx^3 + %2.2fx^2 + %2.2fx + %2.2f = 0" %(a,b,c,d)
        print "sont :",racreal(b/a,c/a,d/a)
    if itest == 4 or itest<0:
        print "tests fonction analyse de vecteurs"
        a,b = PL.rand(400),PL.rand(400)
        grptreg(a,b,pt_label="Mesures",xlabel="a",ylabel="b",titre="Valeurs aleatoires")
        statg(a,'tt')
        PL.show()

#-------------------------------------------------------------------
if __name__=="__main__":
    print ' Bonjour, test en cours ...'
    tester(-1)
    print 'fini.'

