# -*- coding: utf-8 -*-
"""
Created on Tue Aug 11 18:47:06 2026

@author: utilisateur
"""

import numpy as np
import matplotlib.pyplot as plt
def multiplication(i,n=7):
    M=n*i
    if M%3==0:
      print(f"{n}*{i}={M} est multiple de 3")
    else:
        print(f"{n}*{i}={M} n'est pas multiple de 3")
for k in range(0,21,1):
     multiplication(k)
