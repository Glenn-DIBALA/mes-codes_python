# -*- coding: utf-8 -*-
"""
Created on Tue Aug 18 21:48:26 2026

@author: utilisateur
"""
import numpy as np
def factoriel(k):
    resultat=1
    for i in range(1,k+1):
        resultat=resultat*i
    return resultat
def approxim(n):
    somme=0
    for i in range(0,n+1):
        somme+=1/factoriel(i)
    print(somme)
approxim(2800)
          
          
        
        
        
     
    
