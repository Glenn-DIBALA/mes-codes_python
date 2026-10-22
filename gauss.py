# -*- coding: utf-8 -*-
"""
Created on Fri Oct  9 21:26:46 2026

@author: utilisateur
"""
import numpy as np
def factoriel(n):
    resultat=1
    for i in range(2,n+1):
        resultat=resultat*i
    return resultat
def rodrigue(n,x):
    p_n=0
    for k in range(n//2 +1):
        p_n+=(((-1)**k*factoriel(2*n-2*k))/((2**n*factoriel(k)*factoriel(n-k)*factoriel(n-2*k))))*(x**(n-2*k))
    return p_n
def derive_rodrigue(n,x):
    if x!=-1 and x!=1:
     d=(n)*(x*rodrigue(n,x)-rodrigue(n-1,x))/(x**2-1)
     return d
    else:
        print("Erreur : la dérivée n'est pas calculable en x = -1 ou x = 1")
def newton(n,x_0,epsilon):
    sol=[]
    iteration=0
    if derive_rodrigue(n,x_0)!=0:
     x_nouveau=x_0-(rodrigue(n,x_0))/(derive_rodrigue(n,x_0))
     sol.append(x_nouveau)
    else:
      print("Erreur : dérivée nulle")
      return None
    while abs(x_nouveau-x_0)>epsilon:
        if derive_rodrigue(n,x_0)!=0:
         x_0=x_nouveau
         x_nouveau=x_0-(rodrigue(n,x_0))/(derive_rodrigue(n,x_0))
         sol.append(x_nouveau)
         iteration+=1
        else:
         print("Erreur : dérivée nulle")
         return None
    return sol[-1]
n=int(input("entrer le degre du polynome:"))
#x_01=float(input("entrer une valeur du début:")) 
epsilon=float(input("entrer la precision:"))
a=float(input("entrer la borne inferieur:"))
b=float(input("entrer la borne superieur:"))
#x_02=float(input("entrer une deuxieme valeur:")) 
#sol1=newton(n,x_01,epsilon)   
#sol2=newton(n,x_02,epsilon)  
#print(f"les deux solutions sont:{sol1},{sol2}")
racines=[]
w_k=[]
points=[]
I=0
for i in range(1,n+1):
    x_i=np.cos(np.pi*(i-1/4)/(n+1/2))
    l=newton(n,x_i,epsilon)
    racines.append(l)
for k in range(n):
    l_k=2/((1-(racines[k])**2)*((derive_rodrigue(n,racines[k]))**2))
    w_k.append(l_k)
for k in range(n):
 X_k=(a+b)/2 + ((b-a)/2)*racines[k]
 points.append( X_k)
def f(x):
    return x**2
for i in range(n):
    I+=((b-a)/2)*(w_k[i]*f(points[i]))
print(I)