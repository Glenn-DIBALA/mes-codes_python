# -*- coding: utf-8 -*-
"""
Created on Sun Aug 30 21:07:52 2026

@author: utilisateur
"""
def ma_liste():
    liste=[2,-2,-3,2,3,-4,2,3,-1]
    somme=liste[0]
    sous_liste=[liste[0]]
    meilleur_sous_liste=[liste[0]]
    meilleur_somme=liste[0]
    for nombre in liste[1:]:
        if somme + nombre >nombre:
            somme+=nombre
            sous_liste.append(nombre)
        else:
            somme=nombre
            sous_liste=[nombre]
              
        if somme>meilleur_somme:
            meilleur_somme=somme
            meilleur_sous_liste=sous_liste.copy()
    return meilleur_somme,  meilleur_sous_liste
    
print(ma_liste())
#print(  meilleur_sous_liste)        
        
    
