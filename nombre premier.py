# -*- coding: utf-8 -*-
"""
Created on Sat Aug 29 01:05:42 2026

@author: utilisateur
"""

import numpy as np
n=int(input("entrer un nombre:"))
def valeur(n):
    diviseur=2
    if n>0:
     while diviseur<n:
        if n%diviseur==0:
         print(f"{n} n'est pas premier")
         return
        diviseur+=1
     print(f"{n} est premier")
        
valeur(n)
        
        