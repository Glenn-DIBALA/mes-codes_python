# -*- coding: utf-8 -*-
"""
Created on Wed Oct  7 20:04:35 2026

@author: utilisateur
"""
import numpy as np
def f(x):
    return np.exp(-x**2)
def trapeze(a,b,n):
    h=(b-a)/n
    x=[]
    S2=0
    for i in range(n+1):
        x.append(a+i*h)
        if i!=0 and i!=n:
            S2+=2*f(x[i])
    S1=f(x[0])+f(x[n])     
    I=(h/2)*(S1+S2)
    return I
a=float(input("entrer la borne inferieur:"))
b=float(input("entrer la borne superieur:"))
n=int(input("entre le nombre d'intervalle:"))
solution=trapeze(a,b,n)
print(f"la solution est:{solution}")
        
