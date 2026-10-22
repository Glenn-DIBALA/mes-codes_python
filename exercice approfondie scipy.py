# -*- coding: utf-8 -*-
"""
Created on Wed Oct 14 18:37:35 2026

@author: utilisateur
"""
import numpy as np
import matplotlib.pyplot as plt
from scipy.optimize import root_scalar
from scipy.integrate import quad
def f(x):
    return x**3-x-2
x=np.linspace(-100,100,800)
plt.figure(figsize=(2,3))
plt.plot(x,f(x),c='red',lw=3,ls='--',label="x**3-x-2")
plt.legend()
plt.title("DIBALA")
plt.xlabel("axe x")
plt.ylabel("axe y")
plt.show()
#solution=root(f,[-100])
#print(solution.x)
#print(solution.success)
#print(f(solution.x))
#solution = root_scalar(f, bracket=[-100, 100], method='brentq')
#print(solution.root)
#print(solution.converged)
def f_1(x):
    return x**2
sol1=quad(f_1,0,1)
print(sol1)