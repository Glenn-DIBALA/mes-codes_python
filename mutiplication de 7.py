# -*- coding: utf-8 -*-
"""
Created on Tue Aug 11 21:42:00 2026

@author: utilisateur
"""

import numpy as np
import matplotlib.pyplot as plt
def multiplication(i,n=7):
    M=n*i
    print(f"{n}*{i}={M}")
    if M%3==0:
        print(f"{M} est multiple de 3")
    else:
       print(f"{M} n'est pas multiple de 3")

for i in range(1,21,1):
 multiplication(i)
    