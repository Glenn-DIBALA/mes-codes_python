# -*- coding: utf-8 -*-
"""
Created on Sun Aug 16 20:57:57 2026

@author: utilisateur
"""

import numpy as np
grains=1
somme_grains=0
for i in range(1,65,1): 
#while grains<65:
      somme_grains+=grains
      print(f"case{i}={grains}")
      print(f"somme_grains={somme_grains}")
      grains=grains*2
      