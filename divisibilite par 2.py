# -*- coding: utf-8 -*-
"""
Created on Tue Aug 18 19:21:55 2026

@author: utilisateur
"""

import numpy as np
nombre=float(input("entrer un nombre:"))
compteur=0
while nombre%2==0:
    compteur+=1
    print(f"{nombre}/{2}={nombre/2}")
    print(f"nombre de fois={compteur}")
    nombre=nombre/2
  
    
        