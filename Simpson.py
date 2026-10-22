# -*- coding: utf-8 -*-
"""
Created on Tue Oct  6 22:52:59 2026

@author: utilisateur
"""
import numpy as np
def f(x):
    return np.exp(-x**2)
def simpson(a,b,n):
    h=(b-a)/n
    x=[]
    S_pair=0
    S_impair=0
    solution=0
    for i in range(n+1):
        x.append(a+i*h)
        if i%2==0 and i!=0 and i!=n:
            S_pair = S_pair+2*f(x[i]) 
        elif i%2 !=0:
            S_impair =  S_impair+4*f(x[i])
    I=h/3*(f(x[0])+f(x[n])+  S_pair + S_impair )
    return I
a=float(input("entrer la borne inferieur:"))
b=float(input("entrer la borne inferieur:"))
n=int(input("entrer le nombre de subdivision:"))
solution=simpson(a,b,n)
print(f"la solution est:{solution}")

