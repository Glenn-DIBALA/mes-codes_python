# -*- coding: utf-8 -*-
"""
Created on Tue Aug 18 16:53:20 2026

@author: utilisateur
"""
import numpy as np
def fibonacci(n):
    a=0
    b=1
    compteur=0
    while compteur<=n+1:
        print(a)
        compteur+=1
        c=a+b
        a=b
        b=c
fibonacci(3)
        
