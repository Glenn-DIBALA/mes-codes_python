# -*- coding: utf-8 -*-
"""
Created on Sun Oct  4 22:04:38 2026

@author: utilisateur
"""
import numpy as np
import matplotlib.pyplot as plt
def f(x):
    return x**3-2*x-5
def fprime(x):
    return 3*x**2-2
def newton(x_n,epsilon):
    y=[x_n]
    x_nouveau=x_n-(f(x_n)/fprime(x_n))
    y.append(x_nouveau)
    while abs(x_nouveau-x_n)>epsilon:
        x_n=x_nouveau
        x_nouveau=x_n-(f(x_n)/fprime(x_n))
        y.append(x_nouveau)
    return y[-1]
x=np.linspace(-3,3,500)
plt.figure(figsize=(5,2))
plt.plot(x,f(x),c='red',lw=3,ls='--',label='f(x)=x**3-2*x-5')
plt.legend()
plt.title('fonction cubique')
plt.xlabel('axe x')
plt.ylabel('axe y')
plt.show()
x_n=float(input("entrer la premiere valeur:"))
epsilon=float(input("entrer l'erreur:"))
y=newton(x_n,epsilon)
print(f"la solution est:{y}")

        