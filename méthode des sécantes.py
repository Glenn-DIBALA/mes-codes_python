# -*- coding: utf-8 -*-
"""
Created on Mon Oct  5 21:30:58 2026

@author: utilisateur
"""
import numpy as np
import matplotlib.pyplot as plt
def f(x):
    return x**2-2
def secante(x_0,x_1,epsilon):
         y=[x_0,x_1]
         while abs(x_1-x_0)>epsilon:
             if f(x_1) == f(x_0):
              print("f(x_0) = f(x_1) : sécante horizontale, arrêt")
              break
             x_nouveau=x_1-(f(x_1)*(x_1-x_0))/(f(x_1)-f(x_0))
             y.append(x_nouveau)
             x_0=x_1
             x_1=x_nouveau
         return y[-1] 
x=np.linspace(-4,4,600)
plt.figure(figsize=(5,2))
plt.plot(x,f(x),c='red',lw=3,ls='--',label='f(x)=x**2-2')
plt.legend()
plt.title('fonction carrée')
plt.xlabel('axe x')
plt.ylabel('axe y')
plt.show()
x_0=float(input("entrer la premiere valeur:"))
x_1=float(input("entrer la deuxieme valeur:"))
epsilon=float(input("entrer l'erreur:"))
y=secante(x_0,x_1,epsilon)
print(f"la solution est:{y}")
