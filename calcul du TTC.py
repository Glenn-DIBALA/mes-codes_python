# -*- coding: utf-8 -*-
"""
Created on Fri Aug 14 21:57:08 2026

@author: utilisateur
"""
import numpy as np
prix=float(input("entrer le prix:"))
while prix>0:
    TTC=prix+0.2*prix
    print(f"la valeur est:{TTC}")
    prix=float(input("entrer une nouvelle valeur:"))

