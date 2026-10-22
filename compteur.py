# -*- coding: utf-8 -*-
"""
Created on Sat Aug 15 00:07:28 2026

@author: utilisateur
"""
import numpy as np
nombre=float(input("entrer le premier nombre:"))
compteur=0
compteur_100=0
somme=0
while nombre>0:
    somme+=nombre
    compteur+=1
    if nombre>100:
     compteur_100+=1
    print(f"somme={somme}")
    print(f"compteur={compteur}")
    print(f"compteur_100={compteur_100}")
    nombre=float(input("entrer l'autre nombre:"))