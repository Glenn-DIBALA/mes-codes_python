# -*- coding: utf-8 -*-
"""
Created on Sat Aug 29 17:19:13 2026

@author: utilisateur
"""

import numpy as np
n=input("entrer un nombre:")
resultats=0
for i in range(1,6):
    resultats=int(n[0])**i+int(n[1])**i+int(n[2])**i+int(n[-1])**i
    if resultats==int(n):
        print(f"{n} vérifie la propriété avec k={i}")