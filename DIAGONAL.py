# -*- coding: utf-8 -*-
"""
Created on Mon Aug 31 20:02:30 2026

@author: utilisateur
"""

n=input("entrer un mot:")
k="e"
compteur=0
for i in range(len(n)):
    if n[i]==k:
     print("le mot contient:e")
     compteur+=1
     print(f"{compteur}")
    else:
       print("le mot ne contient pas:e")
     #print(f"{compteur}")