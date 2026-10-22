# -*- coding: utf-8 -*-
"""
Created on Wed Sep 30 21:39:40 2026

@author: utilisateur
"""
import numpy as np
import matplotlib.pyplot as plt
def f(x):
    return x**3-3*x**2+2*x+2
def dicho(a,b,epsilon):
    y=[a,b]
    while abs(b-a)>epsilon:
     m=(a+b)/2
     y.append(m)
     if f(m)*f(a)<0:
        b=m
     elif f(m)*f(b)<0:
        a=m
     elif f(m)==0:
        return m  
    return y[-1]
x=np.linspace(-4,4,500)
plt.figure(figsize=(6,1))
plt.plot(x,f(x),c='red',lw=3,label='f(x)=x**2-2')
plt.legend()
plt.xlabel('axe x')
plt.ylabel('axe y')
plt.show()
a=float(input("entrer la premiere valeur:"))
b=float(input("entrer la deuxieme valeur:"))
epsilon=float(input("entrer la valeur de l'erreur:"))
solution=dicho(a,b,epsilon)
print(f"la solution est {solution}")

