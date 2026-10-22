# -*- coding: utf-8 -*-
"""
Created on Sat Aug 29 15:07:27 2026

@author: utilisateur
"""
n=int(input("entrer un nombre:"))
def factorielle(n):
    rest=1
    if n>0:    
     for i in range(1,n+1,1):
         rest=rest*i
     print(f"{n}!={rest}")
factorielle(n)
         
         