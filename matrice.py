# -*- coding: utf-8 -*-
"""
Created on Mon Oct 12 20:03:07 2026

@author: utilisateur
"""
import numpy as np
A=np.array([[2,3],[1,4]])
print(A)
B=np.array([[1,2,3],[4,5,6]])
print(B)
print(B.shape)
C=np.array([[-1,3],[1,9]])
print(A+C)
D=np.array([[2,6],[-1,0],[4,3]])
print(D@A)
print(A.T)