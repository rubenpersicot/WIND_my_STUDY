#!/usr/bin/env python
# -*- coding: utf-8-*-
#

import numpy as np

"""
Ce script teste le calcul de lmo automatique lorsqu'on veut fixer ustar et uref(zref).
Il utilise la methode de la bisection pour retrouver lmo et cherche cote stable comme instable en verifiant qu'il n'a trouvé qu'une solution
Quelques precisions pour que ca marche bien
1/ la lmo a trouver doit se trouver entre les bornes vmin,vmax en stable et instable
2/ la tolerance ne doit pas etre diminuee de facon exageree. Par exemple a 1e-12, ca fonctionne encore souvent mais la tolerance recherchee sur lmo n'est parfois pas atteinte, probablement parce qu'on flirte avec la precision machine
3/ si je cherche une lmo trop grande (en valeur absolue) alors :
  1/ j'ai deux solutions acceptables
  2/ la tolerance sur la lmo n'est pas atteinte mais c'est normale, car les fonctions psi ont des comportements asymptotiques et la valeur exacte de lmo na plus trop d'influence

Le script a deux modes d'utilisation
1/ je connais la lmo et je cherche a la retrouver. Utile pour le dvp du script et pour debugguer. je boucle sur des lmos aleatoires
2/ je fixe ustar et uref et je cherche la lmo equivalente. Utile si je veux generer plusieurs profils a stabilite croissante avec une meme vitesse de reference

"""

#######################################################################################################################################
#######################################################################################################################################
#######################################################################################################################################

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

def psim_s(z,l):
  a=6.1
  b=2.5
  x=z/l
  x0=z0/l
  return np.log(z/z0)+a*(np.log(x+(1.+x**b)**(1./b))-np.log(x0+(1.+x0**b)**(1./b)))

def psim_u(z,l):
  a=1.
  b=19.3
  e=1./4.
  x0=z0/l
  x=z/l
  psi0=(1.-b*x0)**e
  psi=(1.-b*x)**e
  return a*(np.log(z/z0)
           -2*np.log((1.+psi)/(1.+psi0))
           -np.log((1.+psi**2)/(1.+psi0**2))
           +2*(np.arctan(psi)-np.arctan(psi0)))

#######################################################################################################################################
#######################################################################################################################################
#######################################################################################################################################

uref=7.
zref=100.
z0=0.2
kappa=0.42
tol=1e-6
nitmax=1e3


#Mode 1 d'utilisation pour test : je connais lmo et j'essaie de la retrouver
#ll=[]
#for i,lmo in enumerate(np.random.sample(100)*10000.-5000): #centre autour de 0
#  resu=[]
#  #Stable
#  vmin,vmax=1e-6,1e100
#  try:
#    ustar0s=uref*kappa/psim_s(zref+z0,lmo)
#    assert not np.isnan(ustar0s)
#    def fs(l):
#      return psim_s(zref+z0,l)-uref*kappa/ustar0s
##    assert fs(vmin)*fs(vmax)<=0., "Les deux bornes doivent donner des signes differents pour la fonction a bisecter"
#    iteration,l=bisection(fs,vmin,vmax,tol=tol,nitmax=nitmax)
#    if iteration<nitmax and abs(fs(l))<tol*100.:
#      resu.append((iteration,l,"stable"))
#  except:
#    pass


#  #Instable
#  vmin,vmax=-1e100,-1e-6
#  try:
#    ustar0u=uref*kappa/psim_u(zref+z0,lmo)
#    assert not np.isnan(ustar0u)
#    def fu(l):
#      return psim_u(zref+z0,l)-uref*kappa/ustar0u
##    assert fu(vmin)*fu(vmax)<=0., "Les deux bornes doivent donner des signes differents pour la fonction a bisecter"
#    iteration,l=bisection(fu,vmin,vmax,tol=tol,nitmax=nitmax)
#    if iteration<nitmax and abs(fu(l))<tol*100.:
#      resu.append((iteration,l,"INstable"))
#  except:
#    pass

#  assert len(resu)==1, "2 resultats trouves, 1 stable et 1 instable. Anormal sauf dans ca neutre"
##  print i,lmo,resu,abs(resu[0][1]-lmo)/abs(lmo)<tol
#  ll.append(abs(resu[0][1]-lmo)/abs(lmo)<tol)
#  
#assert np.all(ll), "Certaines lmo n'ont pas ete retrouvees a la tolerance desiree"

##Mode 2 d'utilisation pour generer une famille de profils : je fixe ustar et cherche la lmo correspondante
ll=[]
lmomin=5. #en valeur absolue
lmomax=1e10 #en valeur absolue
alphamin=np.log(1./lmomin)/np.log(10.)
alphamax=np.log(1./lmomax)/np.log(10.)
alphas=np.linspace(alphamax,alphamin,20)
invlmos=10.**alphas
invlmos=np.hstack((-invlmos[::-1],invlmos))
lmos=1./invlmos
ustar0s=[uref*kappa/psim_u(zref+z0,1./invl) for invl in invlmos if invl<=0.]+ \
        [uref*kappa/psim_s(zref+z0,1./invl) for invl in invlmos if invl>0.]
for i,(ustar0,lmo) in enumerate(zip(ustar0s,lmos)):
  resu=[]
  #Stable
  vmin,vmax=1e-6,1e100
  try:
    def fs(l):
      return psim_s(zref+z0,l)-uref*kappa/ustar0
    iteration,l=bisection(fs,vmin,vmax,tol=tol,nitmax=nitmax)
    if iteration<nitmax and abs(fs(l))<tol*100.:
      resu.append((iteration,l,"stable"))
  except:
    pass


  #Instable
  vmin,vmax=-1e100,-1e-6
  try:
    def fu(l):
      return psim_u(zref+z0,l)-uref*kappa/ustar0
    iteration,l=bisection(fu,vmin,vmax,tol=tol,nitmax=nitmax)
    if iteration<nitmax and abs(fu(l))<tol*100.:
      resu.append((iteration,l,"INstable"))
  except:
    pass

  assert len(resu)==1, "2 resultats trouves, 1 stable et 1 instable. Anormal sauf dans ca neutre"
  print i,lmo,resu,abs(resu[0][1]-lmo)/abs(lmo)<tol,ustar0
  ll.append(abs(resu[0][1]-lmo)/abs(lmo)<tol)
  
assert np.all(ll), "Certaines lmo n'ont pas ete retrouvees a la tolerance desiree"
