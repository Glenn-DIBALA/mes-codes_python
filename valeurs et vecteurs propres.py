# -*- coding: utf-8 -*-
"""
Created on Wed Oct 14 16:54:37 2026

@author: utilisateur
"""
import numpy as np
A=np.array([[2,0],[0,3]])
#print(np.linalg.eigvals(A))
#print(np.linalg.eig(A))
B=np.array([[4,1],[2,3]])
#print(np.linalg.eigvals(B))
#print(np.linalg.eig(B))
valeurs,vecteurs=np.linalg.eig(B)
print("valeurs propres:",valeurs)
print("vecteurs propres:",vecteurs)
#print(vecteurs)
