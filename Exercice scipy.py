# -*- coding: utf-8 -*-
"""
Created on Wed Oct 14 17:47:26 2026

@author: utilisateur
"""
from scipy.optimize import root
def f(x):
    return x**2-2
solution=root(f,[1.0])
#print(solution.x)
def f_1(x):
    return x**2-9
sol1=root(f_1,[-9])
print(sol1.x)