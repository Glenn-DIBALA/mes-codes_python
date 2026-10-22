# -*- coding: utf-8 -*-
"""
Created on Thu Sep 17 22:19:27 2026

@author: utilisateur
"""

import numpy as np
a=int(input("entrer le premier coté:"))
b=int(input("entrer le deuxieme coté:"))
c=int(input("entrer le troisieme coté:"))
def per_aire(a,b,c):
    if a+b>c and a+c>b and b+c>a:
     P=a+b+c
     d=P/2
     A=np.sqrt(d*(d-a)*(d-b)*(d-c))
     print(f"périmètre égal={P}")
     print(f"Aire égale={A}")
    else:
        print("ce n'est pas un triangle")
per_aire(a, b, c)
